"""Real PostgreSQL protocol checks with mock calendar only, no live calls."""
from datetime import datetime

import pytest
from sqlalchemy import select, text

from command_center.models import Audit
from command_center.personal_inbox import records
from command_center.telegram_bridge import TelegramBridge
from test_personal_inbox import schedule
from test_telegram_agenda import agenda as agenda
from test_telegram_bridge import OWNER, message
from test_telegram_task_status import authority, response


@pytest.fixture
def planning(agenda, store, monkeypatch):
    bridge, _, _ = agenda
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '1')
    schedule(store)
    calls = []

    def read(start, end):
        # No admission lock across calendar I/O.
        with store.engine.begin() as connection:
            connection.execute(text("SET LOCAL lock_timeout = '500ms'"))
            connection.execute(text('SELECT id FROM control WHERE id=1 FOR UPDATE'))
        calls.append((start, end))
        return {'events': [], 'start': start, 'end': end, 'timezone': 'Europe/Moscow', 'truncated': False}

    monkeypatch.setattr(bridge.calendar, 'agenda', read)
    return bridge, calls


def test_plan_real_records_replay_restart_no_side_effects(planning, store):
    bridge, calls = planning
    response(bridge, message(1, 'Задача: Публичная синтетическая задача'))
    response(bridge, message(2, 'Срок №1: завтра'))
    response(bridge, message(3, 'Длительность №1: 30 минут'))
    before = authority(store)
    with store.transaction() as session:
        original = records(bridge, session)
    update = message(4, 'План на завтра с 09:00 до 12:00')
    result = response(bridge, update)
    assert '09:00–09:30 · №1' in result and 'резерв 36 мин' in result
    assert 'Задачи, Google и напоминания не изменены' in result
    restarted = TelegramBridge(store, bridge.client, OWNER, calendar=bridge.calendar)
    assert response(restarted, update) == result and len(calls) == 1
    with store.transaction() as session:
        assert records(bridge, session) == original
        events = list(session.scalars(select(Audit).where(
            Audit.event['kind'].as_string() == 'telegram_google_agenda_read')))
        assert len(events) == 1 and events[0].event['events_changed'] is False
    assert authority(store) == before


def test_no_window_no_calendar_request(planning):
    bridge, calls = planning
    assert 'Укажите интервал' in response(bridge, message(1, 'План на завтра'))
    assert calls == []


def test_week_seven_days(planning):
    bridge, calls = planning
    assert 'Предложение плана' in response(bridge, message(1, 'План на неделю с 09:00 до 18:00'))
    assert (datetime.fromisoformat(calls[0][1]) - datetime.fromisoformat(calls[0][0])).days == 7


@pytest.mark.parametrize('mode', ['halted', 'missing', 'during_read', 'truncated', 'malformed'])
def test_fail_closed_planning(planning, store, monkeypatch, mode):
    bridge, calls = planning
    expected = 'на паузе'
    if mode == 'halted':
        store.halt('owner')
    elif mode == 'missing':
        bridge.calendar = None
        expected = 'ещё не подключён'
    else:
        original = bridge.calendar.agenda

        def read(start, end):
            result = original(start, end)
            if mode == 'during_read':
                store.halt('owner')
            elif mode == 'truncated':
                result['truncated'] = True
            else:
                result['events'] = [{'start': {'date': '2026-12-01'}}]
            return result

        monkeypatch.setattr(bridge.calendar, 'agenda', read)
        expected = 'Режим работы изменился' if mode == 'during_read' else 'План не построен'
    result = response(bridge, message(1, 'План на завтра с 09:00 до 18:00'))
    assert expected in result and 'Предложение плана' not in result
    assert len(calls) == (0 if mode in ('halted', 'missing') else 1)


def test_other_owner_cannot_plan(planning):
    from command_center.store import Denied
    bridge, calls = planning
    with pytest.raises(Denied):
        bridge.receive(message(1, 'План на завтра с 09:00 до 18:00', owner=999))
    assert calls == []
