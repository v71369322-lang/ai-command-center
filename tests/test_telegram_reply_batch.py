"""Delivery eligibility only: real normalizer, no DB, model or network calls."""
from types import SimpleNamespace

import httpx
import pytest

from command_center.telegram_bridge import MockTelegramHTTP, TelegramBridge


def message(uid, text):
    return {'update_id': uid, 'message': {'message_id': uid + 100,
        'from': {'id': 1234567, 'is_bot': False},
        'chat': {'id': 1234567, 'type': 'private'}, 'text': text}}


@pytest.fixture
def bridge(monkeypatch):
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '1')
    settings = SimpleNamespace(source_revision='a' * 40, identities={}, redis_password='',
                               database_url=SimpleNamespace(password='fixture-secret'))
    client = MockTelegramHTTP(httpx.MockTransport(lambda _: pytest.fail('no HTTP expected')))
    yield TelegramBridge(SimpleNamespace(settings=settings), client, 1234567)
    client.close()


def test_personal_text_and_calendar_reads_allow_early_replies(bridge):
    values = ['Заметка: публичный тест', 'Задача: проверить коробку', 'Обзор дня',
              'Найди в памяти коробку', 'Предпросмотр утреннего брифинга']
    assert bridge.personal_reply_batch([message(i, v) for i, v in enumerate(values, 1)], 1)


@pytest.mark.parametrize('value', ['/stop', '/resume', '/calendar', '/demo test', '/requests',
                                  '/archive_request 123', 'fixture-secret', ''])
def test_late_control_unknown_or_invalid_text_prevents_early_send(bridge, value):
    assert not bridge.personal_reply_batch([message(1, 'Заметка: публичный тест'), message(2, value)], 1)


@pytest.mark.parametrize('case', ['sender', 'group', 'forward', 'callback', 'out_of_order', 'before_offset'])
def test_entire_batch_is_authenticated_and_order_checked_before_release(bridge, case):
    first, last = message(2, 'Заметка: первое'), message(3, 'Заметка: второе')
    if case == 'sender':
        last['message']['from']['id'] += 1
    elif case == 'group':
        last['message']['chat']['type'] = 'group'
    elif case == 'forward':
        last['message']['forward_origin'] = {'type': 'hidden_user'}
    elif case == 'callback':
        last['callback_query'] = {}
    elif case == 'out_of_order':
        last['update_id'] = 1
    else:
        first['update_id'] = 1
    assert not bridge.personal_reply_batch([first, last], 2)


def test_legacy_developer_mode_and_empty_batch_keep_existing_order(bridge, monkeypatch):
    assert not bridge.personal_reply_batch([], 0)
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '0')
    assert not bridge.personal_reply_batch([message(1, 'Заметка: публичный тест')], 0)
