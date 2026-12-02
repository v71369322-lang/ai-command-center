"""Personal records over checked Telegram intake and the existing audit/outbox."""
from datetime import date, datetime, timedelta
import re
from uuid import NAMESPACE_URL, uuid5
from zoneinfo import ZoneInfo

from sqlalchemy import DateTime, cast, select, func, case

from .models import Audit, Control, TelegramInbox
from .store import Denied, digest

CREATED = 'personal_inbox_record_created'
CHANGED = 'personal_inbox_record_changed'
REMINDER = 'personal_inbox_reminder_queued'
LABELS = {'task': 'Задача', 'idea': 'Идея', 'note': 'Заметка', 'reminder': 'Напоминание'}
STATES = {'active': 'активна', 'deferred': 'отложена', 'delegated': 'делегирована',
          'waiting': 'в ожидании', 'blocked': 'заблокирована', 'done': 'выполнена'}
MAX_RECORDS = 1000
PROJECT_ALIASES = {'кондитерская': 'vanilla-sugar', 'кондитерской': 'vanilla-sugar',
    'ваниль и сахар': 'vanilla-sugar', 'ванили и сахару': 'vanilla-sugar', 'ванилисахару': 'vanilla-sugar',
    'автосервис': 'lnauto', 'автосервису': 'lnauto', 'capital lab': 'capital-lab',
    'jarvis': 'command-center', 'джарвис': 'command-center', 'без проекта': None}


def parse_view(value):
    phrases = {'мои планы': {'undated': True}, 'что я планировал': {'undated': True},
        'что без срока': {'undated': True}, 'дела без срока': {'undated': True},
        'напомни, что я планировал': {'undated': True},
        'напомни что я планировал': {'undated': True},
        'что отложено': {'status': 'deferred'}, 'отложенные дела': {'status': 'deferred'},
        'задачи на потом': {'status': 'deferred'}, 'напомни про отложенные дела': {'status': 'deferred'}}
    if value in phrases:
        return {'action': 'list', 'category': 'task', **phrases[value]}
    match = re.fullmatch(r'(планы|задачи|дела|идеи|заметки|что отложено|отложенные дела|'
                         r'что без срока|дела без срока|что я планировал) по (.+)', value)
    if not match:
        return None
    if match[2] not in PROJECT_ALIASES:
        return {'action': 'unknown_list_project'}
    intent = {'action': 'list', 'category': {'идеи': 'idea', 'заметки': 'note'}.get(match[1], 'task'),
              'project_id': PROJECT_ALIASES[match[2]]}
    if match[1] in {'планы', 'что без срока', 'дела без срока', 'что я планировал'}:
        intent['undated'] = True
    if match[1] in {'что отложено', 'отложенные дела'}:
        intent['status'] = 'deferred'
    return intent


