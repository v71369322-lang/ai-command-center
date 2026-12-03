"""Single-leader polling process. No schema bootstrap and no executor/Docker access."""
import argparse
from contextlib import contextmanager, ExitStack
import json
import os
import re
import signal
import threading
import time

from sqlalchemy import inspect, text, URL

from .config import Settings, secret
from .maintenance_admission import bounded_entry
from .store import Denied, Store, digest
from .telegram_bridge import TelegramBridge
from .telegram_transport import ConfiguredTelegramHTTP, TelegramHTTPError, connection


class TelegramStore(Store):
    """Retry only admission entry; never replay a handler, send or commit."""

    def transaction(self):
        return bounded_entry(self, Store.transaction)


def failure_code(error, store):
    from .voice_worker import admission_busy
    if store is not None and admission_busy(error, store):
        return 'telegram_service_admission_timeout'
    return 'telegram_service_failed_closed'


def service_settings():
    from .assistant_policy import assistant_only
    assistant_only()
    """Only the application DB binding; no Redis, API-owner or admin credentials."""
    revision = os.environ.get('F1_SOURCE_REVISION', '')
    if (os.environ.get('F1_DB_USER', 'f1_app') != 'f1_app'
            or not re.fullmatch(r'[a-f0-9]{40}', revision)):
        raise Denied('telegram_nonadmin_pinned_database_binding_required')
    url = URL.create('postgresql+psycopg', username='f1_app', password=secret('F1_DB_PASSWORD_FILE'),
                     host=os.environ.get('F1_DB_HOST', 'db'), port=int(os.environ.get('F1_DB_PORT', '5432')),
                     database='f1')
    return Settings(database_url=url, redis_url='', redis_password='', identities={}, source_revision=revision)  # nosec B106: unused Redis field; no Redis URL or connection


def read_outage(error, methods):
    """Only known transient failures of fixed, read-only Bot API methods."""
    return (error.method in methods and error.retryable is True
        and type(error.retry_after) is int and 0 <= error.retry_after <= 30
        and (str(error) == 'telegram_transport_unavailable'
             or re.fullmatch(r'telegram_http_5[0-9]{2}', str(error)) is not None
             or str(error) == 'telegram_http_429' and error.retry_after >= 1))


def read_retry_delay(failures, retry_after):
    return max(min(2 ** min(failures, 5), 30), retry_after)


