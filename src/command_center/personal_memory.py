"""Bounded lexical recall over checked personal records; no generated answers."""
import re
import unicodedata

from .personal_focus import fits
from .store import Denied


def words(value):
    return re.findall(r'[^\W_]+', unicodedata.normalize('NFC', value).casefold().replace('ё', 'е'))


def parse(value):
    from .personal_inbox import PROJECT_ALIASES
    reference = re.fullmatch(r'память №?([0-9]{1,16}):\s*страница ([0-9]{1,5})', value, re.I)
    if reference:
        return ({'action': 'memory_page', 'number': reference[1], 'page': int(reference[2])}
                if 1 <= int(reference[2]) <= 1000 else {'action': 'invalid_memory_search'})
    page = None
    suffix = re.search(r';\s*страница\s+([0-9]{1,5})$', value, re.I)
    if suffix:
        page = int(suffix[1])
        value = value[:suffix.start()].rstrip()
    match = re.fullmatch(r'найди в памяти (по [^:]+|без проекта):\s*(.*)', value, re.I)
    project = 'all'
    if match:
        name, query = match[1].lower(), match[2]
        if name.startswith('по '):
            name = name[3:]
        if name not in PROJECT_ALIASES:
            return {'action': 'invalid_memory_search'}
        project = PROJECT_ALIASES[name]
    else:
        match = re.fullmatch(r'(?:найди в памяти[: ]+|поиск в памяти[: ]+|что я записывал про )(.+)', value, re.I)
        if not match:
            return ({'action': 'invalid_memory_search'} if value.lower() in {
                'найди в памяти', 'найди в памяти:', 'поиск в памяти', 'поиск в памяти:'} else None)
        query = match[1]
    if page is not None and not 1 <= page <= 1000 or re.search(r';\s*страница\b', query, re.I):
        return {'action': 'invalid_memory_search'}
    tokens = list(dict.fromkeys(words(query)))
    if not 2 <= len(query) <= 120 or len(query.encode()) > 240 or not 1 <= len(tokens) <= 8:
        return {'action': 'invalid_memory_search'}
    if any(len(token) < 2 for token in tokens):
        return {'action': 'invalid_memory_search'}
    return {'action': 'memory_search', 'query': query, 'project_id': project,
            **({'page': page} if page is not None else {})}


def search(items, query, assignments, project_id='all'):
    tokens = list(dict.fromkeys(words(query)))
    found = []
    for order, item in enumerate(items.values()):
        if project_id != 'all' and assignments.get(item['id'], {}).get('project_id') != project_id:
            continue
        text = set(words(item['title']))
        if not tokens or not all(t in text or (len(t) >= 4 and any(w.startswith(t) for w in text)) for t in tokens):
            continue
        found.append((sum(t in text for t in tokens), order, item))
    return [item for _, _, item in sorted(found, key=lambda r: (r[0], r[1]), reverse=True)]