def parse(value):
    """Deliberately bounded phrases; no model calls or guessed dates/categories."""
    text = ' '.join(value.strip().split()).rstrip('.!?')
    low = text.lower()
    from .personal_effort import parse as parse_effort
    effort = parse_effort(text)
    if effort:
        return effort
    from .personal_deadlines import parse as parse_deadlines
    deadline = parse_deadlines(text)
    if deadline:
        return deadline
    from .personal_departments import parse as parse_departments
    departments = parse_departments(text)
    if departments:
        return departments
    from .personal_workload import parse as parse_workload
    workload = parse_workload(text)
    if workload:
        return workload
    from .personal_briefings import parse as parse_briefing
    briefing = parse_briefing(text)
    if briefing:
        return briefing
    from .personal_memory import parse as parse_memory
    memory = parse_memory(text)
    if memory:
        return memory
    from .personal_review import parse as parse_review
    review = parse_review(text)
    if review:
        return review
    from .personal_focus import parse as parse_priority
    priority = parse_priority(text)
    if priority:
        return priority
    from .personal_decisions import parse as parse_decision
    decision = parse_decision(text)
    if decision:
        return decision
    from .personal_reminder_schedule import parse as parse_reschedule
    rescheduled = parse_reschedule(text)
    if rescheduled:
        return rescheduled
    view = parse_view(low)
    if view:
        return view
    for kind, words in {'task': ('мои задачи', 'покажи задачи', 'список задач'),
                        'idea': ('мои идеи', 'покажи идеи'),
                        'note': ('мои заметки', 'покажи заметки'),
                        'reminder': ('мои напоминания', 'покажи напоминания')}.items():
        if low in words:
            return {'action': 'list', 'category': kind}
    commands = {'готово': 'done', 'заверши': 'done', 'отложи': 'deferred',
                'возобнови': 'active', 'делегируй': 'delegated',
                'заблокируй': 'blocked', 'ожидание': 'waiting'}
    match = re.fullmatch(r'(' + '|'.join(commands) + r') (?:задачу )?№?([0-9]{1,16})', low)
    if match:
        return {'action': 'status', 'number': match[2], 'status': commands[match[1]]}
    match = re.fullmatch(r'это (задача|идея|заметка) №?([0-9]{1,16})', low)
    if match:
        return {'action': 'category', 'number': match[2],
                'category': {'задача': 'task', 'идея': 'idea', 'заметка': 'note'}[match[1]]}
    match = re.fullmatch(r'(?:раздел|проект) №?([0-9]{1,16}):\s*(.+)', low)
    if match:
        return ({'action': 'project', 'number': match[1], 'project_id': PROJECT_ALIASES[match[2]]}
                if match[2] in PROJECT_ALIASES else {'action': 'invalid_project'})
    match = re.fullmatch(r'(?:я )?планирую (.+)|на потом[: ,]+(.+)', text, re.I)
    if match:
        return {'action': 'create', 'category': 'task', 'title': match[1] or match[2], 'status': 'deferred'}
    if re.match(r'^напомни\b', low):
        if (re.search(r'\b(?:или|либо|если)\b', low)
                or len(re.findall(r'\bв [0-2]?\d(?::[0-5]\d)?\b', low)) > 1):
            return {'action': 'invalid_reminder'}
        match = re.fullmatch(r'напомни(?: мне)? (?P<date>сегодня|завтра|послезавтра|\d{4}-\d{2}-\d{2}) '
            r'в (?P<hour>[0-2]?\d)(?::(?P<colon>[0-5]\d)| (?P<unit>час|часа|часов)'
            r'(?: (?P<minutes>[0-5]?\d) минут(?:а|у|ы)?)?)?[,:]? (?P<title>.+)', text, re.I)
        if not match or int(match['hour']) > 23:
            return {'action': 'invalid_reminder'}
        title = match['title']
        # An unconsumed time suffix is not the reminder title. Never turn
        # "9 часов 75 минут" or "9 вечера" into an invented 09:00 reminder.
        units = r'(?:час(?:а|ов|ы|у)?|минут(?:а|у|ы)?|секунд(?:а|у|ы)?)'
        word_number = r'(?:ноль|нуль|один|одна|два|две|три|четыре|пять|шесть|семь|восемь|девять|десять|'
        word_number += r'одиннадцать|двенадцать|тринадцать|четырнадцать|пятнадцать|шестнадцать|семнадцать|'
        word_number += r'восемнадцать|девятнадцать|двадцать|тридцать|сорок|пятьдесят|шестьдесят)\b'
        if (re.match(r'^(?:' + units + r'|утра|утром|дня|днём|днем|вечера|вечером|ночи|ночью)\b', title, re.I)
                or re.match(r'^(?:ч|мин|сек)\.?(?=\s|\d|$)', title, re.I)
                or re.match(r'^[+-]?\d+\s*(?::|\s+' + units + r'\b)', title, re.I)
                or (match['unit'] and (re.match(r'^[+-]?\d', title)
                    or re.match(word_number, title, re.I)
                    or re.match(r'^(?:половин\w*|четверт\w*|с половиной)\b', title, re.I)
                    or re.match(r'^\w+(?: \w+)? минут(?:а|у|ы)?\b', title, re.I)))):
            return {'action': 'invalid_reminder'}
        minute = match['colon'] or match['minutes'] or '0'
        return {'action': 'create', 'category': 'reminder', 'title': title,
                'date': match['date'].lower(), 'clock': f"{int(match['hour']):02}:{int(minute):02}"}
    match = re.fullmatch(r'(?:(?:запиши|сохрани)(?: мне)? |отдельн(?:ая|ую) )?'
                        r'(идею|идея|заметку|заметка|задачу|задача)[: ,]+(.+)', text, re.I)
    if match:
        category = {'идею': 'idea', 'идея': 'idea', 'заметку': 'note', 'заметка': 'note',
                    'задачу': 'task', 'задача': 'task'}[match[1].lower()]
        return {'action': 'create', 'category': category, 'title': match[2]}
    if re.match(r'^(купить|позвонить|проверить|заказать|подготовить|забрать|отправить|оплатить)\s', low):
        return {'action': 'create', 'category': 'task', 'title': text}
    return None


