from datetime import datetime, timedelta, timezone
from uuid import uuid4

import pytest
from sqlalchemy import select

from command_center.attention_schedule import collect, configure, current as schedule, delivery_health, NOTICE
from command_center.models import Audit, Control, TelegramDelivery
from command_center.personal_briefings import current, fresh, slot_time, EVENT
from command_center.personal_inbox import parse
from command_center.store import Denied, canonical
from command_center.telegram_bridge import TelegramBridge
from test_personal_inbox import personal as personal
from test_telegram_bridge import OWNER, message
from test_telegram_task_status import response, authority

CONFIG = 'Брифинги: утро 09:00, вечер 21:00, неделя вс 18:00'
SUNDAY = datetime(2026, 11, 29, 6, 5, tzinfo=timezone.utc)


@pytest.mark.parametrize('value,action', [('Мои брифинги', 'briefing_status'),
    ('Расписание брифингов', 'briefing_status'), ('Брифинги: выключить', 'briefing_change'),
    ('Предпросмотр утреннего брифинга', 'briefing_preview'),
    ('Предпросмотр вечернего брифинга', 'briefing_preview'),
    ('Предпросмотр недельного брифинга', 'briefing_preview'), (CONFIG, 'briefing_change')])
def test_explicit_briefing_commands(value, action):
    assert parse(value)['action'] == action


@pytest.mark.parametrize('value', ['Брифинги: утро 25:00, вечер 21:00, неделя вс 18:00',
    'Брифинги: утро 09:00, вечер 09:00, неделя вс 18:00', CONFIG+' и удали задачу',
    'Брифинги: включить', 'Брифинги: утро завтра, вечер потом'])
def test_ambiguous_or_incomplete_configuration_is_not_activated(value):
    assert parse(value) == {'action': 'invalid_briefing'}


@pytest.mark.parametrize('value', ['Не включай брифинги', 'Обсудим мои брифинги',
    'Заметка: '+CONFIG])
def test_mentions_do_not_change_configuration(value):
    result = parse(value)
    assert result is None or result['action'] == 'create'


@pytest.mark.parametrize('minutes,valid', [(0, True), (30, True), (31, False), (-1, False), (1440, False)])
def test_only_fresh_current_slot_is_eligible(minutes, valid):
    now = datetime(2026, 11, 29, 6, tzinfo=timezone.utc)+timedelta(minutes=minutes)
    assert fresh('2026-11-29T09:00', {'timezone': 'Europe/Moscow'}, now) is valid


@pytest.mark.parametrize('slot', ['2026-03-29T02:30', '2026-10-25T02:30'])
def test_nonexistent_or_ambiguous_dst_clock_is_skipped(slot):
    assert slot_time(slot, 'Europe/Berlin') is None


def setup(bridge, store, monkeypatch, clock):
    configure(store, 'owner', {'enabled': True, 'timezone': 'Europe/Moscow',
        'report_times': ['09:00'], 'quiet_start': '23:00', 'quiet_end': '08:00'}, 0, str(uuid4()))
    monkeypatch.setattr(store, 'now', lambda _: clock['now'])
    response(bridge, message(1, CONFIG))


def receipts(store):
    with store.transaction() as tx:
        return [r.event for r in tx.scalars(select(Audit).where(
            Audit.event['kind'].as_string() == NOTICE,
            Audit.event['personal_briefing'].as_string().in_(['morning', 'evening', 'weekly'])))]


def test_integration_default_disabled_status_and_preview_do_not_activate(personal, store):
    bridge, _ = personal
    before = authority(store)
    assert 'не настроены' in response(bridge, message(1, 'Мои брифинги'))
    assert 'Утренний брифинг' in response(bridge, message(2, 'Предпросмотр утреннего брифинга'))
    with store.transaction() as tx:
        assert current(bridge, tx, schedule(tx))['configured'] is False
        assert collect(bridge, tx) is None
    assert authority(store) == before


