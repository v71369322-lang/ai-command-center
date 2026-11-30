"""On-demand inventory of personal work, never an estimate of hours or capacity."""
from collections import Counter
from zoneinfo import ZoneInfo

from .personal_focus import PRIORITIES, fits, priorities, ranked
from .store import Denied

STATES = ('active', 'deferred', 'delegated', 'waiting', 'blocked')
LABELS = ('активно', 'отложено', 'делегировано', 'ожидание', 'блокировано')


def parse(value):
    value = ' '.join(value.lower().split()).rstrip('.!?')
    if value in {'моя нагрузка', 'какая у меня нагрузка', 'обзор нагрузки',
                'нагрузка по проектам', 'покажи нагрузку', 'сколько у меня дел'}:
        return {'action': 'personal_workload'}
    return None


def summarize(items, assignments):
    counts, projects = Counter(), {}
    for rid, item in items.items():
        if item['category'] != 'task' or item['status'] == 'done':
            continue
        state = item['status']
        if state not in STATES:
            raise Denied('personal_workload_state_invalid')
        project = assignments.get(rid, {}).get('project_id')
        counts[state] += 1
        projects.setdefault(project, Counter())[state] += 1
    return counts, projects


def describe(counts):
    return '; '.join(f'{label}: {counts[state]}' for state, label in zip(STATES, LABELS))


def overview(bridge, items, assignments, preferences, stamp):
    from .project_inbox import PROJECTS
    labels = dict(PROJECTS)
    counts, projects = summarize(items, assignments)
    total = sum(counts.values())
    active = ranked(items, preferences)
    suffix = ''
    if counts['blocked']:
        suffix += '\nЕсть заблокированные дела: можно уточнить, что мешает продолжить.\n'
    if counts['delegated'] or counts['waiting']:
        suffix += 'Можно проверить статус делегированных и ожидающих дел.\n'
    suffix += ('\nВыборка — по вашим приоритетам, затем порядку сохранения; это не обязательство выполнить всё сегодня. '
               'Здесь часы занятости и перегрузка не оценивались. '
               'Оценки длительности и бюджет: «Нагрузка на сегодня». '
               'Сроки: «Задачи на сегодня» или «Просроченные задачи». '
               'Идеи, заметки, напоминания, завершённые и архив исключены. '
               'Google и бизнес-системы не запрашивались. Задачи, календарь и уведомления не изменены.')
    text = (f'Обзор нагрузки · {stamp}\n'
            'По сохранённым личным задачам; количество дел, не занятые часы.\n'
            f'Незавершённых дел: {total}.\n{describe(counts)}.\n'
            f'Разделов с незавершёнными делами: {len(projects)} (включая нераспределённые).\n')
    if not total:
        text += '\nОткрытых задач в этом реестре нет. Это не означает отсутствия других обязательств.\n'
    else:
        text += '\nПо проектам:\n'
        shown = 0
        for project, group in sorted(projects.items(), key=lambda p: (p[0] is None, labels.get(p[0], ''))):
            line = f'• {labels.get(project, "Не распределён")}: всего {sum(group.values())}; {describe(group)}.\n'
            if not fits(bridge, text + line + suffix, 6000):
                break
            text += line
            shown += 1
        if shown < len(projects):
            text += f'Показано разделов {shown} из {len(projects)}. Подробности: «Мои задачи».\n'
    text += '\nМожно выбрать следующее действие:\n'
    shown = 0
    omitted = f'Показано 3 из {len(active)} активных дел; остальные: «Мои задачи».\n'
    for item in active[:3]:
        title = item['title'][:100] + ('…' if len(item['title']) > 100 else '')
        project = labels.get(assignments.get(item['id'], {}).get('project_id'), 'Не распределён')
        priority = PRIORITIES[preferences.get(item['id'], {}).get('priority', 'normal')]
        line = f'• №{item["id"].rsplit(":", 1)[1]} · {project} · {priority}: {title}\n'
        if not fits(bridge, text + line + omitted + suffix):
            break
        text += line
        shown += 1
    if not active:
        text += 'Активных задач нет. Можно пересмотреть ожидающие, отложенные и заблокированные дела.\n'
    elif shown < len(active):
        text += f'Показано {shown} из {len(active)} активных дел; остальные: «Мои задачи».\n'
    return text + suffix


def render(bridge, session):
    from .attention_schedule import current
    from .personal_inbox import records
    from .project_inbox import history
    zone = current(session).get('timezone', 'Europe/Moscow')
    stamp = bridge.store.now(session).astimezone(ZoneInfo(zone)).strftime('%d.%m.%Y %H:%M') + ' · ' + zone
    items = records(bridge, session)
    assignments, _ = history(session)
    return overview(bridge, items, assignments, priorities(bridge, session, items), stamp)
