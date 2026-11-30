"""Synthetic data only: explicit labels, complete pagination and owner protocol."""
from copy import deepcopy
from types import SimpleNamespace

import pytest

from command_center.models import Control
from command_center.personal_departments import department, overview, select_tasks
from command_center.personal_inbox import parse, records
from command_center.store import Denied, canonical
from command_center.telegram_bridge import TelegramBridge
from test_personal_inbox import personal as personal
from test_personal_workload import item
from test_telegram_bridge import OWNER, message
from test_telegram_task_status import authority, response


@pytest.mark.parametrize('text,pid,section,page,summary', [
    ('Задачи по кондитерской: CRM', 'vanilla-sugar', 'crm', 1, False),
    ('Задачи по автосервису: финансы страница 2', 'lnauto', 'финансы', 2, False),
    ('Все задачи по автосервису страница 3', 'lnauto', None, 3, False),
    ('Направления по Ваниль и Сахар!', 'vanilla-sugar', None, 1, True),
    ('Все задачи по Capital Lab', 'capital-lab', None, 1, False),
])
def test_query(text, pid, section, page, summary):
    assert parse(text) == {'action': 'personal_departments', 'project_id': pid,
                           'department': section, 'page': page, 'summary': summary}


@pytest.mark.parametrize('text', ['Задачи по кондитерской: деньги',
    'Все задачи по чужому проекту', 'Направления по автосервису страница 2',
    'Все задачи по автосервису страница 0', 'Все задачи по автосервису страница 201',
    'Задачи по автосервису: CRM и заверши всё', 'Все задачи по без проекта'])
def test_invalid_views_cannot_change_data(text):
    assert parse(text) == {'action': 'invalid_departments'}


def test_old_plain_view_and_mentions_are_not_reinterpreted():
    assert parse('Задачи по автосервису') == {'action': 'list', 'category': 'task', 'project_id': 'lnauto'}
    assert parse('Не показывай направления по автосервису') is None
    assert parse('Заметка: Все задачи по автосервису')['action'] == 'create'


@pytest.mark.parametrize('title,pid,expected', [
    ('Ваниль и Сахар · CRM — Пункт', 'vanilla-sugar', 'crm'),
    ('Автосервис · Финансы — Пункт', 'lnauto', 'финансы'),
    ('Автосервис · Общие — Пункт', 'lnauto', 'общие'),
    ('Автосервис · CRM — Пункт', 'vanilla-sugar', None),
    ('Поговорить про CRM', 'lnauto', None),
    ('Чужой проект · CRM — Пункт', 'lnauto', None),
    ('Автосервис · CRM — ', 'lnauto', None),
])
def test_only_explicit_leading_label_for_authoritative_project(title, pid, expected):
    assert department(title, pid) == expected


def test_open_tasks_only_and_no_guessed_general_bucket():
    items = {r['id']: r for r in [item(1), item(2, 'done'), item(3, category='idea'),
        item(4, 'waiting'), item(5), item(6, category='note'), item(7, category='reminder')]}
    assigned = {rid: {'project_id': 'lnauto'} for rid in items if rid != 'test:5'}
    selected = select_tasks(items, assigned, 'lnauto')
    assert [r['id'] for r in selected] == ['test:1', 'test:4']
    text = overview(SimpleNamespace(owner=OWNER), items, assigned, parse('Направления по автосервису'))
    assert 'Всего: 2' in text and 'Общие: 0' in text and 'Без явного направления: 2' in text


@pytest.mark.parametrize('project', ['кондитерская', 'автосервис', 'capital lab', 'джарвис'])
def test_generated_next_command_round_trips_for_every_project(project):
    import re
    intent = parse('Все задачи по '+project)
    items = {'test:'+str(n): item(n) for n in range(7)}
    assigned = {rid: {'project_id': intent['project_id']} for rid in items}
    shown = overview(SimpleNamespace(owner=OWNER), items, assigned, intent)
    next_intent = parse(re.search(r'Дальше: «(.+)»', shown)[1])
    assert next_intent == {**intent, 'page': 2}


@pytest.mark.parametrize('symbol', ['я', '😀', '"', '\\'])
def test_all_pages_cover_large_inventory_once_and_obey_wire_budget(symbol):
    bridge = SimpleNamespace(owner=OWNER)
    items = {'test:'+str(n): item(n, title='Автосервис · CRM — '+str(n)+symbol*450) for n in range(37)}
    assigned = {rid: {'project_id': 'lnauto'} for rid in items}
    before = deepcopy(items)
    ids = []
    for page in range(1, 9):
        command = f'Задачи по автосервису: CRM страница {page}'
        text = overview(bridge, items, assigned, parse(command))
        import re
        ids += re.findall(r'Полностью: /request ([0-9]+)', text)
        assert len(canonical({'chat_id': OWNER, 'text': text}).encode()) <= 7900
        assert len(text) <= 4096
        if page < 8:
            next_command = re.search(r'Дальше: «(.+)»', text)[1]
            assert parse(next_command)['page'] == page + 1
    assert ids == [str(n) for n in range(37)] and items == before
    assert 'Такой страницы нет' in overview(bridge, items, assigned, parse('Все задачи по автосервису страница 9'))


def test_integration_filtered_pages_replay_and_no_mutation(personal, store):
    bridge, _ = personal
    for n in range(1, 8):
        response(bridge, message(n, f'Задача: Автосервис · CRM — Синтетический пункт {n}'))
    response(bridge, message(8, 'Задача: Автосервис · Маркетинг — Другой пункт'))
    response(bridge, message(9, 'Задача: Ваниль и Сахар · CRM — Чужой проект'))
    response(bridge, message(10, 'Задача: Автосервис · CRM — Архив'))
    response(bridge, message(11, '/archive_request 10'))
    response(bridge, message(12, 'Готово №7'))
    before = authority(store)
    with store.transaction() as tx:
        saved = records(bridge, tx)
    update = message(20, 'Задачи по автосервису: CRM страница 2')
    shown = response(bridge, update)
    assert 'Всего: 6' in shown and 'Синтетический пункт 6' in shown
    assert all(t not in shown for t in ['Другой пункт', 'Чужой проект', 'Архив', 'пункт 7'])
    assert response(TelegramBridge(store, bridge.client, OWNER), update) == shown
    assert authority(store) == before
    with store.transaction() as tx:
        assert records(bridge, tx) == saved


@pytest.mark.parametrize('state', ['halted', 'recovery'])
def test_integration_read_only_under_stop(personal, store, state):
    bridge, _ = personal
    response(bridge, message(1, 'Задача: Автосервис · CRM — На паузе'))
    with store.transaction() as tx:
        setattr(tx.get(Control, 1), state, True)
    before = authority(store)
    assert 'CRM: 1' in response(bridge, message(2, 'Направления по автосервису'))
    assert authority(store) == before


def test_integration_owner_profile_isolation(personal, store):
    bridge, _ = personal
    response(bridge, message(1, 'Задача: Автосервис · CRM — Закрытый пункт'))
    from command_center.personal_departments import render
    with store.transaction() as tx:
        assert 'Закрытый пункт' not in render(TelegramBridge(store, bridge.client, OWNER+1), tx,
                                              parse('Все задачи по автосервису'))
    with pytest.raises(Denied):
        bridge.receive(message(2, 'Все задачи по автосервису', owner=OWNER+1, chat=OWNER+1))
