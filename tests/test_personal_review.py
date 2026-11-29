from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

import pytest

from command_center.models import Control
from command_center.personal_inbox import parse, records
from command_center.personal_review import render, summarize
from command_center.store import Denied, canonical
from command_center.telegram_bridge import TelegramBridge
from test_personal_inbox import personal as personal
from test_telegram_bridge import OWNER, message
from test_telegram_task_status import authority, response

NOW = datetime(2026, 11, 29, 18, tzinfo=timezone.utc)


@pytest.mark.parametrize('value,period', [('Вечерняя сверка', 'day'), ('Итоги дня!', 'day'),
    ('Что сделано сегодня?', 'day'), ('Недельный обзор', 'week'), ('Итоги недели', 'week')])
def test_review_aliases(value, period):
    assert parse(value) == {'action': 'personal_review', 'period': period}


@pytest.mark.parametrize('value', ['Не показывай итоги дня', 'Итоги дня и заверши задачу',
    'Мы обсуждали недельный обзор', 'Итоги недели и перенеси встречи'])
def test_mentions_and_mixed_actions_are_not_review_commands(value):
    assert parse(value) is None


def event(rid, state, when, category='task'):
    return {'request_id': rid, 'time': when.isoformat(), 'document': {'category': category, 'status': state}}


def test_completions_reopened_and_reclassified_are_not_invented_progress():
    items = {'1': {'category': 'task', 'status': 'active'}, '2': {'category': 'task', 'status': 'done'},
             '3': {'category': 'idea', 'status': 'active'}, '4': {'category': 'task', 'status': 'active'}}
    events = [event('1', 'active', NOW-timedelta(days=8)), event('1', 'done', NOW-timedelta(hours=3)),
        event('1', 'active', NOW-timedelta(hours=2)), event('2', 'active', NOW-timedelta(days=3)),
        event('2', 'done', NOW), event('3', 'active', NOW, 'idea'), event('4', 'active', NOW, 'note'),
        event('4', 'active', NOW)]
    result = summarize(items, events, NOW-timedelta(days=1), NOW)
    assert result['added'] == {'4'} and result['completed'] == {'2'} and result['resumed'] == {'1'}


def test_period_boundaries_do_not_count_older_or_future_events():
    items = {str(n): {'category': 'task', 'status': 'active'} for n in range(4)}
    start = NOW-timedelta(days=1)
    events = [event(str(n), 'active', when) for n, when in enumerate([
        start-timedelta(microseconds=1), start, NOW, NOW+timedelta(microseconds=1)])]
    assert summarize(items, events, start, NOW)['added'] == {'1', '2'}


def test_invalid_naive_audit_time_is_refused():
    with pytest.raises(Denied, match='personal_review_time_invalid'):
        summarize({}, [event('1', 'active', NOW.replace(tzinfo=None))], NOW, NOW)


@pytest.mark.parametrize('symbol', ['я', '😀'])
def test_review_wire_budget_with_two_long_sections(monkeypatch, symbol):
    from command_center import attention_schedule, personal_inbox, project_inbox, personal_review
    items = {'test:'+str(n): {'id': 'test:'+str(n), 'category': 'task', 'status': 'done' if n < 4 else 'active',
        'title': str(n) + symbol*490} for n in range(8)}
    rows = [SimpleNamespace(event=event(rid, item['status'], NOW)) for rid, item in items.items()]
    bridge = SimpleNamespace(owner=OWNER, profile='test', store=SimpleNamespace(now=lambda _: NOW))
    session = SimpleNamespace(scalars=lambda _: rows)
    monkeypatch.setattr(personal_inbox, 'records', lambda *_: items)
    monkeypatch.setattr(attention_schedule, 'current', lambda *_: {'timezone': 'Europe/Moscow'})
    monkeypatch.setattr(project_inbox, 'history', lambda *_: ({}, None))
    monkeypatch.setattr(personal_review, 'priorities', lambda *_: {})
    shown = render(bridge, session, 'week')
    assert len(canonical({'chat_id': OWNER, 'text': shown}).encode()) <= 8192
    assert 'архив и другие системы не учитываются' in shown and '…' in shown


def test_integration_review_replay_restart_and_authority(personal, store, monkeypatch):
    bridge, _ = personal
    before = authority(store)
    monkeypatch.setattr(store, 'now', lambda _: NOW)
    response(bridge, message(1, 'Задача: Первый пункт'))
    response(bridge, message(2, 'Задача: Второй пункт'))
    response(bridge, message(3, 'Идея: Тестовая идея'))
    response(bridge, message(4, 'Готово №1'))
    update = message(5, 'Итоги дня')
    shown = response(bridge, update)
    assert 'Добавлены в задачи за период: 2' in shown and 'сейчас завершены: 1' in shown
    assert 'Первый пункт' in shown and 'Второй пункт' in shown and 'Тестовая идея' not in shown
    restarted = TelegramBridge(store, bridge.client, OWNER)
    assert response(restarted, update) == shown
    assert authority(store) == before


@pytest.mark.parametrize('field', ['halted', 'recovery'])
def test_integration_review_is_readable_during_stop(personal, store, field):
    bridge, _ = personal
    response(bridge, message(1, 'Задача: Сохранённый пункт'))
    with store.transaction() as tx:
        setattr(tx.get(Control, 1), field, True)
    before = authority(store)
    assert 'Сохранённый пункт' in response(bridge, message(2, 'Недельный обзор'))
    assert authority(store) == before


def test_integration_archive_and_profile_boundaries(personal, store):
    bridge, _ = personal
    response(bridge, message(1, 'Задача: Скрываемый пункт'))
    response(bridge, message(2, '/archive_request 1'))
    assert 'Скрываемый пункт' not in response(bridge, message(3, 'Итоги дня'))
    response(bridge, message(4, '/restore_request 1'))
    other = TelegramBridge(store, bridge.client, OWNER+1)
    with store.transaction() as tx:
        assert 'Скрываемый пункт' not in render(other, tx, 'week')
    with pytest.raises(Denied):
        bridge.receive(message(5, 'Итоги дня', owner=OWNER+1, chat=OWNER+1))


def test_integration_week_uses_owner_timezone_and_reopening(personal, store, monkeypatch):
    bridge, _ = personal
    clock = {'now': NOW-timedelta(days=2)}
    monkeypatch.setattr(store, 'now', lambda _: clock['now'])
    response(bridge, message(1, 'Задача: Ранний пункт'))
    response(bridge, message(2, 'Готово №1'))
    clock['now'] = NOW
    response(bridge, message(3, 'Возобнови №1'))
    daily = response(bridge, message(4, 'Итоги дня'))
    weekly = response(bridge, message(5, 'Недельный обзор'))
    assert 'Добавлены в задачи за период: 0' in daily
    assert 'Добавлены в задачи за период: 1' in weekly
    assert 'сейчас завершены: 0' in weekly and 'сейчас активны: 1' in weekly
    assert '23.11.2026 00:00' in weekly and 'Europe/Moscow' in weekly


def test_integration_long_review_fits_wire_and_preserves_tasks(personal, store):
    bridge, _ = personal
    for n in range(1, 8):
        response(bridge, message(n, 'Задача: '+str(n)+'я'*480))
    for n in range(1, 5):
        response(bridge, message(10+n, f'Готово №{n}'))
    shown = response(bridge, message(20, 'Итоги недели'))
    assert len(canonical({'chat_id': OWNER, 'text': shown}).encode()) <= 8192
    assert '…' in shown
    with store.transaction() as tx:
        assert len(records(bridge, tx)) == 7 and all(len(r['title']) == 481 for r in records(bridge, tx).values())
