from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import pytest

from command_center.personal_day_plan import free_windows, parse, propose

ZONE = ZoneInfo('Europe/Moscow')
START = datetime(2026, 12, 4, tzinfo=ZONE)
END = START + timedelta(days=1)


def calendar(events=None, **extra):
    return {'events': events or [], 'start': START.isoformat(), 'end': END.isoformat(),
            'timezone': str(ZONE), 'truncated': False, **extra}


def event(first='09:30', last='10:30'):
    return {'start': {'dateTime': f'2026-12-04T{first}:00+03:00'},
            'end': {'dateTime': f'2026-12-04T{last}:00+03:00'}}


@pytest.mark.parametrize('period,label', [('today', 'сегодня'), ('tomorrow', 'завтра'), ('week', 'неделю')])
def test_explicit_window(period, label):
    assert parse(f'План на {label} с 09:00 до 18:00!') == {
        'kind': 'calendar_agenda', 'period': period, 'planning': True, 'window': ['09:00', '18:00']}


@pytest.mark.parametrize('tail', ['', ' с 25:00 до 26:00', ' с 18:00 до 09:00', ' с 09:00 до 09:00'])
def test_window_not_guessed(tail):
    assert parse('план на завтра' + tail)['window'] is None


@pytest.mark.parametrize('value', ['создай план на завтра', 'план на завтра и запиши встречу',
                                 'идея: план на завтра', 'план на завтра с 9 до 18'])
def test_unrelated_or_mixed_not_read(value):
    assert parse(value) is None


def test_overlaps_clipping_and_past_excluded():
    data = calendar([event(), event('10:00', '11:00'), event('08:00', '09:15')])
    rows = free_windows(data, START, END, ['09:00', '12:00'], START.replace(hour=9, minute=20, second=1))
    assert [(a.strftime('%H:%M'), b.strftime('%H:%M')) for a, b in rows[0][1]] == [
        ('09:21', '09:30'), ('11:00', '12:00')]


def test_all_day_exclusive_end_and_cancelled():
    data = calendar([{'start': {'date': '2026-12-03'}, 'end': {'date': '2026-12-05'}},
                     {'status': 'cancelled'}])
    assert free_windows(data, START, END, ['09:00', '18:00'], START)[0][1] == []


@pytest.mark.parametrize('extra', [{'truncated': True}, {'truncated': None}, {'events': [event('11:00', '10:00')]},
    {'events': [{'start': {'dateTime': '2026-12-04T09:00:00'}, 'end': {'date': '2026-12-05'}}]},
    {'events': [None]}, {'events': [dict(start={'date': '2026-12-04'})]},
    {'timezone': 'UTC'}, {'start': 'wrong'}, {'end': 'wrong'}, {'events': 'invalid'}])
def test_incomplete_or_invalid_never_becomes_free(extra):
    with pytest.raises((ValueError, KeyError, TypeError)):
        free_windows(calendar(**extra), START, END, ['09:00', '18:00'], START)


def test_offsets_convert_and_back_to_back_merge():
    data = calendar([{'start': {'dateTime': '2026-12-04T06:00:00Z'},
                      'end': {'dateTime': '2026-12-04T07:00:00Z'}}, event('10:00', '11:00')])
    rows = free_windows(data, START, END, ['09:00', '12:00'], START)
    assert rows[0][1] == [(START.replace(hour=11), START.replace(hour=12))]


def test_proposals_priority_reserve_missing_and_no_mutation():
    items = {str(i): {'id': str(i), 'title': 'Task', 'category': 'task', 'status': 'active'} for i in range(6)}
    items['4']['status'] = 'deferred'
    items['5']['category'] = 'idea'
    dates = {key: {'date': '2026-12-04'} for key in items}
    dates['3']['date'] = None
    efforts = {'0': {'minutes': 50}, '1': {'minutes': 31}, '3': {'minutes': 1}, '4': {'minutes': 1}}
    rows = [(START.date(), [(START.replace(hour=9), START.replace(hour=10, minute=40))])]
    result = propose(rows, items, dates, efforts, {'1': {'priority': 'high'}})[0]
    assert result[1:3] == (100, 20)
    assert [x[0]['id'] for x in result[3]] == ['1']
    assert result[4:] == (3, 1)
    assert items['0']['status'] == 'active' and dates['3']['date'] is None


def test_fragmented_time_does_not_split_tasks():
    rows = [(START.date(), [(START, START + timedelta(minutes=20)),
                           (START + timedelta(hours=1), START + timedelta(hours=1, minutes=20))])]
    task = {'id': '1', 'category': 'task', 'status': 'active'}
    assert propose(rows, {'1': task}, {'1': {'date': '2026-12-04'}}, {'1': {'minutes': 30}}, {})[0][3] == []


def test_week_is_seven_days_and_all_day_end_exclusive():
    end = START + timedelta(days=7)
    data = calendar([{'start': {'date': '2026-12-04'}, 'end': {'date': '2026-12-05'}}], end=end.isoformat())
    rows = free_windows(data, START, end, ['09:00', '10:00'], START)
    assert len(rows) == 7 and rows[0][1] == [] and len(rows[1][1]) == 1


def test_assistant_only_parser_route(monkeypatch):
    from command_center.telegram_agenda import parse as agenda_parse
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '1')
    assert agenda_parse('План на завтра')['planning'] is True
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '0')
    assert agenda_parse('План на завтра') is None


def test_week_render_fits_telegram_with_long_unicode_titles(monkeypatch):
    from types import SimpleNamespace
    from command_center import personal_deadlines, personal_effort, personal_focus, personal_inbox
    from command_center.personal_day_plan import render
    from command_center.store import canonical
    items, dates, efforts = {}, {}, {}
    for i in range(7):
        rid = 'test:' + '9' * 15 + str(i)
        items[rid] = {'id': rid, 'title': '🗓' * 1000, 'category': 'task', 'status': 'active'}
        dates[rid] = {'date': (START + timedelta(days=i)).date().isoformat()}
        efforts[rid] = {'minutes': 30}
    monkeypatch.setattr(personal_inbox, 'records', lambda *args: items)
    monkeypatch.setattr(personal_deadlines, 'deadlines', lambda *args: dates)
    monkeypatch.setattr(personal_effort, 'estimates', lambda *args: efforts)
    monkeypatch.setattr(personal_focus, 'priorities', lambda *args: {})
    bridge = SimpleNamespace(owner=2**51, store=SimpleNamespace(now=lambda session: START))
    end = START + timedelta(days=7)
    result = render(bridge, None, calendar(end=end.isoformat()), START, end, ['09:00', '18:00'])
    assert len(result) < 4096
    assert len(canonical({'chat_id': bridge.owner, 'text': result}).encode()) <= 7900
    assert result.count('09:00–09:30') == 7
