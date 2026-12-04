"""Real PG/mock bot: verified transcript -> finite read without saving or granting."""
from datetime import timedelta
from dataclasses import replace

import pytest
from sqlalchemy import select

from command_center.models import Audit, Control, TelegramDelivery, TelegramInbox
from command_center.store import Denied, digest
from command_center.personal_inbox import records, CREATED
from command_center.telegram_bridge import TelegramBridge
from command_center.telegram_voice_requests import transcription_contract
from command_center.telegram_voice_transcripts import ACCEPTED, propose
from command_center.voice_read_queries import collect, QUEUED, COMPLETED
from test_personal_inbox import personal as personal, schedule
from test_telegram_agenda import agenda as agenda
from test_telegram_bridge import message, OWNER
from test_telegram_task_status import response, authority
from test_telegram_voice_requests import voice, transcript_callback


def question(bridge, value, uid=10):
    source = bridge.receive(voice(uid))['inbox_id']
    request = transcription_contract({'kind': 'voice_request'}, 'a' * 64)
    with bridge.store.transaction() as session:
        epoch = session.get(Control, 1).epoch
    result = propose(bridge, source, {'audio_sha256': 'a' * 64, 'language': 'ru',
        'text': value, 'duration_seconds': 2}, request, expected_epoch=epoch)
    return source, result


def answer(bridge, result):
    with bridge.store.transaction() as session:
        row = session.get(TelegramDelivery, result['delivery_id'])
        return row.body if row else None


def test_screenshot_voice_answers_without_confirm_picker_or_new_record(personal, store):
    bridge, _ = personal
    schedule(store)
    response(bridge, message(1, 'Задача: Синтетическая закупка'))
    response(bridge, message(2, 'Срок №1: завтра'))
    before = authority(store)
    with store.transaction() as session:
        original = records(bridge, session)
    source, result = question(bridge, 'Какие задачи на завтрашний день?')
    assert answer(bridge, result) is None  # poller owns the read, not the ASR worker
    collect(bridge)
    body = answer(bridge, result)
    assert 'Синтетическая закупка' in body['text'] and 'Задачи на завтра' in body['text']
    assert 'reply_markup' not in body and 'Сохранить' not in body['text']
    with store.transaction() as session:
        assert records(bridge, session) == original
        assert session.get(TelegramInbox, source).state == 'DONE'
        assert session.scalar(select(Audit.sequence).where(Audit.event['kind'].as_string() == ACCEPTED)) is None
        assert len(list(session.scalars(select(Audit).where(Audit.event['kind'].as_string() == CREATED)))) == 1
    assert authority(store) == before


def test_same_phrase_as_text_uses_same_dated_view(personal, store):
    bridge, _ = personal
    schedule(store)
    result = response(bridge, message(1, 'Какие задачи на завтрашний день?'))
    assert 'Задачи на завтра' in result and 'Раздел можно выбрать' not in result
    with store.transaction() as session:
        assert records(bridge, session) == {}


def test_offline_worker_question_dispatches_once_without_readback_card(personal, store):
    from test_voice_worker import worker, Download, Decoder
    bridge, _ = personal
    schedule(store)
    bridge.receive(voice(10))

    class QuestionDecoder(Decoder):
        def transcribe(self, audio):
            return {**super().transcribe(audio), 'text':'Какие задачи на завтрашний день?'}

    download = Download()
    runner = worker(bridge, download, QuestionDecoder())
    result = runner.process_one()
    assert result['state'] == 'PROPOSED' and answer(bridge, result) is None
    assert runner.process_one()['state'] == 'IDLE' and download.calls == 1
    collect(bridge)
    assert 'Задачи на завтра' in answer(bridge, result)['text']
    assert 'reply_markup' not in answer(bridge, result)


def test_replay_restart_and_poll_loop_deliver_once(personal, store):
    bridge, fake = personal
    _, result = question(bridge, 'Мои задачи')
    restarted = TelegramBridge(store, bridge.client, OWNER)
    restarted.poll_once()
    first = answer(bridge, result)
    restarted.poll_once()
    assert answer(bridge, result) == first
    with store.transaction() as session:
        assert len(list(session.scalars(select(Audit).where(Audit.event['kind'].as_string() == COMPLETED)))) == 1
    assert sum(x['text'] == first['text'] for x in fake.sent) == 1


