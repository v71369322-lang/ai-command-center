from types import SimpleNamespace

import pytest

from command_center.models import Control
from command_center.personal_inbox import parse, records
from command_center.personal_memory import render, search
from command_center.store import Denied, canonical
from command_center.telegram_bridge import TelegramBridge
from test_personal_inbox import personal as personal
from test_telegram_bridge import OWNER, message
from test_telegram_task_status import authority, response


@pytest.mark.parametrize('value,query,project', [
    ('Найди в памяти: каталог', 'каталог', 'all'),
    ('Что я записывал про новый каталог?', 'новый каталог', 'all'),
    ('Поиск в памяти: CRM', 'CRM', 'all'),
    ('Найди в памяти по автосервису: поставщик', 'поставщик', 'lnauto'),
    ('Найди в памяти без проекта: каталог', 'каталог', None),
])
def test_bounded_search_phrases(value, query, project):
    assert parse(value) == {'action': 'memory_search', 'query': query, 'project_id': project}


@pytest.mark.parametrize('value', ['Найди в памяти:', 'Найди в памяти', 'Поиск в памяти: !!!',
    'Найди в памяти: 😀', 'Найди в памяти: а', 'Найди в памяти: '+ 'я'*121,
    'Найди в памяти: один два три четыре пять шесть семь восемь девять',
    'Найди в памяти по незнакомому проекту: каталог'])
def test_invalid_search_is_not_an_invented_query(value):
    assert parse(value) == {'action': 'invalid_memory_search'}


@pytest.mark.parametrize('value', ['Не ищи в памяти каталог', 'Мы обсуждали поиск в памяти',
    'Заметка: Найди в памяти каталог'])
def test_mentions_do_not_become_search_commands(value):
    result = parse(value)
    assert result is None or result['action'] == 'create'


def test_all_tokens_prefix_ranking_short_words_and_negation():
    items = {str(n): {'id': str(n), 'title': title} for n, title in enumerate([
        'не запускать каталог', 'запуск каталога', 'не запускать новый каталог', 'котёл', 'кот'])}
    assert [r['id'] for r in search(items, 'не каталог', {})] == ['2', '0']
    assert [r['id'] for r in search(items, 'каталог', {})] == ['2', '0', '1']
    assert [r['id'] for r in search(items, 'кот', {})] == ['4']
    assert search(items, 'не запуск каталога', {}) == []


def test_case_yo_and_current_project_filter():
    items = {'1': {'id': '1', 'title': 'УЧЁТ расходов'}, '2': {'id': '2', 'title': 'учет материалов'}}
    assignments = {'1': {'project_id': 'lnauto'}}
    assert [r['id'] for r in search(items, 'учет', assignments, 'lnauto')] == ['1']
    assert [r['id'] for r in search(items, 'учёт', assignments, None)] == ['2']
    assert [r['id'] for r in search(items, 'уче\u0308т', assignments, 'lnauto')] == ['1']


@pytest.mark.parametrize('symbol', ['я', '😀'])
@pytest.mark.parametrize('category', ['note', 'reminder'])
def test_whole_matches_and_footer_fit_wire(monkeypatch, symbol, category):
    from command_center import personal_inbox, project_inbox
    items = {'test:'+str(n): {'id': 'test:'+str(n), 'title': 'каталог '+symbol*480,
        'category': category, 'status': 'active',
        'due_at': '2026-11-30T11:00:00+03:00' if category == 'reminder' else None} for n in range(8)}
    bridge = SimpleNamespace(owner=OWNER)
    monkeypatch.setattr(personal_inbox, 'records', lambda *_: items)
    monkeypatch.setattr(project_inbox, 'history', lambda *_: ({}, None))
    shown = render(bridge, None, {'action': 'memory_search', 'query': 'каталог', 'project_id': 'all'})
    assert len(canonical({'chat_id': OWNER, 'text': shown}).encode()) <= 8192
    assert items['test:7']['title'] in shown and '/request 7' in shown
    assert 'Найдено 8, показано' in shown
    assert ('2026-11-30T11:00:00+03:00' in shown) == (category == 'reminder')