def test_integration_explicit_config_replay_noop_restart_and_shared_schedule(personal, store, monkeypatch):
    bridge, _ = personal
    clock = {'now': SUNDAY}
    setup(bridge, store, monkeypatch, clock)
    assert response(bridge, message(1, CONFIG)) == response(bridge, message(2, CONFIG))
    restarted = TelegramBridge(store, bridge.client, OWNER)
    assert '09:00' in response(restarted, message(3, 'Мои брифинги'))
    with store.transaction() as tx:
        state = current(bridge, tx, schedule(tx))
        assert state['version'] == 1 and state['enabled'] and not state['stale']
        assert schedule(tx)['report_times'] == ['09:00', '18:00', '21:00']
        assert schedule(tx)['timezone'] == 'Europe/Moscow'


def test_integration_three_types_share_outbox_and_are_once_per_slot(personal, store, monkeypatch):
    bridge, _ = personal
    clock = {'now': SUNDAY}
    setup(bridge, store, monkeypatch, clock)
    response(bridge, message(2, 'Задача: Проверить каталог'))
    for hour, mode in [(6, 'morning'), (15, 'weekly'), (18, 'evening')]:
        clock['now'] = SUNDAY.replace(hour=hour)
        with store.transaction() as tx:
            first = collect(bridge, tx)
        restarted = TelegramBridge(store, bridge.client, OWNER)
        with store.transaction() as tx:
            assert collect(restarted, tx) == first
            row = tx.get(TelegramDelivery, first)
            assert 'Проверить каталог' in row.body['text']
            assert len(canonical(row.body).encode()) <= 8192
        assert receipts(store)[-1]['personal_briefing'] == mode
    assert len(receipts(store)) == 3


def test_integration_weekday_and_expired_slots_are_skipped_with_truthful_health(personal, store, monkeypatch):
    bridge, _ = personal
    clock = {'now': SUNDAY+timedelta(days=1, hours=9)}
    setup(bridge, store, monkeypatch, clock)
    with store.transaction() as tx:
        assert collect(bridge, tx) is None
        assert delivery_health(tx, clock['now'])['state'] == 'suppressed'
    clock['now'] = SUNDAY+timedelta(days=2, minutes=40)
    with store.transaction() as tx:
        assert collect(bridge, tx) is None
        assert delivery_health(tx, clock['now'])['state'] == 'suppressed'
    assert not receipts(store)


@pytest.mark.parametrize('reason', ['off', 'schedule_changed', 'halted', 'expired'])
def test_integration_unsent_personal_report_is_cancelled_before_transport(personal, store, monkeypatch, reason):
    from command_center.personal_briefings import delivery_allowed
    bridge, _ = personal
    clock = {'now': SUNDAY}
    setup(bridge, store, monkeypatch, clock)
    with store.transaction() as tx:
        delivery = collect(bridge, tx)
    if reason == 'off':
        response(bridge, message(2, 'Брифинги: выключить'))
    elif reason == 'schedule_changed':
        with store.transaction() as tx:
            old = schedule(tx)
        configure(store, 'owner', {key: old[key] for key in ('enabled', 'timezone', 'report_times',
            'quiet_start', 'quiet_end')} | {'report_times': ['10:00']}, old['version'], str(uuid4()))
    elif reason == 'halted':
        with store.transaction() as tx:
            tx.get(Control, 1).halted = True
    else:
        clock['now'] += timedelta(minutes=31)
    with store.transaction() as tx:
        row = tx.get(TelegramDelivery, delivery)
        assert not delivery_allowed(bridge, tx, row) and row.state == 'CANCELLED'
        assert delivery_health(tx, clock['now'])['state'] == 'suppressed'


def test_integration_critical_technical_alerts_survive_personal_disable(personal, store, monkeypatch):
    bridge, _ = personal
    clock = {'now': SUNDAY}
    setup(bridge, store, monkeypatch, clock)
    response(bridge, message(2, 'Брифинги: выключить'))
    with store.transaction() as tx:
        tx.get(Control, 1).recovery = True
        delivery = collect(bridge, tx)
        assert 'Критическ' in tx.get(TelegramDelivery, delivery).body['text']
    assert not receipts(store)


