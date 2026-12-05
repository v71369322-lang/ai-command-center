"""Real PG/mock HTTP: ready reads bypass background work, never owner controls."""
import pytest
from sqlalchemy import select

from command_center.models import Audit, Control, TelegramDelivery, TelegramInbox
from command_center.personal_inbox import records
from command_center.store import Denied
from command_center.voice_read_queries import collect, pending_query, COMPLETED, QUEUED
from test_personal_inbox import personal as personal, schedule
from test_telegram_agenda import agenda as agenda
from test_telegram_bridge import message
from test_telegram_task_status import authority
from test_voice_read_queries_pg import question, answer


def drain_ack(bridge):
    while bridge.deliver_one():
        pass


def test_ready_voice_short_polls_then_sends_before_real_background_collectors(personal, store, monkeypatch):
    bridge, fake = personal
    schedule(store)
    source, result = question(bridge, 'Какие задачи на завтрашний день?')
    drain_ack(bridge)
    before = authority(store)
    observed, call, background = [], bridge.client.call, bridge.collect_results

    def request(method, body):
        if method == 'getUpdates':
            observed.append(body['timeout'])
        return call(method, body)

    def collect_background():
        body = answer(bridge, result)
        assert body is not None and fake.sent[-1]['text'] == body['text']
        with store.transaction() as session:
            assert session.get(TelegramDelivery, result['delivery_id']).state == 'SENT'
        background()

    monkeypatch.setattr(bridge.client, 'call', request)
    monkeypatch.setattr(bridge, 'collect_results', collect_background)
    assert len(bridge.poll_once(timeout=20)) == 1
    assert observed == [0] and authority(store) == before
    with store.transaction() as session:
        assert records(bridge, session) == {} and session.get(TelegramInbox, source).state == 'DONE'


def test_voice_arriving_after_pending_peek_still_beats_background_work(personal, store, monkeypatch):
    bridge, fake = personal
    result, timeouts, call = {}, [], bridge.client.call

    def request(method, body):
        if method == 'getUpdates':
            timeouts.append(body['timeout'])
            _, proposal = question(bridge, 'Мои задачи')
            result.update(proposal)
        return call(method, body)

    def background():
        assert answer(bridge, result) is not None
        assert fake.sent[-1]['text'] == answer(bridge, result)['text']

    monkeypatch.setattr(bridge.client, 'call', request)
    monkeypatch.setattr(bridge, 'collect_results', background)
    bridge.poll_once(timeout=20)
    assert timeouts == [20] and len(fake.sent) == 2  # intake acknowledgement + read answer


def test_queued_voice_is_discarded_after_late_stop_in_same_poll(personal, store, monkeypatch):
    bridge, fake = personal
    _, result = question(bridge, 'Мои задачи')
    drain_ack(bridge)
    fake.updates = [message(30, '/stop')]
    monkeypatch.setattr(bridge, 'collect_results', lambda: None)
    bridge.poll_once(timeout=20)
    with store.transaction() as session:
        completion = session.scalar(select(Audit).where(Audit.event['kind'].as_string() == COMPLETED))
        assert session.get(Control, 1).halted and completion.event['status'] == 'discarded'
        assert records(bridge, session) == {}
    assert 'Режим работы изменился' in answer(bridge, result)['text']
    assert not any('Личные задачи:' in item['text'] for item in fake.sent)


def test_voice_shares_send_budget_and_completed_query_never_requeues(personal, store, monkeypatch):
    bridge, fake = personal
    _, result = question(bridge, 'Мои задачи')
    drain_ack(bridge)
    with store.transaction() as session:
        store.check_audit(session)
        for n in range(20):
            bridge.enqueue(session, 'public-backlog-' + str(n), 'Public backlog ' + str(n))
    monkeypatch.setattr(bridge, 'collect_results', lambda: None)
    assert len(bridge.poll_once(timeout=20)) == 20
    with store.transaction() as session:
        assert session.get(TelegramDelivery, result['delivery_id']).state == 'NEW'
    assert len(bridge.poll_once(timeout=20)) == 1
    assert bridge.poll_once(timeout=0) == []
    assert sum(item['text'] == answer(bridge, result)['text'] for item in fake.sent) == 1
    with store.transaction() as session:
        assert len(list(session.scalars(select(Audit).where(Audit.event['kind'].as_string() == COMPLETED)))) == 1


def test_pending_hint_is_profile_scoped_and_excludes_completed_query(personal, store):
    bridge, _ = personal
    _, result = question(bridge, 'Мои задачи')
    with store.transaction() as session:
        assert session.scalar(select(pending_query(bridge.profile).exists()))
        assert not session.scalar(select(pending_query('f' * 64).exists()))
    assert collect(bridge) is True and answer(bridge, result) is not None
    with store.transaction() as session:
        assert not session.scalar(select(pending_query(bridge.profile).exists()))
    assert collect(bridge) is None


@pytest.mark.parametrize('fault', ['source', 'audit'])
def test_hint_does_not_authorize_changed_source_or_bypass_audit(personal, store, admin, fault):
    bridge, fake = personal
    source, result = question(bridge, 'Мои задачи')
    drain_ack(bridge)
    # Only the existing synthetic admin fixture may corrupt append-only audit.
    # The application role keeps its production restriction against UPDATE.
    with (admin if fault == 'audit' else store).transaction() as session:
        if fault == 'source':
            row = session.get(TelegramInbox, source)
            row.fingerprint = 'b' * 64
        else:
            row = session.scalar(select(Audit).where(Audit.event['kind'].as_string() == QUEUED))
            row.digest = 'b' * 64
    with pytest.raises(Denied, match='binding_invalid|audit_integrity_failure'):
        bridge.poll_once(timeout=20)
    assert answer(bridge, result) is None and len(fake.sent) == 1


def test_existing_reply_is_sent_before_voice_calendar_http(agenda, store, monkeypatch):
    bridge, calls, state = agenda
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '1')
    state['value'] = 'ok'
    _, result = question(bridge, 'Что у меня завтра?')
    did = bridge.receive(message(20, '/help'))  # personal help returns its delivery ID
    assert isinstance(did, str)
    reader = bridge.calendar.agenda

    def read(*args):
        with store.transaction() as session:
            assert session.get(TelegramDelivery, did).state == 'SENT'
        return reader(*args)

    monkeypatch.setattr(bridge.calendar, 'agenda', read)
    bridge.poll_once(timeout=20)
    assert len(calls) == 1 and 'Планёрка' in answer(bridge, result)['text']
