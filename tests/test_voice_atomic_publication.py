"""Pure rejection ordering; real locks and integrity are tested in the PG suite."""
from contextlib import contextmanager
from types import SimpleNamespace

import pytest

from command_center.store import Denied
from command_center.telegram_voice_requests import transcription_contract
from command_center.telegram_voice_transcripts import propose


@pytest.mark.parametrize('fault', ['audit', 'profile'])
def test_publication_requires_full_audit_then_trusted_guard_before_any_write(fault):
    events = []

    @contextmanager
    def transaction():
        events.append('lock')
        yield SimpleNamespace(get=lambda *_: pytest.fail('must not inspect or publish after rejection'))

    def audit(_):
        events.append('full_audit')
        if fault == 'audit':
            raise Denied('audit_integrity_failure')

    def guard(_):
        events.append('worker_guard')
        raise Denied('voice_profile_revoked')

    bridge = SimpleNamespace(check_text=lambda _: None,
                             store=SimpleNamespace(transaction=transaction, check_audit=audit))
    request = transcription_contract({'kind': 'voice_request'}, 'a' * 64)
    response = {'audio_sha256': 'a' * 64, 'language': 'ru', 'text': 'Мои задачи', 'duration_seconds': 2}
    with pytest.raises(Denied, match='audit_integrity' if fault == 'audit' else 'profile_revoked'):
        propose(bridge, 'fixture:1', response, request, before_publish=guard)
    assert events == (['lock', 'full_audit'] if fault == 'audit' else ['lock', 'full_audit', 'worker_guard'])
