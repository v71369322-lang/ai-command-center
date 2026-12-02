"""Complete, wire-bounded recall and owner-bound continuation over existing intake."""
import re
from copy import deepcopy
from types import SimpleNamespace

import pytest

from command_center.models import Control, TelegramInbox
from command_center.personal_inbox import parse, records
from command_center.personal_memory import overview, render, search
from command_center.store import canonical
from command_center.telegram_bridge import TelegramBridge
from test_personal_inbox import personal as personal
from test_telegram_bridge import OWNER, message
from test_telegram_task_status import authority, response


@pytest.mark.parametrize('prefix,project', [('Найди в памяти', 'all'),
                                         ('Найди в памяти по автосервису', 'lnauto'),
                                         ('Найди в памяти без проекта', None)])
def test_query_continuations_keep_filter_and_words(prefix, project):
    assert parse(prefix + ': каталог; страница 2') == {
        'action': 'memory_search', 'query': 'каталог', 'project_id': project, 'page': 2}


@pytest.mark.parametrize('page', ['0', '1001', '99999', '-1', 'abc'])
def test_invalid_page_not_treated_as_query_words(page):
    assert parse('Найди в памяти: каталог; страница ' + page) == {'action': 'invalid_memory_search'}


def test_reference_command_roundtrip_and_bounds():
    assert parse('Память №123: страница 1000') == {'action': 'memory_page', 'number': '123', 'page': 1000}
    assert parse('Память №123: страница 0') == {'action': 'invalid_memory_search'}
    assert parse('Память №123: страница 1001') == {'action': 'invalid_memory_search'}


@pytest.mark.parametrize('symbol', ['я', '😀', '"', '\\'])
@pytest.mark.parametrize('category', ['note', 'reminder'])
def test_all_long_records_exactly_once_and_complete(symbol, category):
    items = {'test:' + str(n): {'id': 'test:' + str(n), 'title': 'каталог ' + symbol * 492,
             'category': category, 'status': 'active',
             'due_at': '2026-12-03T11:00:00+03:00' if category == 'reminder' else None} for n in range(23)}
    before = deepcopy(items)
    intent = {'action': 'memory_search', 'query': 'каталог', 'project_id': 'all'}
    expected = [x['id'].rsplit(':', 1)[-1] for x in search(items, 'каталог', {})]
    numbers, page = [], 1
    while True:
        text = overview(SimpleNamespace(owner=9223372036854775807), items, {},
                        {**intent, 'page': page}, '9999999999999999')
        shown = re.findall(r'Исходная запись: /request ([0-9]+)', text)
        assert shown and len(shown) <= 5
        assert len(text) <= 4096
        assert len(canonical({'chat_id': 9223372036854775807, 'text': text}).encode()) <= 7900
        for number in shown:
            assert items['test:' + number]['title'] in text
            assert (items['test:' + number]['due_at'] in text) if category == 'reminder' else True
        numbers.extend(shown)
        nxt = re.search(r'Дальше: «(.+)»', text)
        if not nxt:
            break
        parsed = parse(nxt[1])
        assert parsed == {'action': 'memory_page', 'number': '9999999999999999', 'page': page + 1}
        page += 1
        assert page <= 23
    assert numbers == expected and items == before


def test_missing_page_and_no_matches_explain_recovery():
    intent = {'query': 'каталог', 'project_id': 'all', 'page': 1000}
    text = overview(SimpleNamespace(owner=OWNER), {}, {}, intent, '123')
    assert 'Такой страницы нет' in text and 'Память №123: страница 1' in text
    assert 'Совпадений нет' in overview(SimpleNamespace(owner=OWNER), {}, {}, {**intent, 'page': 1})


