"""Pure inventory checks and real-PG owner protocol; no model or provider calls."""
from copy import deepcopy
from types import SimpleNamespace

import pytest
from sqlalchemy import select

from command_center.models import Audit, Control
from command_center.personal_inbox import parse, records
from command_center.personal_workload import overview, render, summarize
from command_center.store import Denied, canonical
from command_center.telegram_bridge import TelegramBridge
from test_personal_inbox import personal as personal
from test_telegram_bridge import OWNER, message
from test_telegram_service import configured as configured
from test_telegram_task_status import authority, response


@pytest.mark.parametrize('value', ['Моя нагрузка', 'Какая у меня нагрузка?', 'Обзор нагрузки!',
    'Нагрузка по проектам.', 'Покажи нагрузку', 'Сколько у меня дел', '  Какая  у меня\nнагрузка? '])
def test_exact_natural_aliases(value):
    assert parse(value) == {'action': 'personal_workload'}


@pytest.mark.parametrize('value', ['Не показывай нагрузку', 'Обзор нагрузки и заверши задачу',
    'Обсудим обзор нагрузки', 'Какая у меня нагрузка и перенеси встречи',
    'Обзор нагрузки по чужому аккаунту'])
def test_mentions_negations_and_mixed_actions_are_not_workload(value):
    assert parse(value) != {'action': 'personal_workload'}


def item(number, state='active', category='task', title=None):
    return {'id': 'test:'+str(number), 'status': state, 'category': category,
            'title': title or 'Пункт '+str(number), 'due_at': None, 'version': 1}


def test_all_open_states_are_separate_and_latest_record_is_counted_once():
    items = {r['id']: r for r in [item(1), item(2, 'deferred'), item(3, 'delegated'),
        item(4, 'waiting'), item(5, 'blocked'), item(6, 'done'),
        item(7, category='idea'), item(8, category='note'), item(9, category='reminder')]}
    assigned = {'test:1': {'project_id': 'vanilla-sugar'}, 'test:2': {'project_id': 'vanilla-sugar'},
                'test:3': {'project_id': 'lnauto'}}
    counts, projects = summarize(items, assigned)
    assert dict(counts) == dict.fromkeys(['active', 'deferred', 'delegated', 'waiting', 'blocked'], 1)
    assert sum(projects['vanilla-sugar'].values()) == 2 and sum(projects[None].values()) == 2
    items['test:1'] = {**items['test:1'], 'version': 2, 'status': 'waiting'}
    counts, projects = summarize(items, assigned)
    assert sum(counts.values()) == 5 and counts['active'] == 0 and counts['waiting'] == 2
    assert sum(sum(c.values()) for c in projects.values()) == 5


def test_invalid_state_cannot_disappear_from_totals():
    with pytest.raises(Denied, match='workload_state_invalid'):
        summarize({'test:1': item(1, 'invented')}, {})


@pytest.mark.parametrize('symbol', ['я', '😀', '"', '\\'])
def test_large_inventory_wire_budget_and_original_titles(symbol):
    projects = ['command-center', 'vanilla-sugar', 'lnauto', 'capital-lab', None]
    items = {'test:'+str(n): item(n, title=str(n)+symbol*490) for n in range(1000)}
    assigned = {rid: {'project_id': projects[n % 5]} for n, rid in enumerate(items)}
    before = deepcopy(items)
    shown = overview(SimpleNamespace(owner=OWNER), items, assigned, {}, '30.11.2026 12:00 · Europe/Moscow')
    assert 'Незавершённых дел: 1000' in shown and 'из 1000 активных' in shown
    assert len(canonical({'chat_id': OWNER, 'text': shown}).encode()) <= 7900
    assert len(shown) <= 4096 and items == before


def test_only_active_tasks_are_suggested_in_owner_priority_order():
    items = {r['id']: r for r in [item(1), item(2), item(3, 'blocked'), item(4, 'delegated')]}
    prefs = {'test:1': {'priority': 'low'}, 'test:2': {'priority': 'high'}, 'test:3': {'priority': 'high'}}
    shown = overview(SimpleNamespace(owner=OWNER), items, {}, prefs, '30.11.2026')
    assert shown.index('Пункт 2') < shown.index('Пункт 1')
    assert 'Пункт 3' not in shown and 'Пункт 4' not in shown
    assert 'заблокированные' in shown and 'делегированных' in shown
    assert 'перегрузка не оценивались' in shown and 'Google и бизнес-системы не запрашивались' in shown


