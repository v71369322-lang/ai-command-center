"""Explicit owner priorities and an on-demand overview, without execution grants."""
import re
from collections import Counter
from datetime import datetime
from zoneinfo import ZoneInfo

from sqlalchemy import select

from .models import Audit, TelegramInbox
from .store import Denied, canonical, digest

CHANGED = 'personal_task_priority_changed'
PRIORITIES = {'high': 'высокий', 'normal': 'обычный', 'low': 'низкий'}


def parse(value):
    match = re.fullmatch(r'приоритет(?: задачи)? №?([0-9]{1,16}):\s*(высокий|обычный|низкий)', value, re.I)
    if match:
        return {'action': 'priority', 'number': match[1],
                'priority': {v: k for k, v in PRIORITIES.items()}[match[2].lower()]}
    if re.match(r'^приоритет(?: задачи)? №?[0-9]+\s*:', value, re.I):
        return {'action': 'invalid_priority'}
    return None


def priorities(bridge, session, items):
    rows = list(session.scalars(select(Audit).where(
        Audit.event['kind'].as_string() == CHANGED,
        Audit.event['profile'].as_string() == bridge.profile).order_by(Audit.sequence).limit(5001)))
    if len(rows) > 5000:
        raise Denied('personal_priority_history_limit')
    sources = {r.id: r for r in session.scalars(select(TelegramInbox).where(
        TelegramInbox.id.in_([r.event.get('request_id') for r in rows])))}
    latest = {}
    for row in rows:
        e = row.event
        rid = e.get('request_id')
        if not isinstance(rid, str):
            raise Denied('personal_priority_history_invalid')
        source, previous = sources.get(rid), latest.get(rid, {})
        doc = e.get('document')
        if (not source or source.profile != bridge.profile or source.task_id is not None
                or source.fingerprint != e.get('request_fingerprint') or e.get('actor') != 'owner'
                or not isinstance(doc, dict) or set(doc) != {'priority', 'title_hash'}
                or not isinstance(doc['priority'], str) or doc['priority'] not in PRIORITIES
                or not isinstance(doc['title_hash'], str) or not re.fullmatch('[0-9a-f]{64}', doc['title_hash'])
                or e.get('document_hash') != digest(doc)
                or type(e.get('version')) is not int
                or e['version'] != previous.get('version', 0) + 1):
            raise Denied('personal_priority_history_invalid')
        latest[rid] = {'version': e['version'], **doc}
    return {rid: {**p, 'priority': p['priority'] if rid in items
        and items[rid]['category'] == 'task' and digest(items[rid]['title']) == p['title_hash'] else 'normal'}
        for rid, p in latest.items()}


def change(bridge, session, iid, intent):
    from .personal_inbox import records
    if intent['action'] == 'invalid_priority':
        bridge.finish(session, iid, 'Приоритет не изменён. Например: «Приоритет №123: высокий». '
                      'Доступны высокий, обычный и низкий.')
        return True
    items = records(bridge, session)
    rid = bridge.profile + ':' + intent['number']
    item = items.get(rid)
    if not item or item['category'] != 'task' or item['status'] == 'done':
        bridge.finish(session, iid, 'Нужна незавершённая личная задача. Посмотреть: «Мои задачи».')
        return True
    previous = priorities(bridge, session, items).get(rid, {'version': 0, 'priority': 'normal'})
    if previous['priority'] == intent['priority']:
        bridge.finish(session, iid, 'Приоритет уже такой. Ничего не изменено.')
        return True
    document = {'priority': intent['priority'], 'title_hash': digest(item['title'])}
    source = session.get(TelegramInbox, rid)
    bridge.store.audit(session, CHANGED, 'owner', profile=bridge.profile, request_id=rid,
        request_fingerprint=source.fingerprint, version=previous['version'] + 1,
        document=document, document_hash=digest(document), source_iid=iid)
    bridge.finish(session, iid, f"Приоритет задачи №{intent['number']}: {PRIORITIES[intent['priority']]}. "
                  'Посмотреть: «Обзор дня». Срок и состояние задачи не изменены.')
    return True


def ranked(items, preferences):
    """Owner priority, then original capture order; never infer business importance."""
    weight = {'high': 0, 'normal': 1, 'low': 2}
    return sorted((r for r in items.values() if r['category'] == 'task' and r['status'] == 'active'),
                  key=lambda r: weight[preferences.get(r['id'], {}).get('priority', 'normal')])


def fits(bridge, value, limit=7900):
    return len(canonical({'chat_id': bridge.owner, 'text': value}).encode()) <= limit


def render(bridge, session, calendar_text, *, heading='Обзор дня'):
    from .attention_schedule import current
    from .personal_inbox import records
    from .project_inbox import history, PROJECTS
    zone_name = current(session).get('timezone', 'Europe/Moscow')
    zone = ZoneInfo(zone_name)
    today = bridge.store.now(session).astimezone(zone).date()
    items = records(bridge, session)
    prefs = priorities(bridge, session, items)
    active = ranked(items, prefs)
    assigned, _ = history(session)
    labels = dict(PROJECTS)
    counts = Counter(r['status'] for r in items.values() if r['category'] == 'task')
    text = (f'{heading} · {today:%d.%m.%Y} · {zone_name}\n'
        f"Активных дел: {counts['active']}; отложено: {counts['deferred']}; "
        f"делегировано: {counts['delegated']}; ожидание: {counts['waiting']}; блокировано: {counts['blocked']}.\n"
        'До трёх активных дел: ваш приоритет, затем порядок сохранения. Это выборка, не обещание выполнить всё сегодня.\n')
    shown = 0
    for item in active[:3]:
        project = labels.get(assigned.get(item['id'], {}).get('project_id'), 'Не распределён')
        priority = PRIORITIES[prefs.get(item['id'], {}).get('priority', 'normal')]
        title = item['title'][:140] + ('…' if len(item['title']) > 140 else '')
        entry = f"\n• №{item['id'].rsplit(':', 1)[1]} · {project} · {priority} · без назначенного срока\n{title}\n"
        # Overview previews leave the original record intact and reserve Calendar space.
        if not fits(bridge, text + entry, 5600):
            break
        text += entry
        shown += 1
    if not active:
        text += '\nАктивных задач нет.\n'
    elif shown < len(active):
        text += f'\nПоказано {shown} из {len(active)} активных дел. Остальные: «Мои задачи».\n'
    reminders = [r for r in items.values() if r['category'] == 'reminder' and r['status'] == 'active'
        and datetime.fromisoformat(r['due_at']).astimezone(zone).date() == today]
    text += f'\nНапоминаний с назначенным временем на сегодня: {len(reminders)}. Подробнее: «Мои напоминания».\n'
    # Keep the Calendar status/header, adding only complete lines within the wire budget.
    lines = calendar_text.splitlines()
    omitted = False
    for line in lines:
        if not fits(bridge, text + '\n' + line, 7400):
            omitted = True
            break
        text += '\n' + line
    if omitted:
        text += '\nЧасть расписания не показана; полный список в Google Calendar.'
    text += '\n\nПриоритет: «Приоритет №123: высокий». Сроки, календарь и уведомления не изменены.'
    return text
