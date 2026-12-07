"""Finite diagnostics through public MockTransport only; no real token/provider."""
import json

import httpx
import pytest
from sqlalchemy.exc import OperationalError

from command_center.store import Denied, digest
from command_center.telegram_send_failure import describe
from command_center.telegram_service import read_outage
from command_center.telegram_transport import ConfiguredTelegramHTTP, TelegramConnection, TelegramHTTPError

PRIVATE = 'PRIVATE_FIXTURE_URL_TEXT_OR_CREDENTIAL_MUST_NOT_LEAK'
OWNER, BOT = 1234567, 123456789


def configured_mock(monkeypatch, handler):
    import command_center.telegram_transport as transport
    config = TelegramConnection(mode='http_mock', owner_id=OWNER, bot_id=BOT,
        source_revision='a' * 40, token_file='/public-fixture-token')
    monkeypatch.setattr(transport, 'connection', lambda _: config)
    monkeypatch.setattr(ConfiguredTelegramHTTP, '_read_token', lambda _: str(BOT) + ':' + 'P' * 35)
    return ConfiguredTelegramHTTP('/public-fixture-config', digest(config.model_dump()), 'a' * 40,
                                  transport=httpx.MockTransport(handler))


@pytest.mark.parametrize('status', [302, 400, 401, 403, 404, 409, 413, 429, 500, 502, 503, 504, 599])
def test_http_status_is_finite_and_never_contains_provider_body(monkeypatch, status):
    calls = []

    def handle(request):
        calls.append(request)
        return httpx.Response(status, json={'ok': False, 'description': PRIVATE,
            'parameters': {'retry_after': 5}}, headers={'Location': 'https://invalid.example/' + PRIVATE})

    client = configured_mock(monkeypatch, handle)
    try:
        with pytest.raises(TelegramHTTPError) as caught:
            client.call('sendMessage', {'chat_id': OWNER, 'text': 'Public fixture answer'})
        result = describe(caught.value, 'request')
        assert result['http_status'] == status and result['code'] == 'telegram_http_' + str(status)
        assert result['kind'] == 'http_status' and result['phase'] == 'http'
        assert result['retry_after'] == (5 if status == 429 else 0)
        assert PRIVATE not in json.dumps(result) and len(calls) == 1
    finally:
        client.close()


@pytest.mark.parametrize('kind,expected,code', [
    ('timeout', 'timeout', 'telegram_transport_unavailable'),
    ('connection', 'connection', 'telegram_transport_unavailable'),
    ('json', 'response_format', 'telegram_network_or_response_uncertain'),
    ('envelope', 'response_format', 'telegram_response_invalid'),
    ('size', 'response_size', 'telegram_response_too_large'),
    ('unexpected', 'unexpected', 'telegram_network_or_response_uncertain')])
def test_transport_diagnostics_keep_existing_errors_and_read_recovery(monkeypatch, kind, expected, code):
    calls = []

    def handle(request):
        calls.append(request)
        if kind == 'timeout':
            raise httpx.ReadTimeout(PRIVATE, request=request)
        if kind == 'connection':
            raise httpx.ConnectError(PRIVATE, request=request)
        if kind == 'json':
            return httpx.Response(200, content=PRIVATE.encode())
        if kind == 'envelope':
            return httpx.Response(200, json={'ok': False, 'description': PRIVATE})
        if kind == 'size':
            return httpx.Response(200, content=PRIVATE.encode() * 2000)
        raise RuntimeError(PRIVATE)

    client = configured_mock(monkeypatch, handle)
    try:
        with pytest.raises(TelegramHTTPError) as caught:
            client.call('getUpdates', {'offset': 0, 'limit': 20, 'timeout': 0,
                                       'allowed_updates': ['message', 'callback_query']})
        result = describe(caught.value, 'request')
        assert str(caught.value) == code and result['code'] == code and result['kind'] == expected
        assert read_outage(caught.value, {'getUpdates'}) is (kind in {'timeout', 'connection'})
        assert PRIVATE not in str(caught.value) + json.dumps(result) and len(calls) == 1
    finally:
        client.close()