def test_empty_registry_does_not_claim_free_time():
    shown = overview(SimpleNamespace(owner=OWNER), {}, {}, {}, '30.11.2026')
    assert 'Открытых задач в этом реестре нет' in shown
    assert 'не означает отсутствия других обязательств' in shown
    assert 'Активных задач нет' in shown


def test_integration_project_totals_states_priority_replay_and_no_side_effects(personal, store):
    bridge, _ = personal
    for n, title in enumerate(['Первый пункт', 'Второй пункт', 'Третий пункт',
        'Четвёртый пункт', 'Пятый пункт', 'Готовый пункт', 'Архивный пункт'], 1):
        response(bridge, message(n, 'Задача: '+title))
    for n, text in enumerate(['Раздел №1: кондитерская', 'Раздел №2: автосервис',
        'Отложи №2', 'Делегируй №3', 'Ожидание №4', 'Заблокируй №5', 'Готово №6',
        '/archive_request 7', 'Приоритет №1: высокий', 'Идея: Не обязательство',
        'Заметка: Не задача'], 20):
        response(bridge, message(n, text))
    before = authority(store)
    with store.transaction() as tx:
        saved = records(bridge, tx)
    update = message(50, 'Какая у меня нагрузка?')
    shown = response(bridge, update)
    assert 'Незавершённых дел: 5' in shown
    assert 'активно: 1; отложено: 1; делегировано: 1; ожидание: 1; блокировано: 1' in shown
    assert 'Ваниль и Сахар: всего 1' in shown and 'LNAuto: всего 1' in shown
    assert 'Не распределён: всего 3' in shown and 'высокий: Первый пункт' in shown
    assert all(title not in shown for title in ['Готовый пункт', 'Архивный пункт', 'Не обязательство', 'Не задача'])
    restarted = TelegramBridge(store, bridge.client, OWNER)
    assert response(restarted, update) == shown and authority(store) == before
    with store.transaction() as tx:
        assert records(bridge, tx) == saved
        kinds = list(tx.scalars(select(Audit.event['kind'].as_string())))
        assert not any(k in kinds for k in ['telegram_google_agenda_read', 'owner_personal_briefings_changed',
            'personal_inbox_reminder_queued'])


@pytest.mark.parametrize('state', ['halted', 'recovery'])
def test_integration_read_only_report_available_during_stop(personal, store, state):
    bridge, _ = personal
    response(bridge, message(1, 'Задача: Пункт на паузе'))
    with store.transaction() as tx:
        setattr(tx.get(Control, 1), state, True)
    before = authority(store)
    assert 'Пункт на паузе' in response(bridge, message(2, 'Обзор нагрузки'))
    assert authority(store) == before


def test_integration_owner_profile_and_sender_isolation(personal, store):
    bridge, _ = personal
    response(bridge, message(1, 'Задача: Закрытый пункт'))
    other = TelegramBridge(store, bridge.client, OWNER+1)
    with store.transaction() as tx:
        assert 'Закрытый пункт' not in render(other, tx)
    with pytest.raises(Denied):
        bridge.receive(message(2, 'Моя нагрузка', owner=OWNER+1, chat=OWNER+1))


def test_integration_untrusted_priority_history_is_refused(personal, store):
    from command_center.models import TelegramInbox
    from command_center.personal_focus import CHANGED
    bridge, _ = personal
    response(bridge, message(1, 'Задача: Пункт'))
    with store.transaction() as tx:
        source = tx.get(TelegramInbox, bridge.profile+':1')
        store.audit(tx, CHANGED, 'owner', profile=bridge.profile, request_id=source.id,
            request_fingerprint=source.fingerprint, version=2,
            document={'priority': 'high', 'title_hash': 'a'*64}, document_hash='b'*64)
    with store.transaction() as tx:
        with pytest.raises(Denied, match='personal_priority_history_invalid'):
            render(bridge, tx)


def test_integration_workload_through_real_polling_protocol(configured, store, monkeypatch):
    from command_center.telegram_service import TelegramService
    from test_telegram_service import FakeBot, client_for, update
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '1')
    fake = FakeBot()
    fake.updates = [update(1, 'Задача: Публичный тест нагрузки'), update(2, 'Какая у меня нагрузка?')]
    client = client_for(configured, fake)
    before = authority(store)
    try:
        service = TelegramService(store, client, poll_seconds=0)
        service.run(max_cycles=1)
        assert len(fake.sent) == 2 and 'Незавершённых дел: 1' in fake.sent[1]['text']
        assert 'Публичный тест нагрузки' in fake.sent[1]['text']
        service.run(max_cycles=1)
        assert len(fake.sent) == 2 and authority(store) == before
    finally:
        client.close()
