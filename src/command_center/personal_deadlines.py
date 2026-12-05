"""Explicit date-only task deadlines over the existing owner audit, not notifications."""
import re
from datetime import date, timedelta
from zoneinfo import ZoneInfo

from sqlalchemy import select

from .models import Audit, TelegramInbox
from .store import Denied, digest

EVENT = 'personal_task_deadline_changed'
VIEWS = {'задачи на сегодня': 'today', 'задачи на завтра': 'tomorrow',
         'просроченные задачи': 'overdue', 'задачи без срока': 'undated'}


def parse(value):
    value = ' '.join(value.casefold().split()).rstrip('.!?')
    for label, period in (('сегодня', 'today'), ('завтра', 'tomorrow')):
        forms = [label, 'сегодняшний день' if period == 'today' else 'завтрашний день']
        for day in forms:
            if value in {f'какие задачи на {day}', f'какие у меня задачи на {day}',
                         f'какие у меня дела на {day}', f'покажи задачи на {day}',
                         f'какие дела на {day}'}:
                return {'action': 'deadline_view', 'period': period, 'page': 1}
        if value in {f'какие у меня {label} задачи', f'какие у меня {label} дела',
                     f'какие задачи у меня {label}'}:
            return {'action': 'deadline_view', 'period': period, 'page': 1}
    view = re.fullmatch(r'(.+?)(?: страница ([0-9]{1,4}))?', value)
    if view and view[1] in VIEWS:
        page = int(view[2] or 1)
        return ({'action': 'deadline_view', 'period': VIEWS[view[1]], 'page': page}
                if 1 <= page <= 200 else {'action': 'invalid_deadline'})
    match = re.fullmatch(r'убери срок(?: задачи)? №?([0-9]{1,16})', value)
    if match:
        return {'action': 'deadline_change', 'number': match[1], 'date': None}
    match = re.fullmatch(r'срок(?: задачи)? №?([0-9]{1,16}):\s*(сегодня|завтра|послезавтра|[0-9]{4}-[0-9]{2}-[0-9]{2})', value)
    if match:
        return {'action': 'deadline_change', 'number': match[1], 'date': match[2]}
    if re.match(r'^(?:срок|убери срок)(?: задачи)? №?[0-9]+', value):
        return {'action': 'invalid_deadline'}
    return None