@pytest.mark.parametrize('after', [False, True])
def test_guard_keeps_original_denied_type_and_marks_before_or_after_http(monkeypatch, after):
    calls, guards = [], []

    def handle(request):
        calls.append(request)
        return httpx.Response(200, json={'ok': True, 'result': {'message_id': 1, 'chat': {'id': OWNER}}})

    def guard():
        guards.append(True)
        if len(guards) == (2 if after else 1):
            raise Denied('telegram_leadership_lost') from RuntimeError(PRIVATE)

    client = configured_mock(monkeypatch, handle)
    client.runtime_guard = guard
    try:
        with pytest.raises(Denied, match='^telegram_leadership_lost$') as caught:
            client.call('sendMessage', {'chat_id': OWNER, 'text': 'Public fixture answer'})
        result = describe(caught.value, 'request')
        assert result['kind'] == 'denied' and result['phase'] == ('after_response' if after else 'before_http')
        assert result['code'] == 'telegram_leadership_lost' and PRIVATE not in json.dumps(result)
        assert len(calls) == int(after)
    finally:
        client.close()


class HostileError(Exception):
    def __str__(self):
        raise AssertionError('Diagnostics must not format arbitrary exceptions')


@pytest.mark.parametrize('error', [HostileError(), RuntimeError(PRIVATE),
    TelegramHTTPError(PRIVATE), Denied(PRIVATE), TelegramHTTPError(['bad']),
    TelegramHTTPError('telegram_http_502/' + PRIVATE)])
def test_unknown_exception_and_metadata_never_leak_or_invoke_str(error):
    result = describe(error, 'request')
    assert result['code'] == 'unclassified' and result['http_status'] is None
    assert PRIVATE not in json.dumps(result)


def test_malformed_optional_metadata_is_not_persisted():
    error = TelegramHTTPError('telegram_transport_unavailable', PRIVATE, True, failure_kind=PRIVATE)
    error.failure_kind = [PRIVATE]
    result = describe(error, 'request')
    assert result['kind'] == 'unknown' and result['retryable'] is False and result['retry_after'] == 0
    denied = Denied('telegram_leadership_lost')
    denied.telegram_failure_phase = [PRIVATE]
    assert describe(denied, 'request')['phase'] == 'unknown'
    assert PRIVATE not in json.dumps(result)


def test_receipt_failure_is_finite_even_with_hostile_exception():
    result = describe(HostileError(), 'receipt')
    assert result['phase'] == 'receipt' and result['kind'] == 'receipt'
    assert result['code'] == 'telegram_message_receipt_invalid' and result['http_status'] is None


@pytest.mark.parametrize('after', [False, True])
def test_database_guard_failure_is_classified_without_sql_or_changed_error_semantics(monkeypatch, after):
    calls, guards = [], []

    def handle(request):
        calls.append(True)
        return httpx.Response(200, json={'ok': True, 'result': {'message_id': 1, 'chat': {'id': OWNER}}})

    def guard():
        guards.append(True)
        if len(guards) == (2 if after else 1):
            raise OperationalError('select ' + PRIVATE, {'secret': PRIVATE}, RuntimeError(PRIVATE))

    client = configured_mock(monkeypatch, handle)
    client.runtime_guard = guard
    try:
        with pytest.raises(TelegramHTTPError if after else OperationalError) as caught:
            client.call('sendMessage', {'chat_id': OWNER, 'text': 'Public fixture answer'})
        result = describe(caught.value, 'request')
        assert result['kind'] == 'database' and result['phase'] == ('after_response' if after else 'before_http')
        assert PRIVATE not in json.dumps(result) and len(calls) == int(after)
        if after:
            assert str(caught.value) == 'telegram_network_or_response_uncertain'
    finally:
        client.close()


def test_unwritable_diagnostic_attribute_and_hostile_property_cannot_replace_guard_failure(monkeypatch):
    class GuardFailure(HostileError):
        @property
        def telegram_failure_phase(self):
            raise RuntimeError(PRIVATE)

    calls = []
    client = configured_mock(monkeypatch, lambda request: calls.append(request))
    client.runtime_guard = lambda: (_ for _ in ()).throw(GuardFailure())
    try:
        with pytest.raises(GuardFailure) as caught:
            client.call('sendMessage', {'chat_id': OWNER, 'text': 'Public fixture answer'})
        assert describe(caught.value, 'request')['code'] == 'unclassified' and calls == []
    finally:
        client.close()
