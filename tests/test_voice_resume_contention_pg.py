"""Real locks released between a voice attempt and owner-card heartbeat admission."""
from concurrent.futures import ThreadPoolExecutor
from threading import Event

import pytest
from sqlalchemy import select, text, func

from command_center.models import Audit
from command_center.voice_worker import heartbeat, process_or_pause
from test_telegram_control import bridge as bridge, issued, count
from test_telegram_control import configured as configured
from test_telegram_control import CONSUMED
from test_voice_worker import worker, Download


def test_released_admission_timeout_does_not_invalidate_real_owner_card(bridge, store, monkeypatch):
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '1')
    service, _ = bridge
    click = issued(bridge, store)
    download = Download()
    runner = worker(service, download)
    locked, release = Event(), Event()

    def hold():
        with store.transaction():
            locked.set()
            assert release.wait(20)

    with ThreadPoolExecutor(max_workers=1) as pool:
        holder = pool.submit(hold)
        try:
            assert locked.wait(5)
            result = process_or_pause(runner)
        finally:
            release.set()
        holder.result(timeout=5)
    # The lock is now free: the old heartbeat would succeed here and publish
    # BUSY even though the attempted processing never acquired admission.
    with store.transaction() as session:
        before = session.scalar(select(func.count()).select_from(Audit))
    assert not heartbeat(runner, lambda: pytest.fail('no observed state to publish'), 'b' * 64, result['state'])
    with store.transaction() as session:
        store.check_audit(session)
        assert session.scalar(select(func.count()).select_from(Audit)) == before
    assert download.calls == 0
    service.receive(click)
    assert not store.snapshot()['halted'] and count(store, CONSUMED) == 1


def test_advisory_leader_busy_still_invalidates_owner_card(bridge, store, monkeypatch):
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '1')
    service, _ = bridge
    click = issued(bridge, store)
    runner = worker(service, Download())
    with store.engine.connect() as leader:
        assert leader.scalar(text('SELECT pg_try_advisory_lock(:key)'), {'key': runner.key})
        leader.commit()
        try:
            result = process_or_pause(runner)
            assert result == {'state': 'BUSY'}
            assert heartbeat(runner, lambda: None, 'b' * 64, result['state'])
        finally:
            leader.execute(text('SELECT pg_advisory_unlock(:key)'), {'key': runner.key})
            leader.commit()
    service.receive(click)
    assert store.snapshot()['halted'] and count(store, CONSUMED) == 0