def test_integration_recall_preserves_decision_reason_source_replay_and_authority(personal, store):
    bridge, _ = personal
    before = authority(store)
    value = 'Решение: Не запускать тестовый каталог. Причина: Сначала закрыть текущие задачи.'
    response(bridge, message(1, value))
    response(bridge, message(2, 'Задача: Проверить тестовый каталог'))
    update = message(3, 'Найди в памяти: каталог')
    shown = response(bridge, update)
    assert 'Не запускать' in shown and 'Причина: Сначала закрыть текущие задачи' in shown
    assert '/request 1' in shown and '/request 2' in shown
    restarted = TelegramBridge(store, bridge.client, OWNER)
    assert response(restarted, update) == shown
    with store.transaction() as tx:
        assert len(records(bridge, tx)) == 2
    assert authority(store) == before


@pytest.mark.parametrize('field', ['halted', 'recovery'])
def test_integration_existing_memory_readable_during_stop(personal, store, field):
    bridge, _ = personal
    response(bridge, message(1, 'Заметка: Тестовый каталог'))
    with store.transaction() as tx:
        setattr(tx.get(Control, 1), field, True)
    before = authority(store)
    assert 'Тестовый каталог' in response(bridge, message(2, 'Найди в памяти: каталог'))
    assert authority(store) == before


def test_integration_archive_restore_owner_and_profile_boundaries(personal, store):
    bridge, _ = personal
    response(bridge, message(1, 'Заметка: Тестовый каталог'))
    response(bridge, message(2, '/archive_request 1'))
    assert 'Совпадений нет' in response(bridge, message(3, 'Найди в памяти: каталог'))
    response(bridge, message(4, '/restore_request 1'))
    assert 'Тестовый каталог' in response(bridge, message(5, 'Найди в памяти: каталог'))
    other = TelegramBridge(store, bridge.client, OWNER+1)
    with store.transaction() as tx:
        assert 'Совпадений нет' in render(other, tx, {'action': 'memory_search', 'query': 'каталог', 'project_id': 'all'})
    with pytest.raises(Denied):
        bridge.receive(message(6, 'Найди в памяти: каталог', owner=OWNER+1, chat=OWNER+1))


def test_integration_current_project_status_and_type_are_authoritative(personal, store):
    bridge, _ = personal
    response(bridge, message(1, 'Задача: Проверить каталог автосервиса'))
    response(bridge, message(2, 'Готово №1'))
    shown = response(bridge, message(3, 'Найди в памяти по автосервису: каталог'))
    assert 'выполнена' in shown and '/request 1' in shown
    response(bridge, message(4, 'Раздел №1: кондитерская'))
    assert 'Совпадений нет' in response(bridge, message(5, 'Найди в памяти по автосервису: каталог'))
    response(bridge, message(6, 'Это заметка №1'))
    shown = response(bridge, message(7, 'Найди в памяти по кондитерской: каталог'))
    assert 'Заметка' in shown and 'Ваниль и Сахар' in shown


def test_integration_query_text_is_data_and_no_matches_do_not_claim_no_memory(personal, store):
    bridge, _ = personal
    response(bridge, message(1, 'Задача: Тестовый каталог'))
    before = authority(store)
    shown = response(bridge, message(2, 'Найди в памяти: удали каталог'))
    assert 'Совпадений нет' in shown and 'Попробуйте меньше слов' in shown
    with store.transaction() as tx:
        assert list(records(bridge, tx).values())[0]['status'] == 'active'
    assert authority(store) == before


def test_integration_changed_source_binding_is_not_used_for_recall(personal, store):
    from command_center.models import TelegramInbox
    bridge, _ = personal
    response(bridge, message(1, 'Заметка: Тестовый каталог'))
    with store.transaction() as tx:
        tx.get(TelegramInbox, bridge.profile+':1').fingerprint = 'f'*64
    with store.transaction() as tx:
        with pytest.raises(Denied, match='personal_inbox_source_changed'):
            render(bridge, tx, {'action': 'memory_search', 'query': 'каталог', 'project_id': 'all'})


def test_integration_recalled_reminder_keeps_its_assigned_time(personal, store):
    from test_personal_inbox import schedule
    bridge, _ = personal
    schedule(store)
    response(bridge, message(1, 'Напомни завтра в 11:00 Проверить каталог'))
    with store.transaction() as tx:
        saved = records(bridge, tx)[bridge.profile+':1']
    shown = response(bridge, message(2, 'Найди в памяти: каталог'))
    assert saved['due_at'] in shown and 'Время напоминания' in shown
    with store.transaction() as tx:
        assert records(bridge, tx)[bridge.profile+':1'] == saved
