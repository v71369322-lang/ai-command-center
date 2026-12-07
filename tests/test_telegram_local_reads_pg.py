"""Real Control locks/history/outbox; HTTP is the existing fixed mock only."""
import pytest
from sqlalchemy import select, update, func
from sqlalchemy.exc import OperationalError

from command_center.models import Audit, Control, TelegramInbox, TelegramDelivery
from command_center.personal_inbox import records
from command_center.store import Denied
from test_personal_inbox import personal as personal, schedule
from test_telegram_bridge import message
from test_voice_atomic_publication_pg import counted_audit


@pytest.mark.parametrize('phrase', ['Мои задачи', 'Какие задачи на завтрашний день?'])
def test_new_local_read_is_one_full_audit_under_same_control_lock_and_replay_is_noop(
        personal, store, monkeypatch, phrase):
    import command_center.voice_read_queries as module
    bridge, _ = personal
    schedule(store)
    audits = counted_audit(store, monkeypatch)
    original = module.local_render
    renders = []

    def render(service, session, intent):
        assert audits == [session]
        with store.engine.connect() as competitor:
            with pytest.raises(OperationalError) as error:
                competitor.execute(select(Control).where(Control.id == 1).with_for_update(nowait=True))
            assert error.value.orig.sqlstate == '55P03'
        renders.append(True)
        return original(service, session, intent)

    monkeypatch.setattr(module, 'local_render', render)
    result = bridge.receive(message(10, phrase))
    assert result['state'] == 'DONE' and result['task_id'] is None
    assert len(audits) == 1 and renders == [True]
    assert bridge.receive(message(10, phrase)) == result
    assert renders == [True]
    with store.transaction() as session:
        deliveries = list(session.scalars(select(TelegramDelivery)))
        assert len(deliveries) == 1 and not deliveries[0].body.get('reply_markup')
        assert records(bridge, session) == {}
        assert len(list(session.scalars(select(Audit).where(
            Audit.event['kind'].as_string() == 'telegram_update_received')))) == 1
    with pytest.raises(Denied, match='reused_with_different_content'):
        bridge.receive(message(10, 'Идея: другое содержимое'))


def test_new_mutation_keeps_durable_intake_and_existing_separate_apply(personal, store, monkeypatch):
    bridge, _ = personal
    original = bridge._apply_pending
    observed = []

    def apply(iid, intent):
        with store.transaction() as session:
            assert session.get(TelegramInbox, iid).state == 'RECEIVED'
            assert session.scalar(select(func.count()).select_from(TelegramDelivery)) == 0
        observed.append(True)
        return original(iid, intent)

    monkeypatch.setattr(bridge, '_apply_pending', apply)
    bridge.receive(message(1, 'Идея: новая коробка'))
    assert observed == [True]
    with store.transaction() as session:
        assert len(records(bridge, session)) == 1


def test_local_read_preserves_active_meeting_context(personal, store, monkeypatch):
    from command_center.calendar_dialogue import UPDATED
    bridge, _ = personal
    schedule(store)
    bridge.receive(message(1, 'Запиши мне завтра встречу'))
    audits = counted_audit(store, monkeypatch)
    bridge.receive(message(2, 'Мои задачи'))
    assert len(audits) == 1
    with store.transaction() as session:
        history = list(session.scalars(select(Audit).where(Audit.event['kind'].as_string() == UPDATED)))
        assert len(history) == 1 and history[0].event['state'] == 'OPEN'
        assert records(bridge, session) == {}


def test_local_read_does_not_skip_semantic_meeting_history_validation(personal, store):
    from command_center.calendar_dialogue import UPDATED
    bridge, _ = personal
    with store.transaction() as session:
        store.audit(session, UPDATED, 'owner', profile=bridge.profile,
                    fields={}, fields_hash='f' * 64, state='OPEN')
    with pytest.raises(Denied, match='calendar_dialogue_history_invalid'):
        bridge.receive(message(1, 'Мои задачи'))
    with store.transaction() as session:
        assert session.scalar(select(func.count()).select_from(TelegramInbox)) == 0
        assert session.scalar(select(func.count()).select_from(TelegramDelivery)) == 0


def test_existing_received_read_keeps_recovery_path(personal, store, monkeypatch):
    bridge, _ = personal
    with monkeypatch.context() as patch:
        patch.setattr('command_center.telegram_local_reads.parse', lambda _: None)
        patch.setattr(bridge, '_apply_pending', lambda *_: None)
        result = bridge.receive(message(1, 'Мои задачи'))
        assert result is None  # fixture crash after the original durable intake
    bridge.resume_pending()
    with store.transaction() as session:
        row = session.scalar(select(TelegramInbox))
        assert row.state == 'DONE' and records(bridge, session) == {}
        assert session.scalar(select(func.count()).select_from(TelegramDelivery)) == 1


