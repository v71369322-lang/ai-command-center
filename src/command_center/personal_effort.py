"""Owner estimates and explicit daily budget; never inferred calendar availability."""
import re
from zoneinfo import ZoneInfo

from sqlalchemy import select

from .models import Audit, TelegramInbox
from .store import Denied, digest

EVENT = 'personal_task_effort_changed'


def parse(value):
    value = ' '.join(value.casefold().split()).rstrip('.!?')
    m = re.fullmatch(r'нагрузка на сегодня(?:: ([0-9]{1,5}) (?:минут|минута|минуты|мин))?', value)
    if m:
        budget = int(m[1]) if m[1] else None
        return ({'action': 'effort_view', 'budget': budget} if budget is None or 1 <= budget <= 1440
                else {'action': 'invalid_effort_view'})
    if value.startswith('нагрузка на сегодня'):
        return {'action': 'invalid_effort_view'}
    m = re.fullmatch(r'убери длительность(?: задачи)? №?([0-9]{1,16})', value)
    if m:
        return {'action': 'effort_change', 'number': m[1], 'minutes': None}
    m = re.fullmatch(r'длительность(?: задачи)? №?([0-9]{1,16}): ([0-9]{1,5}) (?:минут|минута|минуты|мин)', value)
    if m and 1 <= int(m[2]) <= 1440:
        return {'action': 'effort_change', 'number': m[1], 'minutes': int(m[2])}
    if re.match(r'^(?:длительность|убери длительность)(?: задачи)? №?[0-9]+', value):
        return {'action': 'invalid_effort'}
    return None


def estimates(bridge, session, items):
    events = list(session.scalars(select(Audit).where(
        Audit.event['kind'].as_string() == EVENT,
        Audit.event['profile'].as_string() == bridge.profile).order_by(Audit.sequence).limit(5001)))
    if len(events) > 5000:
        raise Denied('personal_effort_history_limit')
    if any(not isinstance(x.event.get('request_id'), str) for x in events):
        raise Denied('personal_effort_history_invalid')
    sources = {x.id: x for x in session.scalars(select(TelegramInbox).where(
        TelegramInbox.id.in_([x.event.get('request_id') for x in events])))}
    latest = {}
    for event in events:
        e = event.event
        rid, doc = e.get('request_id'), e.get('document')
        source = sources.get(rid) if isinstance(rid, str) else None
        valid_value = isinstance(doc, dict) and (doc.get('minutes') is None
                      or type(doc.get('minutes')) is int and 1 <= doc['minutes'] <= 1440)
        if (not source or source.profile != bridge.profile or source.task_id is not None
                or e.get('actor') != 'owner' or source.fingerprint != e.get('request_fingerprint')
                or not isinstance(doc, dict) or set(doc) != {'minutes', 'title_hash'} or not valid_value
                or not isinstance(doc['title_hash'], str) or not re.fullmatch('[a-f0-9]{64}', doc['title_hash'])
                or e.get('document_hash') != digest(doc) or type(e.get('version')) is not int
                or e['version'] != latest.get(rid, {}).get('version', 0) + 1):
            raise Denied('personal_effort_history_invalid')
        latest[rid] = {'version': e['version'], **doc}
    return {rid: {**row, 'minutes': row['minutes'] if rid in items and items[rid]['category'] == 'task'
                  and digest(items[rid]['title']) == row['title_hash'] else None}
            for rid, row in latest.items()}



