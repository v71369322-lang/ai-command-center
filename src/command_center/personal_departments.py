"""Read-only project views over explicit title labels, never inferred categorization."""
import re
from collections import Counter

from .personal_focus import fits
from .store import Denied

LABELS = {'crm': 'CRM', 'маркетинг': 'Маркетинг', 'финансы': 'Финансы', 'общие': 'Общие'}
PAGE_SIZE = 5


def parse(value):
    from .personal_inbox import PROJECT_ALIASES
    value = ' '.join(value.casefold().split()).rstrip('.!?')
    match = re.fullmatch(r'(направления по|все задачи по|задачи по) (.+?)(?: страница ([0-9]{1,4}))?', value)
    if not match:
        return None
    action, target, page = match.groups()
    # Preserve the existing plain project list command.
    if action == 'задачи по' and ':' not in target:
        return None
    project, sep, department = target.partition(':')
    department = department.strip()
    if (project.strip() not in PROJECT_ALIASES or PROJECT_ALIASES[project.strip()] is None
            or action != 'задачи по' and sep or action == 'задачи по' and department not in LABELS
            or page is not None and (not 1 <= int(page) <= 200 or action == 'направления по')):
        return {'action': 'invalid_departments'}
    return {'action': 'personal_departments', 'project_id': PROJECT_ALIASES[project.strip()],
            'department': department if sep else None, 'page': int(page or 1),
            'summary': action == 'направления по'}


def department(title, project_id):
    from .personal_inbox import PROJECT_ALIASES
    # Only an explicit leading label with the same authoritative project counts.
    match = re.fullmatch(r'([^·]+)\s*·\s*(CRM|маркетинг|финансы|общие)\s*[—–-]\s*(.+)', title, re.I)
    if (not match or not match[3].strip()
            or PROJECT_ALIASES.get(match[1].strip().casefold()) != project_id):
        return None
    return match[2].casefold()


def select_tasks(items, assignments, project_id):
    from .personal_workload import STATES
    return [item for item in items.values()
            if item['category'] == 'task' and item['status'] in STATES
            and assignments.get(item['id'], {}).get('project_id') == project_id]


def overview(bridge, items, assignments, intent):
    from .personal_inbox import PROJECT_ALIASES, STATES
    from .project_inbox import PROJECTS
    project = dict(PROJECTS)[intent['project_id']]
    query_project = next(name for name, pid in PROJECT_ALIASES.items() if pid == intent['project_id'])
    selected = select_tasks(items, assignments, intent['project_id'])
    counts = Counter(department(item['title'], intent['project_id']) for item in selected)
    footer = ('\nНаправление — только явная метка в начале названия, не AI-классификация. '
              'Без метки не означает «Общие». Только открытые задачи; идеи, заметки, '
              'напоминания, завершённые и архив исключены. '
              'Записи, сроки, календарь и уведомления не изменены.')
    text = f'Открытые задачи · {project}\n'
    if intent['summary']:
        text += f'Всего: {len(selected)}.\n'
        text += '\n'.join(f'{label}: {counts[key]}' for key, label in LABELS.items())
        text += f'\nБез явного направления: {counts[None]}.\n'
        text += ('\nНапример: «Задачи по кондитерской: CRM» или '
                 '«Задачи по автосервису: финансы».\n'
                 'Все открытые дела проекта: «Все задачи по ' + query_project + '».')
        return text + footer
    if intent['department']:
        selected = [item for item in selected
                    if department(item['title'], intent['project_id']) == intent['department']]
        text += f"Направление: {LABELS[intent['department']]}.\n"
    pages = max(1, (len(selected) + PAGE_SIZE - 1) // PAGE_SIZE)
    page = intent['page']
    text += f'Всего: {len(selected)}. Страница {page} из {pages}.\n'
    if page > pages:
        return text + 'Такой страницы нет; начните со страницы 1.' + footer
    shown = selected[(page - 1) * PAGE_SIZE:page * PAGE_SIZE]
    for item in shown:
        number = item['id'].rsplit(':', 1)[1]
        title = item['title'][:60] + ('…' if len(item['title']) > 60 else '')
        text += f"\n№{number} · {STATES[item['status']]}\n{title}\nПолностью: /request {number}\n"
    if not selected:
        text += 'Подходящих открытых задач нет.\n'
    if page < pages:
        command = (f"Задачи по {query_project}: {LABELS[intent['department']]}" if intent['department']
                   else f'Все задачи по {query_project}')
        text += f'\nДальше: «{command} страница {page + 1}».\n'
    text += '\nПорядок сохранения; страницы отражают текущий реестр, не фиксированный снимок.'
    if not fits(bridge, text + footer):
        raise Denied('personal_department_wire_budget')
    return text + footer


def render(bridge, session, intent):
    from .personal_inbox import records
    from .project_inbox import history
    if intent['action'] == 'invalid_departments':
        return ('Укажите проект и направление CRM, маркетинг, финансы или общие. '
                'Например: «Задачи по кондитерской: CRM»; '
                '«Все задачи по автосервису страница 2»; «Направления по кондитерской». '
                'Записи не изменены.')
    assigned, _ = history(session)
    return overview(bridge, records(bridge, session), assigned, intent)
