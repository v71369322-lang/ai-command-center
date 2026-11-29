"""Personal focus uses existing records/authority; no live provider or AI calls."""
from datetime import datetime, timezone
from types import SimpleNamespace

import pytest
from sqlalchemy import select

from command_center.models import Audit, Control
from command_center.personal_focus import CHANGED, priorities, ranked, render
from command_center.personal_inbox import parse, records
from command_center.store import Denied, canonical
from command_center.telegram_agenda import parse as agenda_parse
from command_center.telegram_bridge import TelegramBridge
from test_personal_inbox import personal as personal
from test_telegram_agenda import agenda as agenda
from test_telegram_bridge import OWNER, message
from test_telegram_task_status import authority, response


@pytest.mark.parametrize('value', ['Обзор дня', 'Мой день!', 'Что главное сегодня?'])
def test_focus_aliases_are_exact_read_only_agenda(value):
    assert agenda_parse(value) == {'kind': 'calendar_agenda', 'period': 'today', 'focus': True}


@pytest.mark.parametrize('value', ['Не показывай обзор дня', 'Обзор дня и добавь встречу',
    'Обсудим мой день', 'Приоритет №1: высокий и заверши задачу'])
def test_mixed_or_negated_request_is_not_executed(value):
    assert agenda_parse(value) is None
    assert parse(value) in (None, {'action': 'invalid_priority'})


@pytest.mark.parametrize('value,priority', [('Приоритет №1: высокий', 'high'),
    ('приоритет задачи 17: обычный', 'normal'), ('Приоритет №42: низкий!', 'low')])
def test_explicit_owner_priority(value, priority):
    assert parse(value)['priority'] == priority


@pytest.mark.parametrize('value', ['Приоритет №1: срочный', 'Приоритет №1:',
    'Приоритет №1: высокий или низкий', 'Приоритет №1: высокий, завтра'])
def test_unknown_priority_does_not_invent_a_value(value):
    assert parse(value) == {'action': 'invalid_priority'}


def test_focus_ranks_only_active_tasks_with_stable_original_order():
    items = {str(n): {'id': str(n), 'category': category, 'status': state}
        for n, category, state in [(1, 'task', 'active'), (2, 'task', 'deferred'),
        (3, 'idea', 'active'), (4, 'task', 'done'), (5, 'task', 'active'),
        (6, 'task', 'waiting'), (7, 'task', 'blocked'), (8, 'task', 'delegated'), (9, 'task', 'active')]}
    assert [r['id'] for r in ranked(items, {'5': {'priority': 'high'}})] == ['5', '1', '9']


@pytest.mark.parametrize('symbol', ['я', '😀'])
def test_marked_previews_and_calendar_status_fit_real_wire_budget(monkeypatch, symbol):
    from command_center import personal_inbox, project_inbox, attention_schedule
    now = datetime(2026, 11, 28, 21, 30, tzinfo=timezone.utc)
    bridge = SimpleNamespace(owner=OWNER, store=SimpleNamespace(now=lambda _: now))
    items = {str(n): {'id': 'profile:' + str(n), 'category': 'task', 'status': 'active',
        'title': str(n) + symbol * 490, 'due_at': None} for n in range(5)}
    monkeypatch.setattr(personal_inbox, 'records', lambda *_: items)
    monkeypatch.setattr(project_inbox, 'history', lambda *_: ({}, None))
    monkeypatch.setattr(attention_schedule, 'current', lambda *_: {'timezone': 'Europe/Moscow'})
    monkeypatch.setattr('command_center.personal_focus.priorities', lambda *_: {})
    shown = render(bridge, None, 'Google Calendar ещё не подключён. События не изменены.')
    assert '29.11.2026' in shown and 'Google Calendar ещё не подключён' in shown
    assert len(canonical({'chat_id': OWNER, 'text': shown}).encode()) <= 8192
    for item in items.values():
        if item['title'][:20] in shown:
            assert item['title'][:140] + '…' in shown
    assert '• №0' in shown
    assert 'из 5 активных' in shown


def test_integration_priority_persists_replay_reset_and_statuses_without_authority(personal, store):
    bridge, _ = personal
    before = authority(store)
    response(bridge, message(1, 'Задача: Первый пункт'))
    response(bridge, message(2, 'Задача: Второй пункт'))
    update = message(3, 'Приоритет №2: высокий')
    assert 'высокий' in response(bridge, update)
    assert response(bridge, update) == response(bridge, update)
    assert 'уже такой' in response(bridge, message(4, 'Приоритет №2: высокий'))
    restarted = TelegramBridge(store, bridge.client, OWNER)
    shown = response(restarted, message(5, 'Обзор дня'))
    assert shown.index('Второй пункт') < shown.index('Первый пункт')
    response(bridge, message(6, 'Отложи №2'))
    shown = response(bridge, message(7, 'Мой день'))
    assert 'Второй пункт' not in shown and 'отложено: 1' in shown
    response(bridge, message(8, 'Возобнови №2'))
    assert 'высокий' in response(bridge, message(9, 'Мой день'))
    response(bridge, message(10, 'Приоритет №2: обычный'))
    shown = response(bridge, message(11, 'Обзор дня'))
    assert shown.index('Первый пункт') < shown.index('Второй пункт')
    with store.transaction() as tx:
        store.check_audit(tx)
        assert len(list(tx.scalars(select(Audit).where(Audit.event['kind'].as_string() == CHANGED)))) == 2
        assert all(r['version'] == 1 or r['id'].endswith(':2') for r in records(bridge, tx).values())
    assert authority(store) == before


