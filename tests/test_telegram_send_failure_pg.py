"""Actual voice query/outbox/audit with configured public mock HTTP; no live sends."""
import json

import httpx
import pytest
from sqlalchemy import select, update
from sqlalchemy.exc import OperationalError

from command_center.models import Audit, TelegramDelivery, TelegramInbox
from command_center.personal_inbox import records
from command_center.store import Denied
from command_center.telegram_bridge import TelegramBridge
from command_center.voice_read_queries import collect, COMPLETED
from test_personal_inbox import schedule
from test_telegram_service import configured as configured, client_for, FakeBot, OWNER
from test_voice_read_queries_pg import question

PRIVATE = 'PRIVATE_FIXTURE_DO_NOT_STORE_IN_AUDIT'


@pytest.mark.parametrize('kind,category,phase,status', [
    ('http403', 'http_status', 'http', 403),
    ('http429', 'http_status', 'http', 429),
    ('http502', 'http_status', 'http', 502),
    ('timeout', 'timeout', 'http', None),
    ('receipt', 'receipt', 'receipt', None),
    ('before', 'denied', 'before_http', None),
    ('after', 'denied', 'after_response', None),
    ('unexpected', 'unexpected', 'http', None),
    ('db_before', 'database', 'before_http', None),
    ('db_after', 'database', 'after_response', None),
])
def test_real_voice_answer_uncertainty_has_safe_cause_and_never_resends(
        configured, store, monkeypatch, kind, category, phase, status):
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '1')
    fake = FakeBot()
    armed, attempts = [], []

    def handle(request):
        if not armed:
            return fake(request)
        assert request.url.path.endswith('/sendMessage')
        attempts.append(True)
        if kind.startswith('http'):
            return httpx.Response(status, json={'ok': False, 'description': PRIVATE,
                'parameters': {'retry_after': 3}})
        if kind == 'timeout':
            raise httpx.ReadTimeout(PRIVATE, request=request)
        if kind == 'receipt':
            return httpx.Response(200, json={'ok': True, 'result': {'message_id': True,
                                                                        'chat': {'id': OWNER}}})
        if kind == 'unexpected':
            raise RuntimeError(PRIVATE)
        return fake(request)

    client = client_for(configured, handle)
    bridge = TelegramBridge(store, client, OWNER)
    try:
        schedule(store)
        source, proposal = question(bridge, 'Какие задачи на завтрашний день?')
        while bridge.deliver_one() is not None:
            pass  # Existing durable acknowledgement only; no readback card.
        collect(bridge)
        armed.append(True)
        guards = []

        def guard():
            guards.append(True)
            if len(guards) == (3 if kind in {'after', 'db_after'} else 2):
                if kind in {'db_before', 'db_after'}:
                    raise OperationalError('select ' + PRIVATE, {'secret': PRIVATE}, RuntimeError(PRIVATE))
                raise Denied('telegram_leadership_lost') from RuntimeError(PRIVATE)

        if kind in {'before', 'after', 'db_before', 'db_after'}:
            client.runtime_guard = guard
        result = bridge.deliver_one()
        assert result == {'id': proposal['delivery_id'], 'state': 'UNCERTAIN'}
        client.runtime_guard = None
        assert len(attempts) == (0 if kind in {'before', 'db_before'} else 1)
        with store.transaction() as session:
            store.check_audit(session)
            row = session.get(TelegramDelivery, result['id'])
            assert row.state == 'UNCERTAIN' and row.message_id is None
            assert row.body['text'].startswith('Задачи на завтра')
            failures = list(session.scalars(select(Audit).where(
                Audit.event['kind'].as_string() == 'telegram_delivery_uncertain')))
            assert len(failures) == 1
            event = failures[0].event
            assert event['method'] == 'sendMessage'
            assert event['failure']['kind'] == category and event['failure']['phase'] == phase
            assert event['failure']['http_status'] == status
            assert PRIVATE not in json.dumps(event)
            assert records(bridge, session) == {} and session.get(TelegramInbox, source).state == 'DONE'
            assert len(list(session.scalars(select(Audit).where(
                Audit.event['kind'].as_string() == COMPLETED)))) == 1
        collect(bridge)
        bridge.recover()
        assert bridge.deliver_one() is None
        assert len(attempts) == (0 if kind in {'before', 'db_before'} else 1)
    finally:
        client.close()


def test_failure_metadata_is_inside_the_existing_verified_audit_chain(configured, store, admin, monkeypatch):
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '1')

    def fail(_):
        raise httpx.ReadTimeout(PRIVATE)

    client = client_for(configured, fail)
    bridge = TelegramBridge(store, client, OWNER)
    try:
        with store.transaction() as session:
            bridge.enqueue(session, 'public-fixture-reply', 'Public fixture reply')
        assert bridge.deliver_one()['state'] == 'UNCERTAIN'
        with store.transaction() as session:
            store.check_audit(session)
            row = session.scalar(select(Audit).where(Audit.event['kind'].as_string() == 'telegram_delivery_uncertain'))
            identity, changed = row.sequence, dict(row.event)
        changed['failure'] = {**changed['failure'], 'code': 'tampered'}
        with admin.engine.begin() as connection:
            connection.execute(update(Audit).where(Audit.sequence == identity).values(event=changed))
        with pytest.raises(Denied, match='audit'):
            with store.transaction() as session:
                store.check_audit(session)
    finally:
        client.close()