def change(bridge, session, iid, intent):
    from .personal_inbox import records
    if intent['action'] == 'invalid_effort':
        bridge.finish(session, iid, 'Длительность не изменена. Например: «Длительность задачи №123: 30 минут». '
                      'От 1 до 1440 целых минут. Убрать: «Убери длительность №123».')
        return True
    items = records(bridge, session)
    rid = bridge.profile + ':' + intent['number']
    item = items.get(rid)
    if not item or item['category'] != 'task' or item['status'] == 'done':
        bridge.finish(session, iid, 'Нужна открытая личная задача. Другие записи не изменены.')
        return True
    previous = estimates(bridge, session, items).get(rid, {'version': 0, 'minutes': None})
    value = intent['minutes']
    if previous['minutes'] == value:
        bridge.finish(session, iid, 'Длительность уже такая. Ничего не изменено.')
        return True
    doc = {'minutes': value, 'title_hash': digest(item['title'])}
    source = session.get(TelegramInbox, rid)
    bridge.store.audit(session, EVENT, 'owner', profile=bridge.profile, request_id=rid,
        request_fingerprint=source.fingerprint, version=previous['version'] + 1,
        document=doc, document_hash=digest(doc), source_iid=iid)
    text = f"Длительность задачи №{intent['number']}: {value} минут." if value else f"Длительность задачи №{intent['number']} убрана."
    bridge.finish(session, iid, text + ' Это ваша оценка, не фактическое время работы. '
                  'Срок, состояние, напоминания и Google не изменены.')
    return True


def overview(items, dates, efforts, today, timezone, budget):
    from .personal_deadlines import select_tasks
    rows = select_tasks(items, dates, today, 'today')
    active = [x for x in rows if x['status'] == 'active']
    known = [efforts.get(x['id'], {}).get('minutes') for x in active]
    total = sum(x for x in known if x is not None)
    missing = sum(x is None for x in known)
    text = (f'Нагрузка на сегодня · {today.isoformat()} · {timezone}\n'
            f'Активных задач со сроком сегодня: {len(active)}. '
            f'По заданным оценкам: {total} минут; без оценки: {missing}.\n'
            f'Других открытых состояний со сроком сегодня: {len(rows) - len(active)} '
            '(отложено, делегировано, ожидание, блокировано); их время не суммировалось.\n')
    if budget is None:
        text += 'Бюджет времени не задан. Сравнить: «Нагрузка на сегодня: 120 минут».\n'
    else:
        reserve = (budget + 4) // 5
        usable = budget - reserve
        text += (f'Указанный вами бюджет: {budget} минут; резерв 20% с округлением вверх: '
                 f'{reserve}; для задач: {usable}. Бюджет действует только для этого запроса.\n')
        if total > usable:
            text += f'Известные оценки превышают бюджет с резервом на {total - usable} минут. Можно сократить объём или перенести часть дел.\n'
        elif missing:
            text += 'Полнота нагрузки неизвестна: сначала уточните длительность остальных задач.\n'
        else:
            text += f'По заданным оценкам остаётся {usable - total} минут из бюджета для задач. Это не гарантия свободного времени.\n'
    if not active:
        text += 'Активных задач со сроком сегодня нет; это не означает отсутствия других обязательств.\n'
    text += ('Оценки не вычислялись из названий. Задать: «Длительность задачи №123: 30 минут». '
             'Просроченные и задачи без срока не включены: «Просроченные задачи», «Задачи без срока». '
             'Встречи, дорога и прочие обязательства не учтены; бюджет укажите с их учётом. '
             'Google не запрашивался. Задачи, календарь и уведомления не изменены.')
    return text


def render(bridge, session, intent):
    from .attention_schedule import current
    from .personal_deadlines import deadlines
    from .personal_inbox import records
    if intent['action'] == 'invalid_effort_view':
        return 'Укажите целый бюджет от 1 до 1440 минут: «Нагрузка на сегодня: 120 минут».'
    schedule = current(session)
    if not schedule.get('configured'):
        return 'Для оценки дня сначала настройте часовой пояс владельца.'
    items = records(bridge, session)
    today = bridge.store.now(session).astimezone(ZoneInfo(schedule['timezone'])).date()
    return overview(items, deadlines(bridge, session, items), estimates(bridge, session, items),
                    today, schedule['timezone'], intent['budget'])