@pytest.mark.parametrize('state', ['halted', 'recovery'])
def test_integration_stop_blocks_priority_but_local_focus_remains_readable(personal, store, state):
    bridge, _ = personal
    response(bridge, message(1, 'Задача: Сохранённый пункт'))
    with store.transaction() as tx:
        setattr(tx.get(Control, 1), state, True)
    assert 'на паузе' in response(bridge, message(2, 'Приоритет №1: высокий'))
    assert 'Сохранённый пункт' in response(bridge, message(3, 'Обзор дня'))
    with store.transaction() as tx:
        assert not priorities(bridge, tx, records(bridge, tx))


def test_integration_task_lifecycle_and_owner_isolation(personal, store):
    bridge, _ = personal
    response(bridge, message(1, 'Задача: Тестовый пункт'))
    response(bridge, message(2, 'Идея: Тестовая идея'))
    assert 'Нужна незавершённая' in response(bridge, message(3, 'Приоритет №2: высокий'))
    assert 'Нужна незавершённая' in response(bridge, message(4, 'Приоритет №99: высокий'))
    response(bridge, message(5, 'Приоритет №1: высокий'))
    response(bridge, message(6, '/archive_request 1'))
    assert 'Тестовый пункт' not in response(bridge, message(7, 'Обзор дня'))
    response(bridge, message(8, '/restore_request 1'))
    assert 'Тестовый пункт' in response(bridge, message(9, 'Обзор дня'))
    response(bridge, message(10, 'Это идея №1'))
    assert 'Тестовый пункт' not in response(bridge, message(11, 'Обзор дня'))
    other = TelegramBridge(store, bridge.client, OWNER + 1)
    with store.transaction() as tx:
        assert 'Тестовый пункт' not in render(other, tx, 'Не подключён')
    with pytest.raises(Denied):
        bridge.receive(message(12, 'Приоритет №1: высокий', owner=OWNER+1, chat=OWNER+1))


def test_integration_done_task_not_promoted_or_reactivated(personal, store):
    bridge, _ = personal
    response(bridge, message(1, 'Задача: Завершённый пункт'))
    response(bridge, message(2, 'Готово №1'))
    assert 'Нужна незавершённая' in response(bridge, message(3, 'Приоритет №1: высокий'))
    assert 'Завершённый пункт' not in response(bridge, message(4, 'Обзор дня'))


def test_integration_reminder_count_uses_owner_day_and_does_not_schedule_notifications(personal, store, monkeypatch):
    from test_personal_inbox import schedule
    from command_center.models import TelegramInbox
    bridge, _ = personal
    schedule(store)
    now = datetime(2026, 11, 28, 21, 30, tzinfo=timezone.utc)
    monkeypatch.setattr(store, 'now', lambda _: now)
    for n, day in [(1, '2026-11-29'), (2, '2026-11-30')]:
        # Relative parsing is deliberately avoided: test database clock is real.
        response(bridge, message(n, f'Напомни {day} в 10:00 Тестовый пункт'))
    shown = response(bridge, message(3, 'Обзор дня'))
    assert '29.11.2026' in shown and 'на сегодня: 1' in shown
    assert 'Активных задач нет' in shown
    with store.transaction() as tx:
        assert all(r['category'] == 'reminder' for r in records(bridge, tx).values())
        assert all(tx.get(TelegramInbox, r['id']).task_id is None for r in records(bridge, tx).values())
        assert not list(tx.scalars(select(Audit).where(
            Audit.event['kind'].as_string() == 'personal_inbox_reminder_queued')))


@pytest.mark.parametrize('mode_value', ['ok', 'timeout', 'stop'])
def test_integration_google_focus_one_read_outside_lock_and_no_writes(agenda, store, monkeypatch, mode_value):
    bridge, calls, mode = agenda
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '1')
    response(bridge, message(1, 'Задача: Локальный пункт'))
    mode['value'] = mode_value
    update = message(2, 'Обзор дня')
    shown = response(bridge, update)
    assert response(bridge, update) == shown
    assert len(calls) == 1 and calls[0].method == 'GET'
    if mode_value == 'stop':
        assert 'Режим работы изменился' in shown and 'Планёрка' not in shown
    else:
        assert 'Локальный пункт' in shown
        assert ('Планёрка' in shown) == (mode_value == 'ok')
        assert ('Не удалось получить' in shown) == (mode_value == 'timeout')


def test_integration_corrupt_priority_history_is_refused(personal, store):
    bridge, _ = personal
    response(bridge, message(1, 'Задача: Пункт'))
    with store.transaction() as tx:
        from command_center.models import TelegramInbox
        source = tx.get(TelegramInbox, bridge.profile+':1')
        store.audit(tx, CHANGED, 'owner', profile=bridge.profile, request_id=source.id,
            request_fingerprint=source.fingerprint, version=2,
            document={'priority': 'high', 'title_hash': 'a'*64}, document_hash='b'*64)
    with store.transaction() as tx:
        with pytest.raises(Denied, match='personal_priority_history_invalid'):
            priorities(bridge, tx, records(bridge, tx))
