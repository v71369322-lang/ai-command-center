"""Offline policy and real HTTP-protocol tests; no database or live credentials."""

import threading
from contextlib import contextmanager
from datetime import datetime, timezone
import json
from types import SimpleNamespace

import httpx
import pytest

from command_center.store import Denied
from command_center.telegram_service import TelegramService, read_outage, read_retry_delay
from command_center.telegram_transport import ConfiguredTelegramHTTP, TelegramHTTPError


@pytest.mark.parametrize("method", ["getUpdates", "getMe", "getWebhookInfo"])
@pytest.mark.parametrize(
    "code,delay,eligible",
    [
        ("telegram_transport_unavailable", 0, True),
        ("telegram_http_503", 0, True),
        ("telegram_http_429", 30, True),
        ("telegram_http_429", 0, False),
        ("telegram_http_401", 0, False),
        ("telegram_response_invalid", 0, False),
        ("telegram_network_or_response_uncertain", 0, False),
        ("telegram_http_600", 0, False),
    ],
)
def test_only_classified_read_outages_recover(method, code, delay, eligible):
    assert (
        read_outage(
            TelegramHTTPError(code, True, delay, method=method), {"getUpdates", "getMe", "getWebhookInfo"}
        )
        is eligible
    )


@pytest.mark.parametrize("method", [None, "sendMessage", "sendDocument", "answerCallbackQuery"])
def test_writes_and_unscoped_failures_never_enter_read_recovery(method):
    assert not read_outage(
        TelegramHTTPError("telegram_transport_unavailable", True, method=method),
        {"getUpdates", "getMe", "getWebhookInfo"},
    )


@pytest.mark.parametrize("delay", [True, -1, 31, "3", float("inf")])
def test_untrusted_retry_metadata_cannot_expand_wait(delay):
    assert not read_outage(
        TelegramHTTPError("telegram_http_429", True, delay, method="getUpdates"), {"getUpdates"}
    )


def test_backoff_saturates_without_unbounded_exponent():
    assert [read_retry_delay(n, 0) for n in range(1, 9)] == [2, 4, 8, 16, 30, 30, 30, 30]
    assert read_retry_delay(10**9, 0) == 30
    assert read_retry_delay(1, 30) == 30


def protocol_service(monkeypatch, handler):
    # Bypass filesystem binding only in this offline protocol fixture. Real
    # private-file/DB/leadership acceptance lives in the separate PG tests.
    monkeypatch.setenv("F1_ASSISTANT_ONLY", "1")
    client = object.__new__(ConfiguredTelegramHTTP)
    client.owner, client.bot_id, client.mode, client.revision = 1, 2, "http_mock", "a" * 40
    client.approved, client._token = "b" * 64, "PUBLIC_PROTOCOL_FIXTURE"
    client.client = httpx.Client(transport=httpx.MockTransport(handler))
    client.check_enabled = lambda: None
    store = SimpleNamespace(settings=SimpleNamespace(source_revision=client.revision))
    service = TelegramService(store, client, recover_reads=True)
    events, guards, clock = [], [], [0]
    service.guard = lambda: guards.append(clock[0])
    service.event = lambda kind, **details: events.append({"kind": kind, **details})
    monkeypatch.setattr("command_center.telegram_service.time.monotonic", lambda: clock[0])
    stop = threading.Event()
    monkeypatch.setattr(stop, "wait", lambda seconds: clock.__setitem__(0, clock[0] + seconds) or False)
    return service, client, stop, events, guards, clock