def test_integration_continuation_restart_replay_and_originals_unchanged(personal, store):
    bridge, _ = personal
    before = authority(store)
    for n in range(1, 8):
        response(bridge, message(n, 'Заметка: Тестовый каталог ' + str(n)))
    with store.transaction() as tx:
        original = records(bridge, tx)
    first = response(bridge, message(8, '  Найди  в памяти: каталог?!  '))
    assert 'Память №8: страница 2' in first
    update = message(9, 'Память №8: страница 2')
    second = response(bridge, update)
    assert '/request 2' in second and '/request 1' in second and '/request 7' not in second
    assert response(TelegramBridge(store, bridge.client, OWNER), update) == second
    with store.transaction() as tx:
        assert records(bridge, tx) == original
    assert authority(store) == before


@pytest.mark.parametrize('field', ['halted', 'recovery'])
def test_integration_page_available_during_stop(personal, store, field):
    bridge, _ = personal
    response(bridge, message(1, 'Заметка: Тестовый каталог'))
    response(bridge, message(2, 'Найди в памяти: каталог'))
    with store.transaction() as tx:
        setattr(tx.get(Control, 1), field, True)
    before = authority(store)
    assert '/request 1' in response(bridge, message(3, 'Память №2: страница 1'))
    assert authority(store) == before


def test_integration_reference_is_owner_bound_nonrecursive_and_fingerprint_checked(personal, store):
    bridge, _ = personal
    response(bridge, message(1, 'Заметка: Тестовый каталог'))
    response(bridge, message(2, 'Найди в памяти: каталог'))
    response(bridge, message(3, 'Память №2: страница 1'))
    assert 'Нужен номер исходного поиска' in response(bridge, message(4, 'Память №3: страница 1'))
    assert 'Исходный поиск недоступен' in response(bridge, message(5, 'Память №1: страница 1'))
    with store.transaction() as tx:
        other = TelegramBridge(store, bridge.client, OWNER + 1)
        assert 'недоступен' in render(other, tx, {'action': 'memory_page', 'number': '2', 'page': 1})
        tx.get(TelegramInbox, bridge.profile + ':2').fingerprint = 'f' * 64
    assert 'недоступен' in response(bridge, message(6, 'Память №2: страница 1'))
    from command_center.store import digest
    with store.transaction() as tx:
        row = tx.get(TelegramInbox, bridge.profile + ':2')
        row.intent = {**row.intent, 'text': 'Найди в памяти: другой запрос'}
        row.fingerprint = digest(row.intent)
    assert 'недоступен' in response(bridge, message(7, 'Память №2: страница 1'))


def test_integration_page_reuses_current_project_and_archive_state(personal, store):
    bridge, _ = personal
    response(bridge, message(1, 'Заметка: Каталог автосервиса'))
    response(bridge, message(2, 'Найди в памяти по автосервису: каталог'))
    assert '/request 1' in response(bridge, message(3, 'Память №2: страница 1'))
    response(bridge, message(4, 'Раздел №1: кондитерская'))
    assert 'Совпадений нет' in response(bridge, message(5, 'Память №2: страница 1'))
    response(bridge, message(6, '/archive_request 1'))
    assert 'Совпадений нет' in response(bridge, message(7, 'Найди в памяти: каталог; страница 1'))


def test_integration_confirmed_voice_search_continues_from_accepted_text(personal, store):
    from command_center.telegram_voice_requests import transcription_contract
    from command_center.telegram_voice_transcripts import propose
    from test_telegram_voice_requests import transcript_callback, voice
    bridge, fake = personal
    response(bridge, message(1, 'Заметка: Синтетический каталог'))
    original = bridge.receive(voice(uid=2))
    request = transcription_contract({'kind': 'voice_request'}, 'a' * 64)
    proposal = propose(bridge, original['inbox_id'], {'audio_sha256': 'a' * 64,
        'language': 'ru', 'text': 'Найди в памяти: каталог', 'duration_seconds': 20.5}, request)
    assert 'недоступен' in response(bridge, message(3, 'Память №2: страница 1'))
    callback = transcript_callback(bridge, fake, proposal['proposal_id'], uid=4)
    first = response(bridge, callback)
    assert '/request 1' in first
    before = authority(store)
    assert '/request 1' in response(bridge, message(5, 'Память №4: страница 1'))
    assert authority(store) == before