class TelegramService:
    def __init__(self, store, client, *, poll_seconds=2, max_failures=3, calendar=None,
                 calendar_writer=None, recover_reads=False):
        from .assistant_policy import assistant_only
        personal = assistant_only()
        if type(recover_reads) is not bool or recover_reads and not personal:
            raise ValueError('telegram_read_recovery_requires_assistant_mode')
        if not isinstance(client, ConfiguredTelegramHTTP) or not 0 <= poll_seconds <= 20 or not 1 <= max_failures <= 3:
            raise ValueError('telegram_service_limits_invalid')
        self.store, self.client = store, client
        self.poll_seconds, self.max_failures = poll_seconds, max_failures
        self.recover_reads, self._poll_unavailable = recover_reads, False
        self.bridge = TelegramBridge(store, client, client.owner, calendar=calendar, calendar_writer=calendar_writer)
        self._leader, self._pid = None, None
        self._stop = None
        self._heartbeat_at = None
        raw = digest({'bot': client.bot_id, 'mode': client.mode})[:16]
        self._key = int(raw, 16) % (2**63 - 1)

    def event(self, kind, **details):
        with self.store.transaction() as session:
            self.store.check_audit(session)
            self.store.audit(session, kind, 'telegram_service', profile=self.bridge.profile,
                             mode=self.client.mode, **details)

    def guard(self):
        if self._stop is not None and self._stop.is_set():
            raise Denied('telegram_service_stopping')
        if self._leader is None:
            raise Denied('telegram_leadership_required')
        value = self._leader.execute(text("SELECT pg_backend_pid() AS pid, EXISTS(SELECT 1 FROM pg_locks "
            "WHERE locktype='advisory' AND pid=pg_backend_pid() AND granted "
            "AND classid=:high AND objid=:low AND objsubid=1) AS held"),
            {'high': self._key >> 32, 'low': self._key & 0xffffffff}).mappings().one()
        self._leader.commit()
        if value['pid'] != self._pid or not value['held']:
            raise Denied('telegram_leadership_lost')

    def heartbeat(self):
        now = time.monotonic()
        if self._heartbeat_at is None or now - self._heartbeat_at >= 15:
            self.guard()
            self.event('telegram_service_heartbeat', bot_id=self.client.bot_id,
                       connection_digest=self.client.approved,
                       poll_state='recovering' if self._poll_unavailable else 'ready')
            self._heartbeat_at = now

    def wait_read_retry(self, stop, failures, error):
        if not self._poll_unavailable:
            self._heartbeat_at = None
        self._poll_unavailable = True
        remaining = read_retry_delay(failures, error.retry_after)
        while remaining > 0:
            self.guard()
            self.client.check_enabled()
            self.heartbeat()
            step = min(remaining, 1)
            if stop.wait(step):
                return True
            remaining -= step
        return False

    def verify_connection(self, stop):
        failures = 0
        while not stop.is_set():
            try:
                self.client.verify_bot()
                return True
            except TelegramHTTPError as error:
                if not self.recover_reads or not read_outage(error, {'getMe', 'getWebhookInfo'}):
                    raise
                failures += 1
                self.event('telegram_poll_failed', code=str(error), consecutive=failures)
                if self.wait_read_retry(stop, failures, error):
                    break
        return False

    @contextmanager
    def leader(self):
        with self.store.engine.connect() as conn:
            held = conn.scalar(text('SELECT pg_try_advisory_lock(:key)'), {'key': self._key})
            conn.commit()
            if not held:
                raise Denied('telegram_another_poller_active')
            self._leader, self._pid = conn, conn.scalar(text('SELECT pg_backend_pid()'))
            conn.commit()
            self.client.runtime_guard = self.guard
            try:
                yield
            finally:
                self.client.runtime_guard = None
                self._leader = None
                try:
                    conn.execute(text('SELECT pg_advisory_unlock(:key)'), {'key': self._key})
                    conn.commit()
                except Exception:
                    conn.invalidate()  # Server disconnect releases session locks.

    def run(self, stop=None, *, max_cycles=None):
        stop = stop or threading.Event()
        self._stop = stop
        if max_cycles is not None and (type(max_cycles) is not int or not 1 <= max_cycles <= 1000):
            raise ValueError('telegram_cycle_limit_invalid')
        with self.leader():
            if not all(inspect(self.store.engine).has_table(t) for t in
                       ('telegram_inbox', 'telegram_cards', 'telegram_deliveries')):
                raise Denied('telegram_reviewed_migration_required')
            with self.store.transaction() as session:
                self.store.check_audit(session)
            cycles, failures = 0, 0
            try:
                if not self.verify_connection(stop):
                    return {'mode': self.client.mode, 'completed_cycles': 0, 'live_verified': False}
                self.event('telegram_service_started', bot_id=self.client.bot_id, connection_digest=self.client.approved)
                while not stop.is_set() and (max_cycles is None or cycles < max_cycles):
                    self.guard()
                    try:
                        self.bridge.poll_once(timeout=self.poll_seconds)
                        if self._poll_unavailable:
                            self._poll_unavailable, self._heartbeat_at = False, None
                        self.heartbeat()
                        failures = 0
                        cycles += 1
                    except TelegramHTTPError as error:
                        failures += 1
                        self.event('telegram_poll_failed', code=str(error), consecutive=failures)
                        if self.recover_reads and read_outage(error, {'getUpdates'}):
                            if self.wait_read_retry(stop, failures, error):
                                break
                            continue
                        if not error.retryable or failures >= self.max_failures:
                            raise Denied('telegram_poll_retry_limit_or_permanent_failure') from None
                        if stop.wait(max(min(2**failures, 30), error.retry_after)):
                            break
                        continue
                    except Denied:
                        if stop.is_set():
                            break
                        raise
                    if stop.wait(.5):
                        break
            finally:
                self.event('telegram_service_stopped', completed_cycles=cycles)
            return {'mode': self.client.mode, 'completed_cycles': cycles, 'live_verified': self.client.mode == 'live'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['inspect', 'run'])
    parser.add_argument('--config', required=True)
    parser.add_argument('--approved-connection')
    calendar_options = parser.add_mutually_exclusive_group()
    calendar_options.add_argument('--calendar-config')
    calendar_options.add_argument('--calendar-script-config')
    parser.add_argument('--approved-calendar')
    parser.add_argument('--calendar-write-config')
    parser.add_argument('--approved-calendar-write')
    args = parser.parse_args()
    client = None
    store = None
    resources = ExitStack()
    try:
        config = connection(args.config)
        if args.action == 'inspect':
            print(json.dumps({'mode': config.mode, 'owner_id': config.owner_id, 'bot_id': config.bot_id,
                              'revision': config.source_revision, 'connection_digest': digest(config.model_dump()),
                              'credentials_tested': False, 'network_contacted': False}))
            return
        store = TelegramStore(service_settings())
        client = ConfiguredTelegramHTTP(args.config, args.approved_connection, store.settings.source_revision)
        calendar = None
        if bool(args.calendar_config or args.calendar_script_config) != bool(args.approved_calendar):
            raise Denied('google_calendar_runtime_exact_approval_required')
        if args.calendar_config:
            from .google_calendar_runtime import calendar_runtime
            calendar = resources.enter_context(calendar_runtime(args.calendar_config, args.approved_calendar,
                                                store.settings.source_revision, client.owner))
        elif args.calendar_script_config:
            from .google_script_calendar import script_calendar_runtime
            calendar = resources.enter_context(script_calendar_runtime(args.calendar_script_config,
                args.approved_calendar, store.settings.source_revision, client.owner))
        if bool(args.calendar_write_config) != bool(args.approved_calendar_write):
            raise Denied('calendar_write_runtime_exact_connection_required')
        writer = None
        if args.calendar_write_config:
            from .google_script_calendar_write import script_write_runtime
            writer = resources.enter_context(script_write_runtime(args.calendar_write_config,
                args.approved_calendar_write, store.settings.source_revision, client.owner))
        from .assistant_policy import assistant_only
        service = TelegramService(store, client, calendar=calendar, calendar_writer=writer,
                                  recover_reads=assistant_only())
        stop = threading.Event()
        for signum in (signal.SIGTERM, signal.SIGINT):
            signal.signal(signum, lambda *_: stop.set())
        print(json.dumps(service.run(stop)))
    except Exception as error:
        # No traceback containing credential-bearing URLs or secret-file values.
        parser.exit(1, failure_code(error, store) + '; inspect protected configuration and audit\n')
    finally:
        resources.close()
        if client:
            client.close()
        if store:
            store.engine.dispose()


if __name__ == '__main__':
    main()