@pytest.mark.parametrize("failed_method", ["getMe", "getWebhookInfo"])
def test_startup_survives_more_than_three_read_outages(monkeypatch, failed_method):
    calls = []

    def handler(request):
        method = request.url.path.rsplit("/", 1)[-1]
        calls.append(method)
        if method == failed_method and calls.count(method) <= 5:
            raise httpx.ReadTimeout("URL and token must not escape", request=request)
        result = {"id": 2, "is_bot": True} if method == "getMe" else {"url": ""}
        return httpx.Response(200, json={"ok": True, "result": result})

    service, client, stop, events, guards, clock = protocol_service(monkeypatch, handler)
    try:
        assert service.verify_connection(stop)
        assert calls.count(failed_method) == 6 and all(m in {"getMe", "getWebhookInfo"} for m in calls)
        assert clock[0] == 60 and len(guards) >= 60
        beats = [e for e in events if e["kind"] == "telegram_service_heartbeat"]
        assert len(beats) == 4 and all(e["poll_state"] == "recovering" for e in beats)
        assert all("URL" not in e.get("code", "") for e in events)
    finally:
        client.close()


@pytest.mark.parametrize("interruption", ["stop", "revoked", "leadership"])
def test_cooldown_is_interruptible_and_never_issues_http(monkeypatch, interruption):
    calls = []
    service, client, stop, _, _, _ = protocol_service(monkeypatch, lambda req: calls.append(req))

    def wait(seconds):
        if interruption == "stop":
            stop.set()
            return True

        def denied():
            raise Denied("fixture_" + interruption)

        if interruption == "revoked":
            client.check_enabled = denied
        else:
            service.guard = denied
        return False

    monkeypatch.setattr(stop, "wait", wait)
    error = TelegramHTTPError("telegram_http_503", True, method="getUpdates")
    try:
        if interruption == "stop":
            assert service.wait_read_retry(stop, 9, error)
        else:
            with pytest.raises(Denied, match="fixture_"):
                service.wait_read_retry(stop, 9, error)
        assert calls == []
    finally:
        client.close()


@pytest.mark.parametrize("failure", ["json", "unknown", "auth"])
def test_malformed_or_permanent_transport_result_is_not_recoverable(monkeypatch, failure):
    def handler(request):
        if failure == "json":
            return httpx.Response(200, content=b"not JSON")
        if failure == "unknown":
            raise RuntimeError("unclassified internal error")
        return httpx.Response(401)

    service, client, _, _, _, _ = protocol_service(monkeypatch, handler)
    try:
        with pytest.raises(TelegramHTTPError) as caught:
            client.call("getMe", {})
        assert not read_outage(caught.value, {"getMe"})
    finally:
        client.close()


def test_recovery_is_not_enabled_outside_assistant_cli_policy(monkeypatch):
    service, client, _, _, _, _ = protocol_service(monkeypatch, lambda req: None)
    monkeypatch.setenv("F1_ASSISTANT_ONLY", "0")
    try:
        with pytest.raises(ValueError, match="requires_assistant_mode"):
            TelegramService(service.store, client, recover_reads=True)
        assert TelegramService(service.store, client).recover_reads is False
    finally:
        client.close()


@pytest.mark.parametrize(
    "state,expected",
    [("recovering", "degraded"), ("ready", "polling"), (None, "polling"), ("unknown", "waiting")],
)
def test_fresh_outage_heartbeat_is_not_reported_as_connected(state, expected):
    from command_center.telegram_health import status

    now = datetime.now(timezone.utc)
    event = {
        "kind": "telegram_service_heartbeat",
        "time": now.isoformat(),
        "connection_digest": "b" * 64,
        "bot_id": 2,
    }
    if state is not None:
        event["poll_state"] = state
    session = SimpleNamespace(
        execute=lambda _: SimpleNamespace(scalar_one_or_none=lambda: SimpleNamespace(event=event))
    )

    @contextmanager
    def transaction():
        yield session

    store = SimpleNamespace(
        transaction=transaction,
        check_audit=lambda _: None,
        now=lambda _: now,
        settings=SimpleNamespace(source_revision="a" * 40),
    )
    result = status(
        store, json.dumps({"mode": "live", "owner_id": 1, "bot_id": 2, "connection_digest": "b" * 64})
    )
    assert result["status"] == expected and result["live_connected"] is (expected == "polling")
