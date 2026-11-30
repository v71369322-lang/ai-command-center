"""Explicit owner estimates, conservative budget and existing intake interlocks."""
from copy import deepcopy
from datetime import date

import pytest
from sqlalchemy import select

from command_center.models import Audit, Control
from command_center.personal_effort import EVENT, estimates, overview, parse, render
from command_center.personal_inbox import parse as inbox_parse, records
from command_center.store import Denied, canonical
from command_center.telegram_bridge import TelegramBridge
from test_personal_inbox import personal as personal, schedule
from test_personal_workload import item
from test_telegram_bridge import OWNER, message
from test_telegram_task_status import authority, response


@pytest.mark.parametrize('text,value', [
    ('Длительность задачи №123: 30 минут', 30),
    ('Длительность 123: 1 минут', 1),
    ('Длительность №123: 1440 минут', 1440),
    ('Убери длительность задачи №123', None),
])
def test_explicit_estimates(text, value):
    assert inbox_parse(text) == {'action': 'effort_change', 'number': '123', 'minutes': value}


@pytest.mark.parametrize('value', ['0 минут', '1441 минут', '-1 минут', '1.5 минут',
                                  'полчаса', '30 минут и завтра', '30 минут или 60 минут'])
def test_ambiguous_estimate_refused(value):
    assert inbox_parse('Длительность №123: ' + value) == {'action': 'invalid_effort'}


@pytest.mark.parametrize('text', ['Не меняй длительность №123: 30 минут',
                                  'Что значит длительность №123: 30 минут'])
def test_mentions_not_mutations(text):
    assert parse(text) is None


@pytest.mark.parametrize('value', ['0', '1441', '-1', '1.5', 'побольше'])
def test_invalid_budget(value):
    assert inbox_parse('Нагрузка на сегодня: ' + value + ' минут') == {'action': 'invalid_effort_view'}


def test_only_today_active_estimates_and_missing_not_zero():
    rows = [item(1), item(2), item(3, 'delegated'), item(4, 'waiting'), item(5, 'blocked'),
            item(6, 'deferred'), item(7, 'done'), item(8, category='reminder'),
            item(9, category='idea'), item(10), item(11)]
    items = {x['id']: x for x in rows}
    dates = {x['id']: {'date': '2026-11-30'} for x in rows[:9]}
    dates['test:10'] = {'date': '2026-11-29'}
    efforts = {x['id']: {'minutes': 30} for x in rows if x['id'] != 'test:2'}
    before = deepcopy((items, dates, efforts))
    text = overview(items, dates, efforts, date(2026, 11, 30), 'UTC', 120)
    assert 'Активных задач со сроком сегодня: 2' in text
    assert 'оценкам: 30 минут; без оценки: 1' in text
    assert 'сроком сегодня: 4' in text and 'Полнота нагрузки неизвестна' in text
    assert (items, dates, efforts) == before


@pytest.mark.parametrize('budget,reserve,remaining', [(120, 24, 66), (1, 1, -30), (101, 21, 50)])
def test_reserve_rounding_and_over_budget(budget, reserve, remaining):
    row = item(1)
    text = overview({row['id']: row}, {row['id']: {'date': '2026-11-30'}},
                    {row['id']: {'minutes': 30}}, date(2026, 11, 30), 'UTC', budget)
    assert f'вверх: {reserve}' in text
    assert (f'на {-remaining} минут' if remaining < 0 else f'остаётся {remaining} минут') in text
    assert 'не гарантия' in text or 'Можно сократить' in text


def test_missing_budget_empty_inventory_and_wire_bound():
    text = overview({}, {}, {}, date(2026, 11, 30), 'Europe/Moscow', None)
    assert 'Бюджет времени не задан' in text and 'не означает отсутствия' in text
    assert len(canonical({'chat_id': 9223372036854775807, 'text': text}).encode()) < 7900
    assert len(text) < 4096
    assert inbox_parse('Нагрузка на сегодня') == {'action': 'effort_view', 'budget': None}