@pytest.mark.parametrize('position', ['first', 'middle', 'last'])
def test_full_atomic_read_still_detects_historical_corruption(personal, store, admin, position):
    bridge, fake = personal
    schedule(store)
    with store.transaction() as session:
        store.audit(session, 'fixture_history', 'system')
        store.audit(session, 'fixture_history', 'system')
    with admin.engine.begin() as conn:
        ids = list(conn.scalars(select(Audit.sequence).order_by(Audit.sequence)))
        index = {'first': 0, 'middle': len(ids) // 2, 'last': -1}[position]
        conn.execute(update(Audit).where(Audit.sequence == ids[index]).values(digest='f' * 64))
    with pytest.raises(Denied, match='audit_integrity_failure'):
        bridge.receive(message(1, 'Мои задачи'))
    with store.transaction() as session:
        assert session.scalar(select(func.count()).select_from(TelegramInbox)) == 0
        assert session.scalar(select(func.count()).select_from(TelegramDelivery)) == 0
    assert fake.sent == []


@pytest.mark.parametrize('boundary', ['after_audit', 'after_render'])
def test_runtime_revocation_rolls_back_atomic_intake_and_reply(personal, store, monkeypatch, boundary):
    import command_center.voice_read_queries as module
    bridge, _ = personal
    check, original = store.check_audit, module.local_render
    state = {'audited': False, 'rendered': False}

    def audit(session):
        check(session)
        state['audited'] = True

    def render(*args):
        value = original(*args)
        state['rendered'] = True
        return value

    def guard():
        if state['audited' if boundary == 'after_audit' else 'rendered']:
            raise Denied('fixture_runtime_revoked')

    monkeypatch.setattr(store, 'check_audit', audit)
    monkeypatch.setattr(module, 'local_render', render)
    monkeypatch.setattr(bridge, 'guard', guard)
    with pytest.raises(Denied, match='runtime_revoked'):
        bridge.receive(message(1, 'Мои задачи'))
    assert state['rendered'] == (boundary == 'after_render')
    with store.transaction() as session:
        assert session.scalar(select(func.count()).select_from(TelegramInbox)) == 0
        assert session.scalar(select(func.count()).select_from(TelegramDelivery)) == 0


def test_empty_recovery_hints_do_not_acquire_control(personal, store):
    bridge, _ = personal
    with store.transaction():
        # A second locked transaction would fail NOWAIT/timeout. The hints are
        # only SELECT EXISTS and cannot recover, apply or send anything.
        assert tuple(bridge.recovery_hints()) == (False, False)


def test_idle_poll_skips_empty_recovery_locks_but_verifies_history_before_http(
        personal, store, monkeypatch):
    bridge, _ = personal
    audits = counted_audit(store, monkeypatch)
    monkeypatch.setattr(bridge, 'recover', lambda: pytest.fail('empty recovery must not enter admission'))
    monkeypatch.setattr(bridge, 'resume_pending', lambda: pytest.fail('empty resume must not enter admission'))
    monkeypatch.setattr(bridge, 'collect_results', lambda: None)
    monkeypatch.setattr(bridge, 'deliver_one', lambda: None)
    monkeypatch.setattr('command_center.voice_read_queries.collect', lambda _: None)
    original = bridge.client.call

    def call(method, body):
        assert method == 'getUpdates' and len(audits) == 1
        return original(method, body)

    monkeypatch.setattr(bridge.client, 'call', call)
    bridge.poll_once()
    assert len(audits) == 1


def test_intake_arriving_after_negative_hint_is_not_lost_or_long_polled(personal, store, monkeypatch):
    bridge, _ = personal
    hint = bridge.recovery_hints
    apply = bridge._apply_pending
    calls = []

    def race():
        result = hint()
        with monkeypatch.context() as patch:
            patch.setattr(bridge, '_apply_pending', lambda *_: None)
            bridge.receive(message(5, 'Идея: после пустой проверки'))
        return result

    monkeypatch.setattr(bridge, 'recovery_hints', race)
    original = bridge.client.call

    def call(method, body):
        if method == 'getUpdates':
            calls.append(body['timeout'])
        return original(method, body)

    monkeypatch.setattr(bridge.client, 'call', call)
    bridge.poll_once(timeout=20)
    assert calls == [0]
    with store.transaction() as session:
        assert session.scalar(select(TelegramInbox)).state == 'RECEIVED'
    monkeypatch.setattr(bridge, 'recovery_hints', hint)
    monkeypatch.setattr(bridge, '_apply_pending', apply)
    bridge.poll_once(timeout=20)
    with store.transaction() as session:
        # Personal records intentionally retain NEEDS_PLANNING, unlike a
        # completed read. Prove the existing mutation path ran exactly once.
        assert session.scalar(select(TelegramInbox)).state == 'NEEDS_PLANNING'
        saved = list(records(bridge, session).values())
        assert len(saved) == 1 and saved[0]['title'] == 'после пустой проверки'
        assert saved[0]['category'] == 'idea'
        assert session.scalar(select(TelegramDelivery)).state == 'SENT'


def test_positive_hint_preserves_uncertain_recovery_without_resend(personal, store):
    bridge, fake = personal
    bridge.receive(message(1, 'Мои задачи'))
    with store.transaction() as session:
        row = session.scalar(select(TelegramDelivery))
        row.state, row.deadline = 'SENDING', store.now(session)
    assert tuple(bridge.recovery_hints()) == (True, False)
    bridge.poll_once()
    with store.transaction() as session:
        assert session.scalar(select(TelegramDelivery)).state == 'UNCERTAIN'
    assert fake.sent == []


def test_negative_hints_never_bypass_poll_integrity(personal, store, admin):
    bridge, fake = personal
    with admin.engine.begin() as conn:
        conn.execute(update(Audit).values(digest='f' * 64))
    assert tuple(bridge.recovery_hints()) == (False, False)
    with pytest.raises(Denied, match='audit_integrity_failure'):
        bridge.poll_once()
    assert fake.sent == []