def canonical_day(value):
    return isinstance(value, str) and bool(re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', value)) and date.fromisoformat(value).isoformat() == value


def deadlines(bridge, session, items):
    events = list(session.scalars(select(Audit).where(
        Audit.event['kind'].as_string() == EVENT,
        Audit.event['profile'].as_string() == bridge.profile).order_by(Audit.sequence).limit(5001)))
    if len(events) > 5000:
        raise Denied('personal_deadline_history_limit')
    if any(not isinstance(x.event.get('request_id'), str) for x in events):
        raise Denied('personal_deadline_history_invalid')
    sources = {x.id: x for x in session.scalars(select(TelegramInbox).where(
        TelegramInbox.id.in_([x.event.get('request_id') for x in events])))}
    latest = {}
    for event in events:
        e = event.event
        rid, doc = e.get('request_id'), e.get('document')
        source = sources.get(rid) if isinstance(rid, str) else None
        try:
            valid_date = isinstance(doc, dict) and (doc.get('date') is None or canonical_day(doc['date']))
        except (ValueError, TypeError):
            valid_date = False
        if (not source or source.profile != bridge.profile or source.task_id is not None
                or e.get('actor') != 'owner' or source.fingerprint != e.get('request_fingerprint')
                or not isinstance(doc, dict) or set(doc) != {'date', 'title_hash'} or not valid_date
                or not isinstance(doc['title_hash'], str) or not re.fullmatch('[a-f0-9]{64}', doc['title_hash'])
                or e.get('document_hash') != digest(doc) or type(e.get('version')) is not int
                or e['version'] != latest.get(rid, {}).get('version', 0) + 1):
            raise Denied('personal_deadline_history_invalid')
        latest[rid] = {'version': e['version'], **doc}
    return {rid: {**row, 'date': row['date'] if rid in items and items[rid]['category'] == 'task'
                  and digest(items[rid]['title']) == row['title_hash'] else None}
            for rid, row in latest.items()}


def resolve(value, received, timezone):
    today = received.astimezone(ZoneInfo(timezone)).date()
    if value in ('сегодня', 'завтра', 'послезавтра'):
        return (today + timedelta(days=('сегодня', 'завтра', 'послезавтра').index(value))).isoformat()
    if not canonical_day(value) or abs((date.fromisoformat(value) - today).days) > 366:
        raise ValueError('deadline_date_out_of_range')
    return value


def change(bridge, session, iid, intent, *, received_at=None):
    from .attention_schedule import current
    from .personal_inbox import records
    if intent['action'] == 'invalid_deadline':
        bridge.finish(session, iid, 'Срок не изменён. Например: «Срок задачи №123: завтра» '
                      'или «Срок №123: 2026-12-01». Убрать: «Убери срок №123». '
                      'Только дата, без времени; напоминание и Google не создаются.')
        return True
    items = records(bridge, session)
    rid = bridge.profile + ':' + intent['number']
    item = items.get(rid)
    if not item or item['category'] != 'task' or item['status'] == 'done':
        bridge.finish(session, iid, 'Нужна открытая личная задача. Напоминания, идеи, '
                      'завершённые и архивные записи не изменены.')
        return True
    previous = deadlines(bridge, session, items).get(rid, {'version': 0, 'date': None})
    value = None
    if intent['date'] is not None:
        schedule = current(session)
        if not schedule.get('configured'):
            bridge.finish(session, iid, 'Срок не сохранён: сначала настройте часовой пояс владельца.')
            return True
        row = session.get(TelegramInbox, iid)
        try:
            value = resolve(intent['date'], received_at or row.created_at, schedule['timezone'])
        except (ValueError, OverflowError):
            bridge.finish(session, iid, 'Срок не сохранён: нужна действительная дата в пределах '
                          '366 дней от даты сообщения. Время не угадывается.')
            return True
    if previous['date'] == value:
        bridge.finish(session, iid, 'Срок уже такой. Ничего не изменено.')
        return True
    doc = {'date': value, 'title_hash': digest(item['title'])}
    source = session.get(TelegramInbox, rid)
    bridge.store.audit(session, EVENT, 'owner', profile=bridge.profile, request_id=rid,
        request_fingerprint=source.fingerprint, version=previous['version'] + 1,
        document=doc, document_hash=digest(doc), source_iid=iid)
    text = f"Срок задачи №{intent['number']}: {value}." if value else f"Срок задачи №{intent['number']} убран."
    bridge.finish(session, iid, text + ' Это дата выполнения без времени, не встреча. '
                  'Уведомление не назначено; Google Calendar и состояние задачи не изменены.')
    return True


def select_tasks(items, dates, today, period):
    from .personal_workload import STATES
    result = []
    for item in items.values():
        if item['category'] != 'task' or item['status'] not in STATES:
            continue
        day = dates.get(item['id'], {}).get('date')
        if ((period == 'undated' and day is None)
                or period == 'overdue' and day is not None and day < today.isoformat()
                or period in ('today', 'tomorrow') and day == (today + timedelta(days=period == 'tomorrow')).isoformat()):
            result.append(item)
    return sorted(result, key=lambda x: dates.get(x['id'], {}).get('date') or '9999-12-31')


def overview(bridge, items, dates, assignments, today, timezone, intent):
    from .personal_focus import fits
    from .personal_inbox import STATES
    from .project_inbox import PROJECTS
    selected = select_tasks(items, dates, today, intent['period'])
    label = next(k for k, v in VIEWS.items() if v == intent['period'])
    page, pages = intent['page'], max(1, (len(selected) + 4) // 5)
    display_day = today + timedelta(days=1) if intent['period'] == 'tomorrow' else today
    text = f'{label.capitalize()} · {display_day.isoformat()} · {timezone}\nВсего: {len(selected)}. Страница {page} из {pages}.\n'
    if page > pages:
        text += 'Такой страницы нет; начните со страницы 1.\n'
    for item in selected[(page - 1) * 5:page * 5]:
        number = item['id'].rsplit(':', 1)[-1]
        project = dict(PROJECTS).get(assignments.get(item['id'], {}).get('project_id'), 'Не распределён')
        day = dates.get(item['id'], {}).get('date') or 'без срока'
        title = item['title'][:50] + ('…' if len(item['title']) > 50 else '')
        text += f"\n№{number} · {project} · {STATES[item['status']]} · {day}\n{title}\nПолностью: /request {number}\n"
    if not selected:
        text += 'Подходящих задач нет.\n'
    if page < pages:
        text += f'\nДальше: «{label} страница {page + 1}».\n'
    text += ('\nСрок — дата выполнения без времени в часовом поясе владельца. '
             'Просрочено означает дату раньше сегодняшней. Дата из текста не угадывается. '
             'Только открытые задачи; напоминания и завершённые исключены. '
             'Записи, уведомления и Google не изменены.')
    if not fits(bridge, text):
        raise Denied('personal_deadline_wire_budget')
    return text


def render(bridge, session, intent):
    from .attention_schedule import current
    from .personal_inbox import records
    from .project_inbox import history
    schedule = current(session)
    if not schedule.get('configured'):
        return 'Для просмотра сроков сначала настройте часовой пояс владельца. Даты не угадываются.'
    items = records(bridge, session)
    assigned, _ = history(session)
    today = bridge.store.now(session).astimezone(ZoneInfo(schedule['timezone'])).date()
    return overview(bridge, items, deadlines(bridge, session, items), assigned, today, schedule['timezone'], intent)