def test_integration_set_clear_replay_restart_original_preserved(personal, store):
    bridge, _ = personal
    schedule(store)
    response(bridge, message(1, 'Задача: Синтетическая оценка'))
    response(bridge, message(2, 'Срок №1: сегодня'))
    before = authority(store)
    with store.transaction() as tx:
        original = records(bridge, tx)
    update = message(3, 'Длительность №1: 30 минут')
    assert '30 минут' in response(bridge, update)
    assert '30 минут' in response(TelegramBridge(store, bridge.client, OWNER), update)
    assert 'уже такая' in response(bridge, message(4, 'Длительность №1: 30 минут'))
    assert 'остаётся 66 минут' in response(bridge, message(5, 'Нагрузка на сегодня: 120 минут'))
    assert 'убрана' in response(bridge, message(6, 'Убери длительность №1'))
    assert 'без оценки: 1' in response(bridge, message(7, 'Нагрузка на сегодня'))
    with store.transaction() as tx:
        assert records(bridge, tx) == original
        events = list(tx.scalars(select(Audit).where(Audit.event['kind'].as_string() == EVENT)))
        assert len(events) == 2 and estimates(bridge, tx, original)[bridge.profile + ':1']['minutes'] is None
        kinds = list(tx.scalars(select(Audit.event['kind'].as_string())))
        assert 'telegram_google_agenda_read' not in kinds and 'personal_inbox_reminder_queued' not in kinds
    assert authority(store) == before


@pytest.mark.parametrize('state', ['halted', 'recovery'])
def test_integration_stop_keeps_reads_blocks_estimate(personal, store, state):
    bridge, _ = personal
    schedule(store)
    response(bridge, message(1, 'Задача: Пауза'))
    with store.transaction() as tx:
        setattr(tx.get(Control, 1), state, True)
    before = authority(store)
    assert 'на паузе' in response(bridge, message(2, 'Длительность №1: 30 минут'))
    assert 'Нагрузка на сегодня' in response(bridge, message(3, 'Нагрузка на сегодня'))
    assert authority(store) == before


def test_integration_isolation_and_no_guess_after_rename(personal, store):
    bridge, _ = personal
    schedule(store)
    response(bridge, message(1, 'Задача: Первая'))
    response(bridge, message(2, 'Длительность №1: 30 минут'))
    with store.transaction() as tx:
        assert 'оценкам: 0 минут' in render(TelegramBridge(store, bridge.client, OWNER + 1), tx,
                                          parse('Нагрузка на сегодня'))
        changed = records(bridge, tx)
        changed[bridge.profile + ':1']['title'] = 'Другая задача'
        assert estimates(bridge, tx, changed)[bridge.profile + ':1']['minutes'] is None
    with pytest.raises(Denied):
        bridge.receive(message(3, 'Длительность №1: 30 минут', owner=OWNER + 1, chat=OWNER + 1))


def test_integration_unknown_reminder_done_archive_missing_timezone(personal, store):
    bridge, _ = personal
    response(bridge, message(1, 'Задача: Пункт'))
    assert 'часовой пояс' in response(bridge, message(2, 'Нагрузка на сегодня'))
    schedule(store)
    response(bridge, message(3, 'Напомни завтра в 19:00 Уведомление'))
    for n, text in enumerate(['Длительность №999: 30 минут', 'Длительность №3: 30 минут'], 4):
        assert 'открытая личная задача' in response(bridge, message(n, text))
    response(bridge, message(6, 'Готово №1'))
    assert 'открытая личная задача' in response(bridge, message(7, 'Длительность №1: 30 минут'))
    response(bridge, message(8, '/archive_request 1'))
    assert 'открытая личная задача' in response(bridge, message(9, 'Длительность №1: 30 минут'))


@pytest.mark.parametrize('field,value', [('minutes', True), ('minutes', -1), ('minutes', 1441),
                                        ('version', 4), ('actor', 'worker'), ('document_hash', 'a' * 64),
                                        ('request_fingerprint', 'a' * 64)])
def test_integration_corrupt_history_fails_closed(personal, store, field, value):
    bridge, _ = personal
    response(bridge, message(1, 'Задача: Пункт'))
    response(bridge, message(2, 'Длительность №1: 30 минут'))
    with store.transaction() as tx:
        event = tx.scalar(select(Audit).where(Audit.event['kind'].as_string() == EVENT))
        bad = deepcopy(event.event)
        bad['version'] = 2
        if field == 'minutes':
            bad['document']['minutes'] = value
            from command_center.store import digest
            bad['document_hash'] = digest(bad['document'])
        else:
            bad[field] = value
        bad.pop('kind')
        bad.pop('time', None)
        actor = bad.pop('actor')
        store.audit(tx, EVENT, actor, **bad)
    with store.transaction() as tx:
        with pytest.raises(Denied, match='personal_effort_history_invalid'):
            estimates(bridge, tx, records(bridge, tx))
