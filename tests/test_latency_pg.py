"""Real PostgreSQL and mock audio: timing must preserve one-time voice handling."""
import json

import pytest

from command_center import latency
from test_telegram_voice_requests import voice
from test_voice_worker import Download, Decoder, bridge as bridge, worker


@pytest.mark.parametrize('decoder_failure', [False, True])
def test_real_voice_transaction_stages_and_original_outcome(bridge, monkeypatch, caplog, decoder_failure):
    service, _ = bridge
    service.receive(voice())
    now = [0]
    monkeypatch.setattr(latency, 'monotonic_ns', lambda: now[0])

    class TimedDecoder(Decoder):
        def transcribe(self, audio):
            now[0] += 2_000_000_000
            if decoder_failure:
                raise RuntimeError('private-decoder-failure')
            return super().transcribe(audio)

    download = Download()
    runner = worker(service, download, TimedDecoder())
    assert runner.process_one()['state'] == ('FAILED' if decoder_failure else 'PROPOSED')
    entries = [json.loads(row.getMessage()) for row in caplog.records if row.name == 'command_center.latency']
    assert len(entries) == 1 and entries[0]['operation'] == 'voice.process'
    stages = {s['name']: s for s in entries[0]['stages']}
    assert stages['voice.asr']['elapsed_ms'] == 2000
    assert {'db.admission', 'db.audit', 'voice.download'} <= stages.keys()
    assert ('voice.propose' in stages) is not decoder_failure
    assert 'private-decoder-failure' not in caplog.text
    assert 'Завтра позвонить поставщику' not in caplog.text
    assert runner.process_one()['state'] == 'IDLE' and download.calls == 1
