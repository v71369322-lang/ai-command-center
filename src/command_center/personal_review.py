"""Read-only reviews of recorded personal task changes, not inferred productivity."""
from collections import Counter
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from sqlalchemy import select

from .models import Audit
from .personal_focus import fits, priorities, ranked
from .store import Denied


def parse(value):
    aliases = {'вечерняя сверка': 'day', 'итоги дня': 'day', 'что сделано сегодня': 'day',
               'недельный обзор': 'week', 'итоги недели': 'week'}
    period = aliases.get(value.lower())
    return {'action': 'personal_review', 'period': period} if period else None


def summarize(items, events, start, end):
    """History is already checked by personal_inbox.records in the same transaction."""
    tasks = {rid: r for rid, r in items.items() if r['category'] == 'task'}
    added, completed, resumed, previous = set(), set(), set(), {}
    for event in events:
        rid, doc = event['request_id'], event['document']
        old = previous.get(rid)
        previous[rid] = doc
        try:
            when = datetime.fromisoformat(event['time'])
            if when.tzinfo is None:
                raise ValueError()
        except (ValueError, TypeError):
            raise Denied('personal_review_time_invalid') from None
        if rid not in tasks or doc['category'] != 'task' or not start <= when <= end:
            continue
        if old is None or old['category'] != 'task':
            added.add(rid)
        if doc['status'] == 'done' and (old is None or old['category'] != 'task' or old['status'] != 'done'):
            completed.add(rid)
        if (old and old['category'] == 'task' and old['status'] != 'active'
                and doc['status'] == 'active'):
            resumed.add(rid)
    # A completion later reversed is not presented as a currently completed task.
    return {'added': added, 'completed': {rid for rid in completed if tasks[rid]['status'] == 'done'},
            'resumed': {rid for rid in resumed if tasks[rid]['status'] == 'active'},
            'counts': Counter(r['status'] for r in tasks.values())}


def render(bridge, session, period):
    from .attention_schedule import current
    from .personal_inbox import CREATED, CHANGED, records
    from .project_inbox import history, PROJECTS
    zone_name = current(session).get('timezone', 'Europe/Moscow')
    zone = ZoneInfo(zone_name)
    now = bridge.store.now(session).astimezone(zone)
    start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    if period == 'week':
        start -= timedelta(days=6)
    elif period != 'day':
        raise Denied('personal_review_period_invalid')
    items = records(bridge, session)
    # Use the same bounded, checked stream; no timestamp filter before validation.
    rows = list(session.scalars(select(Audit).where(
        Audit.event['kind'].as_string().in_([CREATED, CHANGED]),
        Audit.event['profile'].as_string() == bridge.profile).order_by(Audit.sequence).limit(5001)))
    if len(rows) > 5000:
        raise Denied('personal_inbox_history_limit')
    summary = summarize(items, [r.event for r in rows], start, now)
    counts = summary['counts']
    heading = 'Вечерняя сверка' if period == 'day' else 'Недельный обзор · последние 7 дней'
    text = (f'{heading}\n{start:%d.%m.%Y %H:%M} — {now:%d.%m.%Y %H:%M} · {zone_name}\n'
        f"Добавлены в задачи за период: {len(summary['added'])}.\n"
        f"Отмечены выполненными за период и сейчас завершены: {len(summary['completed'])}.\n"
        f"Возобновлены за период и сейчас активны: {len(summary['resumed'])}.\n"
        f"Сейчас открыто: {sum(n for state, n in counts.items() if state != 'done')}; "
        f"активно: {counts['active']}; отложено: {counts['deferred']}; "
        f"делегировано: {counts['delegated']}; ожидание: {counts['waiting']}; блокировано: {counts['blocked']}.\n")
    assigned, _ = history(session)
    labels = dict(PROJECTS)
    completed = [items[rid] for rid in items if rid in summary['completed']]
    active = ranked(items, priorities(bridge, session, items))
    for heading, group in [('Завершённые за период', completed), ('Активные дела для выбора следующего шага', active)]:
        text += '\n' + heading + ':\n'
        shown = 0
        for item in group[:3]:
            label = labels.get(assigned.get(item['id'], {}).get('project_id'), 'Не распределён')
            title = item['title'][:100] + ('…' if len(item['title']) > 100 else '')
            entry = f"• №{item['id'].rsplit(':', 1)[1]} · {label}: {title}\n"
            if not fits(bridge, text + entry, 6000):
                break
            text += entry
            shown += 1
        if not group:
            text += 'Нет записей.\n'
        elif len(group) > shown:
            text += f'Показано {shown} из {len(group)}; остальные: «Мои задачи».\n'
    text += ('\nПо сохранённым личным задачам; архив и другие системы не учитываются. '
        'Выполнение — ваша отметка; отсутствие записи не означает отсутствия работы. '
        'Сроки и занятость не оценивались. Автоматического переноса нет.\n'
        'Обновить запись: «Готово №123», «Отложи №123» или «Возобнови №123».')
    return text
