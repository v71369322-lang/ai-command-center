"""Decision memory over existing notes; public mock transport, not live acceptance."""
import pytest
from datetime import datetime, timezone
from sqlalchemy import select

from command_center.models import Audit, Control, TelegramInbox
from command_center.personal_decisions import RECORDED, render
from command_center.personal_inbox import parse, records
from command_center.store import Denied, canonical, digest
from command_center.telegram_bridge import TelegramBridge
from test_personal_inbox import personal as personal
from test_telegram_bridge import OWNER, message
from test_telegram_task_status import response, authority

VALUE = 'Решение: Отложить тестовый каталог Jarvis. Причина: Сначала закрыть текущие задачи.'


@pytest.mark.parametrize('value', ['Мои решения', 'покажи решения', 'Журнал решений'])
def test_decision_list_aliases(value):
    assert parse(value) == {'action': 'decisions'}


def test_explicit_reason_and_negation_are_preserved_in_note():
    result = parse('Решение: Не переносить тестовую встречу.\nПричина: Время согласовано.')
    assert result['action'] == 'create' and result['category'] == 'note'
    assert result['decision_log'] == {'decision': 'Не переносить тестовую встречу.', 'reason': 'Время согласовано'}
    assert result['title'] == 'Решение: Не переносить тестовую встречу.\nПричина: Время согласовано'


@pytest.mark.parametrize('value', [
    'Решение:', 'Решение: отложить каталог', 'Решение: . Причина:',
    'Решение: Причина: мало времени', 'Решение: отложить Причина:   ',
    'Решение: отложить Причина: мало времени Причина: другое',
    'Решение: ' + 'я' * 500 + ' Причина: мало времени',
])
def test_missing_ambiguous_or_oversized_reason_is_not_invented(value):
    assert parse(value) == {'action': 'invalid_decision'}


@pytest.mark.parametrize('value', ['Не сохраняй решение: отложить каталог. Причина: мало времени',
    'Мы обсуждали решение: отложить каталог. Причина: мало времени',
    'Решение суда о переносе', '«Решение: отложить. Причина: мало времени»'])
def test_mentions_and_quoted_examples_are_not_decision_commands(value):
    assert parse(value) is None


def test_integration_decision_keeps_raw_reason_project_and_replay_after_new_bridge(personal, store, monkeypatch):
    bridge, _ = personal
    monkeypatch.setattr(store, 'now', lambda _: datetime(2026, 11, 28, 21, 30, tzinfo=timezone.utc))
    before = authority(store)
    assert 'пока пуст' in response(bridge, message(9, 'Мои решения'))
    original = message(1, VALUE)
    assert 'Решение сохранено' in response(bridge, original)
    bridge.receive(original)
    restarted = TelegramBridge(store, bridge.client, OWNER)
    shown = response(restarted, message(2, 'Мои решения'))
    assert 'Отложить тестовый каталог Jarvis.' in shown and 'Сначала закрыть текущие задачи' in shown
    assert 'AI Commander' in shown
    assert 'записано 29.11.2026' in shown
    with store.transaction() as tx:
        store.check_audit(tx)
        saved = records(restarted, tx)
        assert len(saved) == 1 and saved[bridge.profile+':1']['category'] == 'note'
        row = tx.get(TelegramInbox, bridge.profile+':1')
        assert row.intent['text'] == VALUE and row.task_id is None
        anchors = list(tx.scalars(select(Audit).where(Audit.event['kind'].as_string() == RECORDED)))
        assert len(anchors) == 1 and anchors[0].event['request_fingerprint'] == row.fingerprint
    assert authority(store) == before


@pytest.mark.parametrize('field', ['halted', 'recovery'])
def test_integration_mutation_stop_preserved_but_existing_decisions_readable(personal, store, field):
    bridge, _ = personal
    response(bridge, message(1, VALUE))
    with store.transaction() as tx:
        setattr(tx.get(Control, 1), field, True)
    assert 'на паузе' in response(bridge, message(2, VALUE))
    assert 'Отложить тестовый каталог Jarvis' in response(bridge, message(3, 'Мои решения'))
    with store.transaction() as tx:
        assert len(records(bridge, tx)) == 1