@pytest.mark.parametrize('mode', ['halted', 'epoch', 'expired', 'midnight'])
def test_stop_stale_and_date_change_discard_without_record(personal, store, monkeypatch, mode):
    bridge, _ = personal
    schedule(store)
    source, result = question(bridge, 'Какие задачи на завтрашний день?')
    if mode in {'halted', 'epoch'}:
        with store.transaction() as session:
            control = session.get(Control, 1)
            if mode == 'halted':
                control.halted = True
            else:
                control.epoch += 1
    else:
        now = store.now
        monkeypatch.setattr(store, 'now', lambda session: now(session) + timedelta(days=1) if mode=='midnight'
                            else now(session) + timedelta(minutes=16))
    collect(bridge)
    assert 'повторите' in answer(bridge, result)['text'].lower()
    with store.transaction() as session:
        assert records(bridge, session) == {} and session.get(TelegramInbox, source).state == 'DONE'


def test_changed_revision_discards_without_replaying_provider(personal, store):
    bridge, _ = personal
    _, result = question(bridge, 'Что у меня завтра?')
    old = store.settings
    store.settings = replace(old, source_revision='e' * 40)
    try:
        collect(bridge)
        assert 'Версия помощника изменилась' in answer(bridge, result)['text']
    finally:
        store.settings = old


def test_unknown_question_clarifies_and_mutation_keeps_card(personal, store):
    bridge, _ = personal
    _, result = question(bridge, 'Какие мои дела на неизвестную дату?')
    collect(bridge)
    assert 'не понял' in answer(bridge, result)['text']
    _, mutation = question(bridge, 'Задача: Позвонить поставщику', uid=11)
    assert 'reply_markup' in answer(bridge, mutation)
    with store.transaction() as session:
        assert records(bridge, session) == {}


def test_legacy_observed_readback_card_answers_instead_of_saving(personal, store, monkeypatch):
    bridge, fake = personal
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '0')
    _, result = question(bridge, 'Какие задачи на завтрашний день?')
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '1')
    schedule(store)
    bridge.receive(transcript_callback(bridge, fake, result['proposal_id'], uid=20))
    collect(bridge)
    # Legacy proposal's delivery remains the old card, separate answer is deduplicated.
    with store.transaction() as session:
        done = session.scalar(select(Audit).where(Audit.event['kind'].as_string() == COMPLETED))
        assert done and records(bridge, session) == {}
        assert 'Задачи на завтра' in session.get(TelegramDelivery, done.event['delivery_id']).body['text']


@pytest.mark.parametrize('fault', ['source', 'intent'])
def test_changed_source_or_semantically_forged_queue_fails_closed(personal, store, fault):
    bridge, _ = personal
    source, result = question(bridge, 'Мои задачи')
    with store.transaction() as session:
        if fault == 'source':
            row = session.get(TelegramInbox, source)
            row.fingerprint = 'b' * 64
        else:
            event = session.scalar(select(Audit).where(Audit.event['kind'].as_string() == QUEUED)).event
            data = {k:v for k,v in event.items() if k not in {'kind','time','actor','revision','task_id'}}
            data['proposal_id'] = 'b' * 36
            data['intent'] = {'kind':'calendar_create'}
            data['intent_hash'] = digest(data['intent'])
            # Test a forged request directly; no privileged data operation should follow.
            from command_center.voice_read_queries import Query
            with pytest.raises(Denied):
                Query(bridge, {**data,'revision':store.settings.source_revision}).pending(session)
            return
    with pytest.raises(Denied):
        collect(bridge)
    assert answer(bridge, result) is None


@pytest.mark.parametrize('mode', ['ok', 'stop', 'timeout'])
def test_voice_agenda_uses_existing_reader_outside_transaction(agenda, store, monkeypatch, mode):
    bridge, calls, state = agenda
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '1')
    state['value'] = mode
    _, result = question(bridge, 'Что у меня завтра в календаре?')
    collect(bridge)
    body = answer(bridge, result)['text']
    assert len(calls) == 1
    if mode == 'ok':
        assert 'Планёрка' in body
    elif mode == 'stop':
        assert 'Планёрка' not in body and 'Режим работы изменился' in body
    else:
        assert 'Не удалось' in body
    with store.transaction() as session:
        reads = list(session.scalars(select(Audit).where(
            Audit.event['kind'].as_string() == 'telegram_google_agenda_read')))
        assert len(reads) == 1
        assert reads[0].event['status'] == {'ok':'read','stop':'discarded','timeout':'unavailable'}[mode]
    collect(bridge)
    assert len(calls) == 1
