"""Deterministic poll scheduling only; real authority/DB tests live in the PG suite."""
from collections import deque
from contextlib import contextmanager
from datetime import datetime, timezone
from types import SimpleNamespace

import httpx
import pytest

from command_center.store import Denied
from command_center.telegram_bridge import MockTelegramHTTP, TelegramBridge
from test_telegram_reply_batch import message


@pytest.fixture
def poller(monkeypatch):
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '1')
    state = SimpleNamespace(voice_hint=True, work=True, replies=deque(), updates=[], events=[],
                            guard_lost=False, peek_count=0, clock=0)
    client = MockTelegramHTTP(httpx.MockTransport(lambda _: pytest.fail('no network expected')))
    settings = SimpleNamespace(source_revision='a' * 40, identities={}, redis_password='',
                               database_url=SimpleNamespace(password='public-fixture'))
    session = SimpleNamespace(execute=lambda _: SimpleNamespace(scalars=lambda: SimpleNamespace(all=lambda: [])))

    def scalar(_):
        state.peek_count += 1
        return bool(state.replies) if state.peek_count % 2 == 1 else state.voice_hint

    session.scalar = scalar

    @contextmanager
    def transaction():
        yield session

    store = SimpleNamespace(settings=settings, transaction=transaction,
                            check_audit=lambda _: state.events.append('audit'),
                            now=lambda _: datetime(2026, 12, 5, tzinfo=timezone.utc))
    bridge = TelegramBridge(store, client, 1234567)

    def guard():
        if state.guard_lost:
            raise Denied('fixture_leadership_lost')

    def read(method, body):
        assert method == 'getUpdates'
        state.events.append(('poll', body['timeout']))
        return state.updates

    def collect(_):
        state.events.append('voice')
        if state.work:
            state.work = False
            state.replies.append('voice-answer')
            return True

    def deliver():
        guard()
        if state.replies:
            value = state.replies.popleft()
            state.events.append(('send', value, state.clock))
            return {'state': 'SENT'}

    def background():
        state.events.append('background')
        state.clock += 100  # no real sleep: prove the ready answer does not wait here

    monkeypatch.setattr(bridge, 'guard', guard)
    monkeypatch.setattr(bridge, 'recovery_hints', lambda: (False, False))
    monkeypatch.setattr(bridge, 'recover', lambda: None)
    monkeypatch.setattr(bridge, 'resume_pending', lambda: None)
    monkeypatch.setattr(bridge, 'receive', lambda update: state.events.append(('receive', update['update_id'])))
    monkeypatch.setattr(bridge, 'deliver_one', deliver)
    monkeypatch.setattr(bridge, 'collect_results', background)
    monkeypatch.setattr(client, 'call', read)
    monkeypatch.setattr('command_center.voice_read_queries.collect', collect)
    yield bridge, state
    client.close()


def test_ready_voice_never_waits_for_long_poll_or_background_collection(poller):
    bridge, state = poller
    bridge.poll_once(timeout=20)
    assert ('poll', 0) in state.events
    assert state.events.index('audit') < state.events.index(('poll', 0))
    assert state.events.index(('send', 'voice-answer', 0)) < state.events.index('background')


def test_voice_queued_during_poll_is_also_sent_before_background(poller):
    bridge, state = poller
    state.voice_hint = False
    bridge.poll_once(timeout=20)
    assert ('poll', 20) in state.events
    assert ('send', 'voice-answer', 0) in state.events


def test_existing_reply_does_not_wait_for_a_slow_voice_calendar_read(poller, monkeypatch):
    from command_center.voice_read_queries import collect
    bridge, state = poller
    state.replies.append('existing-reply')

    def slow_voice(bridge):
        state.clock += 100
        return collect(bridge)

    monkeypatch.setattr('command_center.voice_read_queries.collect', slow_voice)
    bridge.poll_once(timeout=20)
    assert ('send', 'existing-reply', 0) in state.events
    assert ('send', 'voice-answer', 100) in state.events


def test_every_fetched_control_runs_before_voice_dispatch(poller):
    bridge, state = poller
    state.updates = [message(1, '/help'), message(2, '/stop')]
    bridge.poll_once(timeout=20)
    assert state.events.index(('receive', 2)) < state.events.index('voice')
    assert state.events.index('voice') < state.events.index(('send', 'voice-answer', 0))


def test_guard_loss_after_poll_prevents_voice_collection_and_sending(poller, monkeypatch):
    bridge, state = poller
    state.updates = [message(1, '/stop')]
    monkeypatch.setattr(bridge, 'receive', lambda _: setattr(state, 'guard_lost', True))
    with pytest.raises(Denied, match='leadership_lost'):
        bridge.poll_once(timeout=20)
    assert 'voice' not in state.events and not any(isinstance(x, tuple) and x[0] == 'send' for x in state.events)


def test_voice_and_background_share_existing_twenty_delivery_budget(poller):
    bridge, state = poller
    state.replies.extend('old-' + str(n) for n in range(20))
    assert len(bridge.poll_once(timeout=20)) == 20
    assert list(state.replies) == ['voice-answer'] and 'background' in state.events
    bridge.poll_once(timeout=20)
    assert sum(isinstance(x, tuple) and x[:2] == ('send', 'voice-answer') for x in state.events) == 1


def test_idle_assistant_keeps_configured_poll_and_legacy_mode_does_not_dispatch_voice(poller, monkeypatch):
    bridge, state = poller
    state.voice_hint = state.work = False
    bridge.poll_once(timeout=20)
    assert ('poll', 20) in state.events and not state.replies
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '0')
    state.events.clear()
    bridge.poll_once(timeout=20)
    assert 'voice' not in state.events and ('poll', 20) in state.events
