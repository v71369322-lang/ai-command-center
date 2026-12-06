"""Bounded slow-cycle diagnostics. Never record arguments, results or exceptions."""
from contextlib import contextmanager
from contextvars import ContextVar
from functools import wraps
import json
import logging
from time import monotonic_ns


_CURRENT = ContextVar('latency_cycle', default=None)
_LOGGER = logging.getLogger(__name__)
_SLOW_NS = 1_000_000_000
_STAGES = frozenset({
    'telegram.poll', 'voice.process', 'db.admission', 'db.audit',
    'telegram.get_updates', 'telegram.update', 'telegram.send',
    'voice.collect', 'telegram.background', 'voice.download', 'voice.asr', 'voice.propose',
})


@contextmanager
def stage(name):
    if name not in _STAGES:
        raise ValueError('unknown_latency_stage')
    current = _CURRENT.get()
    if current is None:
        yield
        return
    started = monotonic_ns()
    try:
        yield
    finally:
        elapsed = max(0, monotonic_ns() - started)
        calls, total = current.get(name, (0, 0))
        current[name] = min(calls + 1, 1_000_000), min(total + elapsed, 86_400_000_000_000)


def timed(name):
    """Measure a fixed stage only inside a profiled cycle; no standalone log."""
    if name not in _STAGES:
        raise ValueError('unknown_latency_stage')

    def decorate(function):
        @wraps(function)
        def wrapped(*args, **kwargs):
            with stage(name):
                return function(*args, **kwargs)
        return wrapped
    return decorate


def profile(operation):
    """One fixed-schema log for a slow cycle, including failures without details."""
    if operation not in {'telegram.poll', 'voice.process'}:
        raise ValueError('unknown_latency_operation')

    def decorate(function):
        @wraps(function)
        def wrapped(*args, **kwargs):
            if _CURRENT.get() is not None:
                with stage(operation):
                    return function(*args, **kwargs)
            timings = {}
            token = _CURRENT.set(timings)
            started, failed = monotonic_ns(), False
            try:
                return function(*args, **kwargs)
            except BaseException:
                failed = True
                raise
            finally:
                elapsed = max(0, monotonic_ns() - started)
                _CURRENT.reset(token)
                if elapsed >= _SLOW_NS:
                    report = {'kind': 'assistant_slow_cycle', 'schema_version': 1,
                              'operation': operation, 'elapsed_ms': elapsed // 1_000_000,
                              'failed': failed, 'stages': [
                                  {'name': name, 'calls': calls, 'elapsed_ms': ns // 1_000_000}
                                  for name, (calls, ns) in sorted(timings.items())]}
                    try:
                        _LOGGER.warning('%s', json.dumps(report, separators=(',', ':')))
                    except Exception:
                        pass  # Diagnostics cannot change a delivery/commit outcome or trigger a retry.
        return wrapped
    return decorate
