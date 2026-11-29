"""Bounded lexical recall over checked personal records; no generated answers."""
import re
import unicodedata

from .personal_focus import fits


def words(value):
    return re.findall(r'[^\W_]+', unicodedata.normalize('NFC', value).casefold().replace('ё', 'е'))


def parse(value):
    from .personal_inbox import PROJECT_ALIASES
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
    tokens = list(dict.fromkeys(words(query)))
    if not 2 <= len(query) <= 120 or len(query.encode()) > 240 or not 1 <= len(tokens) <= 8:
        return {'action': 'invalid_memory_search'}
    if any(len(token) < 2 for token in tokens):
        return {'action': 'invalid_memory_search'}
    return {'action': 'memory_search', 'query': query, 'project_id': project}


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


def render(bridge, session, intent):
    from .personal_inbox import LABELS, STATES, records
    from .project_inbox import history, PROJECTS
    if intent['action'] == 'invalid_memory_search':
        return ('Укажите 1–8 слов, до 120 символов. Например: «Найди в памяти: каталог» '
            'или «Найди в памяти по автосервису: поставщик». Короткие слова — от двух букв.')
    items = records(bridge, session)
    assigned, _ = history(session)
    found = search(items, intent['query'], assigned, intent['project_id'])
    labels = dict(PROJECTS)
    text = 'Поиск в памяти · совпадения по словам'
    if intent['project_id'] != 'all':
        text += ' · ' + labels.get(intent['project_id'], 'Не распределён')
    text += '\n'
    def footer(shown):
        return (f'\nНайдено {len(found)}, показано {shown}. Все слова обязательны; от четырёх букв — по началу. '
            'Точные совпадения выше, затем новые записи. Архив и вложения исключены. '
            'Только сохранённые личные записи. Текст не проверялся; действий нет.')
    shown = 0
    for item in found[:5]:
        number = item['id'].rsplit(':', 1)[1]
        label = labels.get(assigned.get(item['id'], {}).get('project_id'), 'Не распределён')
        entry = (f"\n№{number} · {LABELS[item['category']]} · {STATES[item['status']]} · {label}\n"
                 + item['title'])
        if item.get('due_at'):
            entry += '\nВремя напоминания: ' + item['due_at']
        entry += f'\nИсходная запись: /request {number}\n'
        # Full saved text, including reasons/negation; choose fewer complete records.
        if not fits(bridge, text + entry + footer(shown + 1), 8000):
            break
        text += entry
        shown += 1
    if not found:
        text += '\nСовпадений нет. Попробуйте меньше слов или другое начало слова.\n'
    text += footer(shown)
    return text