def project_hint(value):
    aliases = {'vanilla-sugar': r'\b(?:кондитерск\w*|vanilla\s*&?\s*sugar|ваниль и сахар)\b',
               'lnauto': r'\b(?:автосервис\w*|lnauto)\b',
               'capital-lab': r'\bcapital lab\b', 'command-center': r'\b(?:jarvis|джарвис)\b'}
    matches = [key for key, pattern in aliases.items() if re.search(pattern, value, re.I)]
    return matches[0] if len(matches) == 1 else None


def due_at(intent, received, timezone, now):
    zone = ZoneInfo(timezone)
    day = intent['date']
    relative = {'сегодня': 0, 'завтра': 1, 'послезавтра': 2}
    if day in relative:
        day = (received.astimezone(zone).date() + timedelta(days=relative[day])).isoformat()
    local = datetime.combine(date.fromisoformat(day), datetime.strptime(intent['clock'], '%H:%M').time())
    moment = local.replace(tzinfo=zone)
    if (moment.astimezone(ZoneInfo('UTC')).astimezone(zone).replace(tzinfo=None) != local
            or moment.replace(fold=0).utcoffset() != moment.replace(fold=1).utcoffset()
            or not now < moment <= now + timedelta(days=366)):
        raise ValueError('personal_reminder_time_invalid')
    return moment.isoformat()


def records(bridge, session, request_ids=None):
    query = select(Audit).where(
        Audit.event['kind'].as_string().in_([CREATED, CHANGED]),
        Audit.event['profile'].as_string() == bridge.profile)
    if request_ids is not None:
        if not request_ids:
            return {}
        query = query.where(Audit.event['request_id'].as_string().in_(request_ids))
    rows = list(session.scalars(query.order_by(Audit.sequence).limit(5001)))
    if len(rows) > 5000:
        raise Denied('personal_inbox_history_limit')
    source_ids = [row.event.get('request_id') for row in rows if isinstance(row.event.get('request_id'), str)]
    sources = {row.id: row for row in session.scalars(select(TelegramInbox).where(TelegramInbox.id.in_(source_ids)))}
    result = {}
    for row in rows:
        e = row.event
        rid, document = e.get('request_id'), e.get('document')
        if not isinstance(rid, str):
            raise Denied('personal_inbox_history_invalid')
        previous = result.get(rid)
        if (e.get('actor') != 'owner' or not isinstance(document, dict)
                or set(document) != {'title', 'category', 'status', 'due_at'}
                or document['category'] not in LABELS or document['status'] not in STATES
                or not isinstance(document['title'], str) or not 1 <= len(document['title']) <= 500
                or (document['due_at'] is not None and document['category'] != 'reminder')
                or e.get('document_hash') != digest(document)
                or e.get('version') != (previous['version'] + 1 if previous else 1)
                or (e['kind'] == CREATED) != (previous is None)):
            raise Denied('personal_inbox_history_invalid')
        source = sources.get(rid)
        if (not source or source.profile != bridge.profile or source.task_id is not None
                or source.fingerprint != e.get('request_fingerprint')):
            raise Denied('personal_inbox_source_changed')
        if document['due_at'] is not None:
            try:
                moment = datetime.fromisoformat(document['due_at'])
                if moment.tzinfo is None:
                    raise ValueError()
            except (ValueError, TypeError):
                raise Denied('personal_inbox_history_invalid') from None
        result[rid] = {'id': rid, 'version': e['version'], **document}
    # Archived requests retain history but cannot keep producing notifications.
    result = {rid: item for rid, item in result.items() if sources[rid].state == 'NEEDS_PLANNING'}
    from .telegram_requests import captured_text
    for rid, item in result.items():
        bridge.check_text(captured_text(session, sources[rid]))
        bridge.check_text(item['title'])
    return result


