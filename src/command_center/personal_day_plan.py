"""On-demand proposals in explicit owner windows; no calendar or task writes."""
import re
from datetime import datetime, time, timedelta

from .store import Denied


def parse(value):
    words = ' '.join(value.casefold().split()).rstrip('.!?')
    match = re.fullmatch(r'план на (сегодня|завтра|неделю)(?: с ([0-9]{2}:[0-9]{2}) до ([0-9]{2}:[0-9]{2}))?', words)
    if not match:
        return None
    intent = {'kind': 'calendar_agenda', 'period': {'сегодня': 'today', 'завтра': 'tomorrow',
              'неделю': 'week'}[match[1]], 'planning': True}
    try:
        first, last = (time.fromisoformat(x) for x in (match[2], match[3]))
        if first >= last:
            raise ValueError()
    except (TypeError, ValueError):
        intent['window'] = None
    else:
        intent['window'] = [match[2], match[3]]
    return intent


def point(value, zone):
    if not isinstance(value, dict):
        raise ValueError()
    if 'dateTime' in value and 'date' not in value:
        moment = datetime.fromisoformat(value['dateTime'])
        if moment.utcoffset() is None:
            raise ValueError()
        return moment.astimezone(zone), False
    if 'date' in value and 'dateTime' not in value:
        day = datetime.strptime(value['date'], '%Y-%m-%d').date()
        if day.isoformat() != value['date']:
            raise ValueError()
        return datetime.combine(day, time(), zone), True
    raise ValueError()


def free_windows(result, start, end, window, now):
    """Reject partial/invalid data rather than manufacture available time."""
    if (result.get('truncated') is not False or result.get('timezone') != str(start.tzinfo)
            or result.get('start') != start.isoformat() or result.get('end') != end.isoformat()
            or not isinstance(result.get('events'), list) or len(result['events']) > 50):
        raise ValueError()
    busy = []
    for event in result['events']:
        if not isinstance(event, dict):
            raise ValueError()
        if event.get('status') == 'cancelled':
            continue
        first, all_day = point(event['start'], start.tzinfo)
        last, end_day = point(event['end'], start.tzinfo)
        if all_day != end_day or first >= last:
            raise ValueError()
        busy.append((first, last))
    rows = []
    day = start
    while day < end:
        first = datetime.combine(day.date(), time.fromisoformat(window[0]), start.tzinfo)
        last = datetime.combine(day.date(), time.fromisoformat(window[1]), start.tzinfo)
        cursor = max(first, now.astimezone(start.tzinfo).replace(second=0, microsecond=0)
                     + (timedelta(minutes=1) if now.second or now.microsecond else timedelta()))
        slots = []
        for left, right in sorted(busy):
            if right <= cursor or left >= last:
                continue
            if left > cursor:
                slots.append((cursor, min(left, last)))
            cursor = max(cursor, right)
        if cursor < last:
            slots.append((cursor, last))
        rows.append((day.date(), slots))
        day += timedelta(days=1)
    return rows


def propose(rows, items, dates, efforts, preferences):
    from .personal_focus import ranked
    proposals = []
    for day, slots in rows:
        tasks = [x for x in ranked(items, preferences)
                 if dates.get(x['id'], {}).get('date') == day.isoformat()]
        free = sum(int((b - a).total_seconds() // 60) for a, b in slots)
        reserve = (free + 4) // 5
        budget = free - reserve
        scheduled, missing = [], 0
        remaining = list(slots)
        for task in tasks:
            minutes = efforts.get(task['id'], {}).get('minutes')
            if type(minutes) is not int or not 1 <= minutes <= 1440:
                missing += 1
                continue
            if len(scheduled) >= (1 if len(rows) > 1 else 3) or minutes > budget:
                continue
            for index, (first, last) in enumerate(remaining):
                finish = first + timedelta(minutes=minutes)
                if finish <= last:
                    scheduled.append((task, first, finish))
                    remaining[index] = (finish, last)
                    budget -= minutes
                    break
        proposals.append((day, free, reserve, scheduled, len(tasks), missing))
    return proposals


def render(bridge, session, result, start, end, window):
    from .personal_deadlines import deadlines
    from .personal_effort import estimates
    from .personal_focus import fits, priorities
    from .personal_inbox import records
    now = bridge.store.now(session)
    try:
        rows = free_windows(result, start, end, window, now)
    except (KeyError, TypeError, ValueError, OverflowError):
        return ('План не построен: расписание неполное или содержит некорректные интервалы. '
                'Свободное время неизвестно. Проверьте Google Calendar. Ничего не изменено.')
    items = records(bridge, session)
    plan = propose(rows, items, deadlines(bridge, session, items), estimates(bridge, session, items),
                   priorities(bridge, session, items))
    text = (f'Предложение плана · {start:%d.%m.%Y}–{end - timedelta(days=1):%d.%m.%Y} · {start.tzinfo}\n'
            f'Интервал {window[0]}–{window[1]} ежедневно, включая выходные. '
            'Только основной Google Calendar; дорога и другие обязательства не учтены. '
            'Окна не гарантируют доступность.\n'
            'Активные задачи со сроком в этот день: ваш приоритет, затем порядок сохранения. '
            'До 3 предложений на день, до 1 в день на неделю; задачи не делим. Резерв 20%.\n')
    for day, free, reserve, scheduled, count, missing in plan:
        text += (f'\n{day:%d.%m}: окон на {free} мин; резерв {reserve} мин. '
                 f'Задач: {count}; без оценки: {missing}; предложено: {len(scheduled)}.\n')
        for task, first, last in scheduled:
            number = task['id'].rsplit(':', 1)[-1]
            title = ' '.join(task['title'].split())[:20 if len(rows) > 1 else 60]
            text += f'• {first:%H:%M}–{last:%H:%M} · №{number} · {title}\n'
    text += ('\nНеразмещённым нужна оценка, время или отдельный просмотр дня. '
             'Названия сокращены: /request 123. Без срока и просроченные не размещены. '
             'Оценка: «Длительность №123: 30 минут». '
             'Предложение на момент запроса. Задачи, Google и напоминания не изменены.')
    if not fits(bridge, text):
        raise Denied('personal_day_plan_wire_budget')
    return text
