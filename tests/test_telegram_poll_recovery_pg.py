"""Real PostgreSQL/advisory locks/outbox, fixed MockTransport only; no live API."""

import json
import threading

import httpx
import pytest
from sqlalchemy import select, text

from command_center.models import Audit, TelegramDelivery, TelegramInbox
from command_center.store import Denied, digest
from command_center.telegram_health import status
from command_center.telegram_service import TelegramService
from test_telegram_service import BOT, FakeBot, client_for, configured as configured, update


@pytest.mark.parametrize("method", ["getMe", "getWebhookInfo", "getUpdates"])
@pytest.mark.parametrize("failure", ["503", "network", "429"])
def test_integration_outage_recovers_in_same_process_once(configured, store, monkeypatch, method, failure):
    monkeypatch.setenv("F1_ASSISTANT_ONLY", "1")
    fake, attempts, waits, states = FakeBot(), [], [], []
    fake.updates = [update(1, "/help")]

    def handler(request):
        name = request.url.path.rsplit("/", 1)[-1]
        if name == method:
            attempts.append(name)
            if len(attempts) <= 4:
                if failure == "network":
                    raise httpx.ReadTimeout("public fixture outage", request=request)
                if failure == "429":
                    return httpx.Response(429, json={"ok": False, "parameters": {"retry_after": 30}})
                return httpx.Response(503)
        return fake(request)

    client = client_for(configured, handler)
    stop = threading.Event()
    clock = [0]
    monkeypatch.setattr("command_center.telegram_service.time.monotonic", lambda: clock[0])
    binding = json.dumps(
        {"mode": client.mode, "owner_id": client.owner, "bot_id": BOT, "connection_digest": client.approved}
    )

    def wait(seconds):
        waits.append(seconds)
        clock[0] += seconds
        if not states:
            states.append(status(store, binding))
        return False

    monkeypatch.setattr(stop, "wait", wait)
    service = TelegramService(store, client, poll_seconds=0, recover_reads=True)
    real_heartbeat = service.heartbeat

    def heartbeat():
        real_heartbeat()
        if not service._poll_unavailable:
            states.append(status(store, binding))

    service.heartbeat = heartbeat
    try:
        assert service.run(stop, max_cycles=1)["completed_cycles"] == 1
        assert len(attempts) == 5 and len(fake.sent) == 1 and store.snapshot()["tasks"] == []
        assert states[0]["status"] == "degraded" and not states[0]["live_connected"]
        assert states[-1]["status"] == "polling" and status(store, binding)["status"] == "stopped"
        assert max(waits) <= 1
        with store.transaction() as tx:
            assert tx.scalar(select(TelegramInbox)).state == "DONE"
            assert tx.scalar(select(TelegramDelivery)).state == "SENT"
            assert (
                len(
                    tx.scalars(
                        select(Audit).where(Audit.event["kind"].as_string() == "telegram_poll_failed")
                    ).all()
                )
                == 4
            )
    finally:
        client.close()


@pytest.mark.parametrize("http_status", [401, 403, 409])
def test_integration_permanent_poll_error_still_fails_closed(configured, store, monkeypatch, http_status):
    monkeypatch.setenv("F1_ASSISTANT_ONLY", "1")
    fake = FakeBot()
    fake.failure = http_status
    client = client_for(configured, fake)
    try:
        with pytest.raises(Denied, match="retry_limit_or_permanent"):
            TelegramService(store, client, recover_reads=True).run(max_cycles=1)
        assert len([m for m, _ in fake.calls if m == "getUpdates"]) == 1 and not fake.sent
    finally:
        client.close()


@pytest.mark.parametrize("interruption", ["stop", "revoked", "rotated", "lost_lock"])
def test_integration_cooldown_stops_before_another_http(configured, store, monkeypatch, interruption):
    monkeypatch.setenv("F1_ASSISTANT_ONLY", "1")
    fake = FakeBot()
    fake.failure = 503
    client = client_for(configured, fake)
    service = TelegramService(store, client, poll_seconds=0, recover_reads=True)
    stop = threading.Event()
    path, config = configured

    def wait(seconds):
        if interruption == "stop":
            stop.set()
            return True
        if interruption == "revoked":
            path.write_text(config.model_copy(update={"mode": "disabled"}).model_dump_json())
        elif interruption == "rotated":
            from pathlib import Path

            Path(config.token_file).write_text(str(BOT) + ":" + "ROTATED_PUBLIC_FIXTURE_NOT_AN_ACTUAL_KEY")
        else:
            service._leader.execute(text("SELECT pg_advisory_unlock(:key)"), {"key": service._key})
            service._leader.commit()
        return False

    monkeypatch.setattr(stop, "wait", wait)
    try:
        if interruption == "stop":
            assert service.run(stop, max_cycles=1)["completed_cycles"] == 0
        else:
            with pytest.raises(Denied):
                service.run(stop, max_cycles=1)
        assert len([m for m, _ in fake.calls if m == "getUpdates"]) == 1 and not fake.sent
    finally:
        client.close()


def test_integration_uncertain_send_survives_read_recovery_without_resend(configured, store, monkeypatch):
    monkeypatch.setenv("F1_ASSISTANT_ONLY", "1")
    fake = FakeBot()
    fake.updates = [update(1, "/help")]
    reads = [0]

    def handler(request):
        method = request.url.path.rsplit("/", 1)[-1]
        if method == "getUpdates":
            reads[0] += 1
            if 2 <= reads[0] <= 5:
                return httpx.Response(503)
        result = fake(request)
        if method == "sendMessage":
            raise httpx.ReadTimeout("public lost receipt", request=request)
        return result

    client = client_for(configured, handler)
    stop = threading.Event()
    monkeypatch.setattr(stop, "wait", lambda _: False)
    try:
        assert (
            TelegramService(store, client, poll_seconds=0, recover_reads=True).run(stop, max_cycles=2)[
                "completed_cycles"
            ]
            == 2
        )
        assert reads[0] == 6 and len(fake.sent) == 1
        with store.transaction() as tx:
            row = tx.scalar(select(TelegramDelivery))
            assert row.state == "UNCERTAIN"
            assert tx.scalar(select(TelegramInbox)).fingerprint == digest(
                tx.scalar(select(TelegramInbox)).intent
            )
    finally:
        client.close()
