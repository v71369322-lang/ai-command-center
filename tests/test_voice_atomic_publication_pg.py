"""Real PostgreSQL, synthetic audio: fewer transactions with unchanged authority."""
import pytest
from sqlalchemy import select, update
from sqlalchemy.exc import OperationalError

from command_center.models import Audit, Control, TelegramInbox
from command_center.store import Denied, digest
from command_center.telegram_voice_transcripts import PROPOSED
from command_center.voice_read_queries import collect, COMPLETED, QUEUED
from test_voice_worker import bridge as bridge, worker, Download
from test_voice_read_queries_pg import personal as personal, question, answer
from test_telegram_voice_requests import voice


def counted_audit(store, monkeypatch):
    verified = []
    check = store.check_audit

    def audited(session):
        check(session)  # real full-history verification, never a stub or cache
        verified.append(session)

    monkeypatch.setattr(store, 'check_audit', audited)
    return verified


def test_worker_uses_three_fully_verified_transactions_and_checks_source_under_publish_lock(
        bridge, store, monkeypatch):
    import command_center.voice_worker as module
    service, _ = bridge
    service.receive(voice())
    audits = counted_audit(store, monkeypatch)
    original = module.propose
    checked = []

    def publish(*args, before_publish, **kwargs):
        def guarded(session):
            before_publish(session)
            assert session is audits[-1]
            # A different connection cannot acquire Control between source proof
            # and proposal publication. Never hold it across the decoder/network.
            with store.engine.connect() as competitor:
                with pytest.raises(OperationalError) as error:
                    competitor.execute(select(Control).where(Control.id == 1).with_for_update(nowait=True))
                assert error.value.orig.sqlstate == '55P03'
            checked.append(True)
        return original(*args, before_publish=guarded, **kwargs)

    monkeypatch.setattr(module, 'propose', publish)
    download = Download()
    runner = worker(service, download)
    assert runner.process_one()['state'] == 'PROPOSED'
    assert len(audits) == 3 and len(set(audits)) == 3 and checked == [True]
    assert runner.process_one()['state'] == 'IDLE' and download.calls == 1


@pytest.mark.parametrize('fault', ['source', 'profile'])
def test_change_at_publication_boundary_never_publishes_old_transcript(bridge, store, monkeypatch, fault):
    import command_center.voice_worker as module
    service, _ = bridge
    iid = service.receive(voice())['inbox_id']
    original = module.propose
    runner = worker(service, Download())

    def publish(*args, **kwargs):
        if fault == 'source':
            with store.transaction() as session:
                row = session.get(TelegramInbox, iid)
                row.intent = row.intent | {'file_size': 100}
                row.fingerprint = digest(row.intent)
        else:
            def revoked():
                raise Denied('voice_profile_revoked')
            runner.runtime_guard = revoked
        return original(*args, **kwargs)

    monkeypatch.setattr(module, 'propose', publish)
    if fault == 'profile':
        with pytest.raises(Denied, match='profile_revoked'):
            runner.process_one()
    else:
        assert runner.process_one()['state'] == 'FAILED'
    with store.transaction() as session:
        assert session.scalar(select(Audit.sequence).where(
            Audit.event['kind'].as_string().in_((PROPOSED, QUEUED, COMPLETED)))) is None


@pytest.mark.parametrize('phrase', ['Мои задачи', 'Какие мои дела на неизвестную дату?'])
def test_local_answer_uses_one_full_audit_and_finishes_once_under_same_lock(personal, store, monkeypatch, phrase):
    import command_center.voice_read_queries as module
    service, _ = personal
    _, result = question(service, phrase)
    audits = counted_audit(store, monkeypatch)
    render = module.local_render
    rendered = []

    def local(bridge, session, intent):
        assert audits == [session]
        with store.engine.connect() as competitor:
            with pytest.raises(OperationalError) as error:
                competitor.execute(select(Control).where(Control.id == 1).with_for_update(nowait=True))
            assert error.value.orig.sqlstate == '55P03'
        rendered.append(True)
        return render(bridge, session, intent)

    monkeypatch.setattr(module, 'local_render', local)
    assert collect(service) is True
    assert len(audits) == 1 and rendered == [True]
    assert answer(service, result) is not None
    assert collect(service) is None and len(audits) == 1
    with store.transaction() as session:
        assert len(list(session.scalars(select(Audit).where(
            Audit.event['kind'].as_string() == COMPLETED)))) == 1


@pytest.mark.parametrize('position', ['first', 'middle', 'last'])
def test_single_local_transaction_still_rejects_historical_corruption(personal, store, admin, position):
    service, _ = personal
    _, result = question(service, 'Мои задачи')
    with admin.engine.begin() as conn:
        sequences = list(conn.scalars(select(Audit.sequence).order_by(Audit.sequence)))
        index = {'first': 0, 'middle': len(sequences) // 2, 'last': -1}[position]
        conn.execute(update(Audit).where(Audit.sequence == sequences[index]).values(digest='f' * 64))
    with pytest.raises(Denied, match='audit_integrity_failure'):
        collect(service)
    assert answer(service, result) is None


def test_revocation_after_audit_stops_local_render_and_completion(personal, store, monkeypatch):
    service, _ = personal
    _, result = question(service, 'Мои задачи')
    check = store.check_audit
    audited = []

    def audit(session):
        check(session)
        audited.append(True)

    def guard():
        if audited:
            raise Denied('fixture_runtime_revoked')

    monkeypatch.setattr(store, 'check_audit', audit)
    monkeypatch.setattr(service, 'guard', guard)
    with pytest.raises(Denied, match='runtime_revoked'):
        collect(service)
    assert answer(service, result) is None