def select_view(items, assignments, category, *, project_id='all', status=None, undated=False,
                through=None, timezone='Europe/Moscow'):
    result = [r for r in items if r['category'] == category and r['status'] != 'done']
    if project_id != 'all':
        result = [r for r in result if assignments.get(r['id'], {}).get('project_id') == project_id]
    if status:
        result = [r for r in result if r['status'] == status]
    if undated:
        result = [r for r in result if r['due_at'] is None and r.get('task_deadline') is None]
    if through:
        result = [r for r in result if not r['due_at']
                  or datetime.fromisoformat(r['due_at']).astimezone(ZoneInfo(timezone)).date() <= through]
        result = [r for r in result if not r.get('task_deadline')
                  or date.fromisoformat(r['task_deadline']) <= through]
    return result


def render(bridge, session, category='task', *, period=None, limit=12, project_id='all', status=None, undated=False):
    from .project_inbox import history, PROJECTS
    assigned, _ = history(session)
    labels = dict(PROJECTS)
    through, timezone = None, 'Europe/Moscow'
    if period is not None:
        from .attention_schedule import current
        timezone = current(session).get('timezone', 'Europe/Moscow')
        today = bridge.store.now(session).astimezone(ZoneInfo(timezone)).date()
        through = today + timedelta(days=1 if period == 'tomorrow' else 6 if period == 'week' else 0)
    saved = records(bridge, session)
    if category == 'task':
        from .personal_deadlines import deadlines
        dates = deadlines(bridge, session, saved)
        saved = {rid: {**item, 'task_deadline': dates.get(rid, {}).get('date')} for rid, item in saved.items()}
    items = select_view(list(saved.values()), assigned, category,
        project_id=project_id, status=status, undated=undated, through=through, timezone=timezone)
    title = {'task': 'Личные задачи', 'idea': 'Банк идей', 'note': 'Заметки', 'reminder': 'Личные напоминания'}[category]
    if undated:
        title = 'Дела без срока'
    if status == 'deferred':
        title = 'Отложенные дела'
    if project_id != 'all':
        title += ' · ' + labels.get(project_id, 'Не распределён')
    lines = [title + ':']
    for r in items[-limit:]:
        project = labels.get(assigned.get(r['id'], {}).get('project_id'), 'Не распределён')
        when = ' · ' + r['due_at'] if r['due_at'] else ' · без срока'
        if r.get('task_deadline'):
            when = ' · срок ' + r['task_deadline']
        title = r['title'][:140] + ('…' if len(r['title']) > 140 else '')
        lines.append(f"• №{r['id'].rsplit(':', 1)[1]} {title} · {project} · {STATES[r['status']]}{when}")
    if not items:
        lines.append('Пока нет записей.')
    if len(items) > limit:
        lines.append(f'Показаны последние {limit} записей.')
    if category == 'reminder' and items:
        lines.append('Перенос: «Перенеси напоминание №123 на завтра в 10:30» — подставьте номер записи.')
    return '\n'.join(lines)[:3800]