def overview(bridge, items, assigned, intent, query_number=None):
    from .personal_inbox import LABELS, STATES, PROJECT_ALIASES
    from .project_inbox import PROJECTS
    found = search(items, intent['query'], assigned, intent['project_id'])
    labels = dict(PROJECTS)
    heading = 'Поиск в памяти · совпадения по словам'
    prefix = 'Найди в памяти'
    if intent['project_id'] != 'all':
        heading += ' · ' + labels.get(intent['project_id'], 'Не распределён')
        alias = next(k for k, v in PROJECT_ALIASES.items() if v == intent['project_id'])
        prefix += ' без проекта' if intent['project_id'] is None else ' по ' + alias
    def command(page):
        return f'Память №{query_number}: страница {page}' if query_number else f'{prefix}: {intent["query"]}; страница {page}'
    def header(page, pages):
        return heading + f'\nСтраница {page} из {pages}.\n'
    def footer(shown, next_page=None):
        return (f'\nНайдено {len(found)}, показано {shown}. По словам; точные выше, затем новые. '
            'Архив и вложения исключены. Текст не проверялся; действий нет. '
            'При изменениях страницы сдвигаются.'
            + (f'\nДальше: «{command(next_page)}».' if next_page and query_number else ''))
    pages, entries = [], []
    for item in found:
        number = item['id'].rsplit(':', 1)[1]
        label = labels.get(assigned.get(item['id'], {}).get('project_id'), 'Не распределён')
        entry = (f"\n№{number} · {LABELS[item['category']]} · {STATES[item['status']]} · {label}\n"
                 + item['title'])
        if item.get('due_at'):
            entry += '\nВремя напоминания: ' + item['due_at']
        entry += f'\nИсходная запись: /request {number}\n'
        # Full saved text, including reasons/negation; choose fewer complete records.
        if entries and (len(entries) == 5 or not fits(bridge,
                header(1000, 1000) + ''.join([*entries, entry]) + footer(5, 1000))):
            pages.append(entries)
            entries = []
        if not fits(bridge, header(1000, 1000) + entry + footer(5, 1000)):
            raise Denied('personal_memory_wire_budget')
        entries.append(entry)
    if entries or not pages:
        pages.append(entries)
    page = intent.get('page', 1)
    text = header(page, len(pages))
    if page > len(pages):
        return text + 'Такой страницы нет. Начать заново: «' + command(1) + '».\n' + footer(0)
    selected = pages[page - 1]
    text += ''.join(selected)
    if not found:
        text += '\nСовпадений нет. Попробуйте меньше слов или другое начало слова.\n'
    text += footer(len(selected), page + 1 if page < len(pages) else None)
    return text


def render(bridge, session, intent, *, query_number=None):
    from .personal_inbox import records, parse as inbox_parse
    from .project_inbox import history
    if intent['action'] == 'memory_page':
        from sqlalchemy import select
        from .models import Audit, TelegramInbox
        from .store import digest
        row = session.get(TelegramInbox, bridge.profile + ':' + intent['number'])
        if (row is None or row.profile != bridge.profile or row.state != 'DONE'
                or row.task_id is not None or row.fingerprint != digest(row.intent)
                or row.intent.get('kind') not in {'capture', 'voice_confirm'}):
            return 'Исходный поиск недоступен. Начните заново: «Найди в памяти: каталог».'
        anchor = session.scalar(select(Audit.sequence).where(
            Audit.event['kind'].as_string() == 'telegram_update_received',
            Audit.event['actor'].as_string() == 'owner',
            Audit.event['profile'].as_string() == bridge.profile,
            Audit.event['update_id'].as_string() == intent['number'],
            Audit.event['intent_hash'].as_string() == row.fingerprint).limit(1))
        if anchor is None:
            return 'Исходный поиск недоступен. Начните заново: «Найди в памяти: каталог».'
        value = row.intent.get('text', '')
        if row.intent['kind'] == 'voice_confirm':
            from .telegram_voice_transcripts import ACCEPTED
            accepted = session.scalar(select(Audit).where(
                Audit.event['kind'].as_string() == ACCEPTED,
                Audit.event['actor'].as_string() == 'owner',
                Audit.event['profile'].as_string() == bridge.profile,
                Audit.event['request_id'].as_string() == row.id,
                Audit.event['request_fingerprint'].as_string() == row.fingerprint).limit(1))
            if (not row.intent.get('confirm') or accepted is None
                    or not isinstance(accepted.event.get('text'), str)
                    or accepted.event.get('text_hash') != digest(accepted.event['text'])
                    or accepted.event.get('task_created') is not False):
                return 'Подтверждённый поиск недоступен. Начните заново: «Найди в памяти: каталог».'
            value = accepted.event['text']
        original = inbox_parse(value)
        if not original or original['action'] != 'memory_search':
            return 'Нужен номер исходного поиска. Начните заново: «Найди в памяти: каталог».'
        query_number = intent['number']
        intent = {**original, 'page': intent['page']}
    if intent['action'] == 'invalid_memory_search':
        return ('Укажите 1–8 слов, до 120 символов. Например: «Найди в памяти: каталог» '
            'или «Найди в памяти по автосервису: поставщик». Короткие слова — от двух букв. '
            'Страница: «Найди в памяти: каталог; страница 2», от 1 до 1000.')
    items = records(bridge, session)
    assigned, _ = history(session)
    return overview(bridge, items, assigned, intent, query_number)