def test_integration_archive_restore_and_reclassification_use_existing_note_lifecycle(personal, store):
    bridge, _ = personal
    response(bridge, message(1, VALUE))
    response(bridge, message(2, 'Заметка: Решение: обычная цитата. Причина: пример.'))
    assert 'обычная цитата' not in response(bridge, message(3, 'Мои решения'))
    response(bridge, message(4, '/archive_request 1'))
    assert 'пока пуст' in response(bridge, message(5, 'Мои решения'))
    response(bridge, message(6, '/restore_request 1'))
    assert 'Отложить тестовый каталог Jarvis' in response(bridge, message(7, 'Мои решения'))
    response(bridge, message(8, 'Это идея №1'))
    assert 'пока пуст' in response(bridge, message(9, 'Мои решения'))


def test_integration_other_profile_and_nonowner_cannot_read_or_create_decisions(personal, store):
    bridge, _ = personal
    response(bridge, message(1, VALUE))
    other = TelegramBridge(store, bridge.client, OWNER+1)
    with store.transaction() as tx:
        assert 'пока пуст' in render(other, tx)
    with pytest.raises(Denied):
        bridge.receive(message(2, VALUE, owner=OWNER+1, chat=OWNER+1))
    with store.transaction() as tx:
        assert len(records(bridge, tx)) == 1


def test_integration_anchored_reason_cannot_be_silently_replaced(personal, store):
    bridge, _ = personal
    response(bridge, message(1, 'Заметка: Обычная заметка'))
    with store.transaction() as tx:
        source = tx.get(TelegramInbox, bridge.profile+':1')
        doc = {'title': 'Решение: Другое\nПричина: Подмена', 'category': 'note', 'status': 'active', 'due_at': None}
        store.audit(tx, RECORDED, 'owner', profile=bridge.profile, request_id=source.id,
            request_fingerprint=source.fingerprint, personal_version=1,
            document_hash=digest(doc), decision='Другое', reason='Подмена')
    with store.transaction() as tx:
        store.check_audit(tx)
        with pytest.raises(Denied, match='personal_decision_binding_invalid'):
            render(bridge, tx)


def test_integration_long_decisions_fit_real_transport_without_cutting_reasons(personal, store):
    bridge, _ = personal
    for n in range(1, 7):
        response(bridge, message(n, f'Решение: пункт {n}. Причина: ' + 'я'*440))
    shown = response(bridge, message(10, 'Мои решения'))
    assert 'пункт 6.' in shown and 'Причина: ' + 'я'*440 in shown
    assert len(canonical({'chat_id': bridge.owner, 'text': shown}).encode()) <= 8192
    assert 'Показаны последние' in shown


def test_integration_voice_requires_observed_confirmation_and_preserves_raw(personal, store):
    from command_center.telegram_voice_requests import transcription_contract
    from command_center.telegram_voice_transcripts import propose, PROPOSED
    from test_telegram_voice_requests import voice, transcript_callback
    bridge, fake = personal
    original = bridge.receive(voice())
    offered = propose(bridge, original['inbox_id'], {'audio_sha256':'a'*64, 'language':'ru',
        'text':VALUE, 'duration_seconds':20.0}, transcription_contract({'kind':'voice_request'}, 'a'*64))
    with store.transaction() as tx:
        assert not records(bridge, tx)
    callback = transcript_callback(bridge, fake, offered['proposal_id'], uid=2)
    bridge.receive(callback)
    bridge.receive(callback)
    assert 'Отложить тестовый каталог Jarvis' in response(bridge, message(3, 'Мои решения'))
    with store.transaction() as tx:
        store.check_audit(tx)
        assert len(records(bridge, tx)) == 1
        raw = tx.scalar(select(Audit).where(Audit.event['kind'].as_string() == PROPOSED))
        assert raw.event['text'] == VALUE