def handle_locked(bridge, session, iid, value, *, received_at=None):
    from .assistant_policy import assistant_only
    if not assistant_only():
        return False
    intent = parse(value)
    if intent is None:
        return False
    if intent['action'] in {'effort_view', 'invalid_effort_view'}:
        from .personal_effort import render as effort_render
        bridge.finish(session, iid, effort_render(bridge, session, intent))
        return True
    if intent['action'] == 'deadline_view':
        from .personal_deadlines import render as deadlines_render
        bridge.finish(session, iid, deadlines_render(bridge, session, intent))
        return True
    if intent['action'] in {'personal_departments', 'invalid_departments'}:
        from .personal_departments import render as departments_render
        bridge.finish(session, iid, departments_render(bridge, session, intent))
        return True
    if intent['action'] == 'personal_workload':
        from .personal_workload import render as workload_render
        bridge.finish(session, iid, workload_render(bridge, session))
        return True
    if intent['action'] == 'briefing_status':
        from .personal_briefings import status
        bridge.finish(session, iid, status(bridge, session))
        return True
    if intent['action'] == 'briefing_preview':
        from .personal_briefings import render as briefing_render
        bridge.finish(session, iid, briefing_render(bridge, session, intent['mode']))
        return True
    if intent['action'] == 'briefing_change' and not intent['enabled']:
        from .personal_briefings import change
        return change(bridge, session, iid, intent)
    if intent['action'] in {'memory_search', 'memory_page', 'invalid_memory_search'}:
        from .personal_memory import render as memory_render
        bridge.finish(session, iid, memory_render(bridge, session, intent, query_number=iid.rsplit(':', 1)[-1]))
        return True
    if intent['action'] == 'personal_review':
        from .personal_review import render as review_render
        bridge.finish(session, iid, review_render(bridge, session, intent['period']))
        return True
    if intent['action'] == 'decisions':
        from .personal_decisions import render as decisions
        bridge.finish(session, iid, decisions(bridge, session))
        return True
    if intent['action'] == 'list':
        options = {key: intent[key] for key in ('project_id', 'status', 'undated') if key in intent}
        bridge.finish(session, iid, render(bridge, session, intent['category'], **options))
        return True
    if intent['action'] == 'unknown_list_project':
        bridge.finish(session, iid, 'Раздел не распознан. Например: «Планы по кондитерской» или «Идеи по автосервису».')
        return True
    control = session.get(Control, 1)
    if control.halted or control.recovery:
        bridge.finish(session, iid, 'Изменение личных записей на паузе. Снять остановку: /resume.')
        return True
    if intent['action'] in {'effort_change', 'invalid_effort'}:
        from .personal_effort import change as effort_change
        return effort_change(bridge, session, iid, intent)
    if intent['action'] in {'deadline_change', 'invalid_deadline'}:
        from .personal_deadlines import change as deadline_change
        return deadline_change(bridge, session, iid, intent, received_at=received_at)
    if intent['action'] == 'briefing_change':
        from .personal_briefings import change
        return change(bridge, session, iid, intent)
    if intent['action'] == 'invalid_briefing':
        bridge.finish(session, iid, 'Брифинги не изменены. Например: '
            '«Брифинги: утро 09:00, вечер 21:00, неделя вс 18:00». Времена должны различаться.')
        return True
    if intent['action'] in {'priority', 'invalid_priority'}:
        from .personal_focus import change
        return change(bridge, session, iid, intent)
    if intent['action'] == 'invalid_decision':
        bridge.finish(session, iid, 'Решение не сохранено: укажите решение и причину, всего до 500 символов. '
                      'Например: «Решение: отложить каталог. Причина: сначала закрыть текущие задачи».')
        return True
    if intent['action'] == 'invalid_reminder':
        bridge.finish(session, iid, 'Напоминание не создано: нужны точная дата, время и текст. '
                      'Например: «Напомни завтра в 11:00 позвонить поставщику».')
        return True
    if intent['action'] == 'invalid_project':
        bridge.finish(session, iid, 'Раздел не изменён. Доступны: кондитерская, автосервис, Capital Lab, Jarvis, без проекта.')
        return True
    if intent['action'] in {'reschedule', 'invalid_reschedule'}:
        from .personal_reminder_schedule import handle as reschedule
        return reschedule(bridge, session, iid, intent, received_at=received_at)
    row = session.get(TelegramInbox, iid)
    all_records = records(bridge, session)
    if intent['action'] in {'status', 'category', 'project'}:
        rid = bridge.profile + ':' + intent['number']
        item = all_records.get(rid)
        if not item:
            bridge.finish(session, iid, 'Личная запись с таким номером не найдена. Покажите «мои задачи» или «мои идеи».')
            return True
        if intent['action'] == 'project':
            from .project_inbox import classify_locked, history, PROJECTS
            current, _ = history(session)
            version = current.get(rid, {}).get('version', 0)
            classify_locked(bridge.store, session, 'owner', rid, intent['project_id'], version,
                            str(uuid5(NAMESPACE_URL, 'personal-project-change:' + iid)))
            label = dict(PROJECTS).get(intent['project_id'], 'Не распределён')
            bridge.finish(session, iid, f'Раздел записи №{intent["number"]}: {label}.')
            return True
        if intent['action'] == 'status' and item['category'] not in {'task', 'reminder'}:
            bridge.finish(session, iid, 'Это идея или заметка. Для превращения в задачу напишите '
                          f'«Это задача №{intent["number"]}».')
            return True
        document = {k: item[k] for k in ('title', 'category', 'status', 'due_at')}
        if intent['action'] == 'category':
            document.update(category=intent['category'], status='active', due_at=None)
        else:
            document['status'] = intent['status']
        if document == {k: item[k] for k in document}:
            bridge.finish(session, iid, 'Запись уже в этом состоянии. Ничего не изменено.')
            return True
        source = session.get(TelegramInbox, rid)
        bridge.store.audit(session, CHANGED, 'owner', profile=bridge.profile, request_id=rid,
            request_fingerprint=source.fingerprint, version=item['version'] + 1,
            document=document, document_hash=digest(document), source_iid=iid)
        bridge.finish(session, iid, f"№{intent['number']}: {LABELS[document['category']]} · {STATES[document['status']]}. "
                      'Обновлена личная запись; внешние действия не выполнялись.')
        return True
    if len(all_records) >= MAX_RECORDS:
        raise Denied('personal_inbox_capacity')
    title = intent['title'].strip()
    if not 1 <= len(title) <= 500:
        bridge.finish(session, iid, 'Запись не сохранена: нужен текст длиной до 500 символов.')
        return True
    due = None
    if intent['category'] == 'reminder':
        from .attention_schedule import current
        schedule = current(session)
        if not schedule.get('configured'):
            bridge.finish(session, iid, 'Напоминание не создано: сначала нужно настроить часовой пояс владельца.')
            return True
        try:
            due = due_at(intent, received_at or row.created_at, schedule['timezone'], bridge.store.now(session))
        except (ValueError, KeyError):
            bridge.finish(session, iid, 'Напоминание не создано: дата или время некорректны либо уже прошли. '
                          'Укажите будущую дату, время и текст поручения.')
            return True
    row.state = 'NEEDS_PLANNING'
    document = {'title': title, 'category': intent['category'], 'status': intent.get('status', 'active'), 'due_at': due}
    bridge.store.audit(session, CREATED, 'owner', profile=bridge.profile, request_id=iid,
        request_fingerprint=row.fingerprint, version=1, document=document, document_hash=digest(document))
    from .personal_decisions import record as record_decision
    record_decision(bridge, session, row, intent, document)
    from .project_inbox import classify_locked, PROJECTS
    project = project_hint(title)
    if project:
        classify_locked(bridge.store, session, 'owner', iid, project, 0,
                        str(uuid5(NAMESPACE_URL, 'personal-project:' + iid)))
    number = iid.rsplit(':', 1)[1]
    when = '\nНапомню: ' + due + ' в Telegram. В Google событие не создавалось.' if due else '\nСрок не назначен.'
    saved = 'сохранено' if intent['category'] == 'reminder' else 'сохранена'
    label = dict(PROJECTS).get(project, 'Не распределён')
    text = f"{LABELS[document['category']]} {saved}: №{number}.\n{title}\nРаздел: {label}.{when}"
    if intent.get('decision_log'):
        text = f'Решение сохранено: №{number}.\n{title}\nРаздел: {label}.\nПосмотреть: «Мои решения».'
    if document['status'] == 'deferred':
        text += '\nСохранено на потом. Посмотреть: «Что отложено».'
    if intent['category'] == 'task':
        text += f'\nЗавершить: «Готово №{number}». Само поручение ещё не выполнено.'
    else:
        text += f'\nИсправить тип: «Это задача №{number}» или «Это идея №{number}».'
    text += f'\nИзменить раздел: «Раздел №{number}: автосервис».'
    bridge.enqueue(session, iid + ':reply', text)
    return True