def test_integration_no_timezone_quiet_hours_or_stopped_activation(personal, store, monkeypatch):
    bridge, _ = personal
    assert 'Сначала настройте' in response(bridge, message(1, CONFIG))
    clock = {'now': SUNDAY}
    configure(store, 'owner', {'enabled': False, 'timezone': 'Europe/Moscow',
        'report_times': ['09:00'], 'quiet_start': '23:00', 'quiet_end': '08:00'}, 0, str(uuid4()))
    monkeypatch.setattr(store, 'now', lambda _: clock['now'])
    assert 'тихие часы' in response(bridge, message(2, CONFIG.replace('09:00', '07:00')))
    with store.transaction() as tx:
        tx.get(Control, 1).halted = True
    assert 'на паузе' in response(bridge, message(3, CONFIG))
    assert 'выключены' in response(bridge, message(4, 'Брифинги: выключить'))
    with store.transaction() as tx:
        assert not schedule(tx)['enabled']


def test_integration_owner_profile_and_authority_boundary(personal, store, monkeypatch):
    bridge, _ = personal
    before = authority(store)
    setup(bridge, store, monkeypatch, {'now': SUNDAY})
    with pytest.raises(Denied):
        bridge.receive(message(2, CONFIG, owner=OWNER+1, chat=OWNER+1))
    other = TelegramBridge(store, bridge.client, OWNER+1)
    with store.transaction() as tx:
        assert not current(other, tx, schedule(tx))['configured']
    assert authority(store) == before


def test_integration_actual_sender_uses_guard_and_uncertain_is_not_retried(personal, store, monkeypatch):
    bridge, fake = personal
    clock = {'now': SUNDAY}
    setup(bridge, store, monkeypatch, clock)
    # Consume ordinary configuration replies, then test the actual delivery admission.
    while bridge.deliver_one():
        pass
    with store.transaction() as tx:
        delivery = collect(bridge, tx)
    original = bridge.client.call
    def lose(method, body):
        if method == 'sendMessage':
            raise RuntimeError('synthetic lost reply')
        return original(method, body)
    monkeypatch.setattr(bridge.client, 'call', lose)
    assert bridge.deliver_one() == {'id': delivery, 'state': 'UNCERTAIN'}
    assert bridge.deliver_one() is None
    with store.transaction() as tx:
        assert collect(bridge, tx) == delivery
        assert tx.get(TelegramDelivery, delivery).state == 'UNCERTAIN'


def test_integration_real_sender_cancels_disabled_report_without_http(personal, store, monkeypatch):
    bridge, fake = personal
    setup(bridge, store, monkeypatch, {'now': SUNDAY})
    while bridge.deliver_one():
        pass
    with store.transaction() as tx:
        delivery = collect(bridge, tx)
    response(bridge, message(2, 'Брифинги: выключить'))
    sent = len(fake.sent)
    assert bridge.deliver_one() == {'id': delivery, 'state': 'CANCELLED'}
    assert len(fake.sent) == sent


def test_integration_profile_version_corruption_refuses_schedule_use(personal, store, monkeypatch):
    from command_center.store import digest
    bridge, _ = personal
    setup(bridge, store, monkeypatch, {'now': SUNDAY})
    with store.transaction() as tx:
        anchor = tx.scalar(select(Audit).where(Audit.event['kind'].as_string() == EVENT))
        doc = anchor.event['document']
        store.audit(tx, EVENT, 'owner', profile=bridge.profile, version=3,
                    document=doc, document_hash=digest(doc), source_iid='synthetic')
    with store.transaction() as tx:
        with pytest.raises(Denied, match='personal_briefing_history_invalid'):
            current(bridge, tx, schedule(tx))
