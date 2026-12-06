"""Diagnostics must not leak content, change outcomes or weaken audit checks."""
import json
from types import SimpleNamespace

import pytest

from command_center import latency
from command_center.store import Denied, Store, ZERO, digest


@pytest.fixture
def clock(monkeypatch):
    state = SimpleNamespace(ns=0)
    monkeypatch.setattr(latency, 'monotonic_ns', lambda: state.ns)
    return state


def reports(caplog):
    return [json.loads(row.getMessage()) for row in caplog.records if row.name == 'command_center.latency']


def test_slow_cycle_reports_only_fixed_names_durations_and_outcome(clock, caplog):
    secret = 'private-transcript-token-calendar-and-exception'
    result = object()

    @latency.profile('voice.process')
    def run(argument):
        with latency.stage('voice.download'):
            clock.ns += 200_000_000
        with latency.stage('voice.asr'):
            clock.ns += 2_500_000_000
        return result

    assert run(secret) is result
    assert reports(caplog) == [{
        'kind': 'assistant_slow_cycle', 'schema_version': 1, 'operation': 'voice.process',
        'elapsed_ms': 2700, 'failed': False, 'stages': [
            {'name': 'voice.asr', 'calls': 1, 'elapsed_ms': 2500},
            {'name': 'voice.download', 'calls': 1, 'elapsed_ms': 200}]}]
    assert secret not in caplog.text and latency._CURRENT.get() is None


@pytest.mark.parametrize('error_type', [Denied, RuntimeError, KeyboardInterrupt])
def test_business_error_is_reraised_without_logging_details(clock, caplog, error_type):
    error = error_type('private-message-content')

    @latency.profile('telegram.poll')
    def fail():
        with latency.stage('telegram.send'):
            clock.ns += 1_100_000_000
            raise error

    with pytest.raises(error_type) as caught:
        fail()
    assert caught.value is error
    assert reports(caplog)[0]['failed'] is True
    assert 'private-message-content' not in caplog.text
    assert latency._CURRENT.get() is None


@pytest.mark.parametrize('failed', [False, True])
def test_broken_log_sink_never_changes_business_result_or_retries(clock, monkeypatch, failed):
    calls = []
    error = Denied('existing-outcome')
    monkeypatch.setattr(latency._LOGGER, 'warning', lambda *args: (_ for _ in ()).throw(OSError('sink unavailable')))

    @latency.profile('telegram.poll')
    def once():
        calls.append('send-or-commit')
        clock.ns += 2_000_000_000
        if failed:
            raise error
        return 'existing-result'

    if failed:
        with pytest.raises(Denied) as caught:
            once()
        assert caught.value is error
    else:
        assert once() == 'existing-result'
    assert calls == ['send-or-commit'] and latency._CURRENT.get() is None


def test_fast_cycle_and_standalone_audit_do_not_log(clock, caplog):
    @latency.profile('telegram.poll')
    def fast():
        clock.ns += 999_999_999
    fast()
    with latency.stage('db.audit'):
        clock.ns += 10_000_000_000
    assert not reports(caplog)


def test_nested_measurements_are_bounded_and_do_not_create_extra_reports(clock, caplog):
    @latency.profile('voice.process')
    @latency.timed('db.audit')
    def inner():
        clock.ns += 1_000_000_000

    @latency.profile('telegram.poll')
    def outer():
        inner()
        inner()
    outer()
    assert len(reports(caplog)) == 1
    assert reports(caplog)[0]['stages'] == [
        {'name': 'db.audit', 'calls': 2, 'elapsed_ms': 2000},
        {'name': 'voice.process', 'calls': 2, 'elapsed_ms': 2000}]


def test_context_does_not_accumulate_previous_cycle(clock, caplog):
    @latency.profile('voice.process')
    def once():
        with latency.stage('voice.asr'):
            clock.ns += 2_000_000_000
    once()
    once()
    assert len(reports(caplog)) == 2
    assert reports(caplog)[0] == reports(caplog)[1]


@pytest.mark.parametrize('make', [latency.stage, latency.timed, latency.profile])
def test_external_values_cannot_become_stage_or_operation_names(make):
    with pytest.raises(ValueError):
        if make is latency.stage:
            with make('private-input'):
                pass
        else:
            make('private-input')


@pytest.mark.parametrize('corrupt_position', [None, 0, 257, 599])
def test_profiled_audit_still_checks_every_link_and_propagates_corruption(clock, caplog, corrupt_position):
    rows = []
    parent = ZERO
    for sequence in range(600):
        event = {'kind': 'public_fixture', 'sequence': sequence}
        row = SimpleNamespace(sequence=sequence, previous=parent, event=event,
                              digest=digest({'previous': parent, 'event': event}))
        rows.append(row)
        parent = row.digest
    if corrupt_position is not None:
        rows[corrupt_position].digest = 'f' * 64
    seen = []

    def execute(statement):
        assert statement.get_execution_options()['yield_per'] == 256
        def stream():
            for row in rows:
                seen.append(row.sequence)
                clock.ns += 2_000_000
                yield row
        return stream()

    @latency.profile('voice.process')
    def verify():
        return Store.__new__(Store).check_audit(SimpleNamespace(execute=execute))

    if corrupt_position is None:
        assert verify() is True
        assert seen == list(range(600))
        assert reports(caplog)[0]['stages'] == [{'name': 'db.audit', 'calls': 1, 'elapsed_ms': 1200}]
    else:
        with pytest.raises(Denied, match='audit_integrity_failure'):
            verify()
        assert seen[-1] == corrupt_position
    assert latency._CURRENT.get() is None