def collect_reminders(bridge, session):
    control = session.get(Control, 1)
    if control.halted or control.recovery:
        return []
    queued = []
    now = bridge.store.now(session)
    from sqlalchemy.orm import aliased
    from .personal_reminder_schedule import generation
    # Group history once, rather than scanning the audit again for every record.
    request_id = Audit.event['request_id'].as_string()
    latest = select(request_id.label('request_id'),
        func.max(Audit.sequence).label('sequence'),
        func.max(case((Audit.event['rescheduled'].as_boolean().is_(True),
                       Audit.event['version'].as_integer()), else_=1)).label('schedule_version')
    ).where(Audit.event['kind'].as_string().in_([CREATED, CHANGED]),
        Audit.event['profile'].as_string() == bridge.profile
    ).group_by(request_id).cte('personal_latest_schedule')
    queued_audit = aliased(Audit)
    already = select(queued_audit.sequence).where(
        queued_audit.event['kind'].as_string() == REMINDER,
        queued_audit.event['profile'].as_string() == bridge.profile,
        queued_audit.event['request_id'].as_string() == latest.c.request_id,
        func.coalesce(queued_audit.event['schedule_version'].as_integer(), 1) == latest.c.schedule_version
    ).correlate(latest).exists()
    # Most polls have no due reminders. Avoid walking all saved tasks/ideas on every poll.
    due_ids = list(session.scalars(select(Audit.event['request_id'].as_string()).join(latest,
        latest.c.sequence == Audit.sequence).join(TelegramInbox,
        TelegramInbox.id == Audit.event['request_id'].as_string()).where(
        Audit.event['kind'].as_string().in_([CREATED, CHANGED]), Audit.event['profile'].as_string() == bridge.profile,
        Audit.event['document']['category'].as_string() == 'reminder', TelegramInbox.state == 'NEEDS_PLANNING',
        Audit.event['document']['status'].as_string() == 'active',
        cast(Audit.event['document']['due_at'].as_string(), DateTime(timezone=True)) <= now,
        ~already).limit(MAX_RECORDS + 1)))
    if len(due_ids) > MAX_RECORDS:
        raise Denied('personal_inbox_capacity')
    for r in records(bridge, session, due_ids).values():
        if r['category'] != 'reminder' or r['status'] != 'active' or not r['due_at']:
            continue
        if datetime.fromisoformat(r['due_at']) > now:
            continue
        text = f"Напоминание №{r['id'].rsplit(':', 1)[1]}: {r['title']}\nНазначено: {r['due_at']}"
        schedule_version = generation(session, bridge.profile, r['id'])
        if schedule_version > r['version']:
            raise Denied('personal_reminder_schedule_invalid')
        key = f"personal-reminder:{r['id']}"
        if schedule_version > 1:
            key += f':schedule:{schedule_version}'
        delivery = bridge.enqueue(session, key, text)
        bridge.store.audit(session, REMINDER, 'system', profile=bridge.profile, request_id=r['id'],
            version=r['version'], document_hash=digest({k: r[k] for k in ('title', 'category', 'status', 'due_at')}),
            delivery_id=delivery, due_at=r['due_at'], schedule_version=schedule_version)
        queued.append(delivery)
    return queued


def delivery_allowed(bridge, session, delivery):
    """Recheck a due notification before HTTP; never retry an uncertain send."""
    anchor = session.scalar(select(Audit).where(Audit.event['kind'].as_string() == REMINDER,
        Audit.event['profile'].as_string() == bridge.profile,
        Audit.event['delivery_id'].as_string() == delivery.id).limit(1))
    if not anchor:
        return True
    control = session.get(Control, 1)
    event = anchor.event
    item = records(bridge, session, [event['request_id']]).get(event['request_id'])
    valid = (not control.halted and not control.recovery and item is not None
             and item['category'] == 'reminder' and item['status'] == 'active'
             and item['version'] == event['version']
             and digest({k: item[k] for k in ('title', 'category', 'status', 'due_at')}) == event['document_hash'])
    if not valid:
        delivery.state = 'CANCELLED'
        bridge.store.audit(session, 'personal_inbox_reminder_suppressed', 'system', profile=bridge.profile,
            request_id=event['request_id'], delivery_id=delivery.id, reason='stopped_or_record_changed')
    return valid
