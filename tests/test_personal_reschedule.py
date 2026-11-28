"""Local reminder rescheduling
public mock transport is not live acceptance."""
from datetime import datetime, timedelta, timezone

import pytest
from sqlalchemy import select

from command_center.models import Audit, TelegramDelivery, TelegramInbox
from command_center.personal_inbox import parse, due_at, records, collect_reminders, REMINDER, CHANGED
from command_center.personal_reminder_schedule import generation
from command_center.store import digest
from test_personal_inbox import personal as personal, schedule
from test_telegram_bridge import message
from test_telegram_task_status import response, authority


@pytest.mark.parametrize('value,clock', [
    ('Перенеси напоминание №123 на завтра в 10:30', '10:30'),
    ('перенеси мне напоминание 123 на послезавтра в 9 часов 15 минут', '09:15'),
    ('Перенеси напоминание 123 на 2026-12-01 в 00:01.', '00:01'),
])
def test_explicit_number_and_existing_time_grammar(value, clock):
    result = parse(value)
    assert result['action']=='reschedule' and result['number']=='123' and result['clock']==clock


@pytest.mark.parametrize('value', [
    'Перенеси напоминание на завтра в 10:30',
    'Перенеси напоминание №123 на завтра',
    'Перенеси напоминание №123 на в 10:30',
    'Перенеси напоминание №123 на завтра в 25:00',
    'Перенеси напоминание №123 на завтра в 10:99',
    'Перенеси напоминание №123 на завтра в 10 вечера',
    'Перенеси напоминание №123 на завтра в 9 часов 75 минут',
    'Перенеси напоминание №123 на завтра в 10:30 или 11:00',
    'Перенеси напоминание №123 на завтра в 10:30 если получится',
    'Перенеси напоминание №123 на завтра в 10:30 купить коробку',
    'Перенеси напоминание №123 на завтра в 10:30 и перенеси напоминание №124 на завтра в 11:00',
])
def test_ambiguous_or_incomplete_transfer_never_partially_parses(value):
    assert parse(value)=={'action':'invalid_reschedule'}


@pytest.mark.parametrize('value', ['Не перенеси напоминание №123 на завтра в 10:30',
    'Перенеси встречу №123 на завтра в 10:30', 'Перенеси задачу №123 на завтра в 10:30'])
def test_negation_and_calendar_event_are_not_local_reminder_transfer(value):
    assert parse(value) is None


def test_tomorrow_uses_transfer_receipt_not_original_reminder_date():
    received = datetime(2026, 11, 28, 20, 59, tzinfo=timezone.utc)
    processing = received + timedelta(minutes=2)
    assert due_at(parse('Перенеси напоминание №123 на завтра в 10:30'), received,
                  'Europe/Moscow', processing)=='2026-11-29T10:30:00+03:00'


def fixture_reminder(personal, store, monkeypatch):
    bridge,fake=personal
    schedule(store)
    now=datetime(2026,11,28,9,tzinfo=timezone.utc)
    monkeypatch.setattr(store,'now',lambda _:now)
    response(bridge,message(1,'Напомни завтра в 10:00 позвонить по автосервису'))
    return bridge,fake,now


def item(bridge):
    with bridge.store.transaction() as tx:
        return records(bridge,tx)[bridge.profile+':1']


def queue(bridge):
    with bridge.store.transaction() as tx:
        return collect_reminders(bridge,tx)


def drain(bridge):
    while bridge.deliver_one():
        pass


def test_integration_earlier_move_preserves_source_and_only_new_due_fires(personal,store,monkeypatch):
    bridge,fake,now=fixture_reminder(personal,store,monkeypatch)
    before=authority(store)
    assert 'Перенеси напоминание №123' in response(bridge,message(9,'Мои напоминания'))
    with store.transaction() as tx:
        source=tx.get(TelegramInbox,bridge.profile+':1')
        fingerprint,original=source.fingerprint,dict(source.intent)
    update=message(2,'Перенеси напоминание №1 на сегодня в 16:00')
    assert 'перенесено' in response(bridge,update)
    bridge.receive(update)
    assert item(bridge)['version']==2 and item(bridge)['title']=='позвонить по автосервису'
    with store.transaction() as tx:
        source=tx.get(TelegramInbox,bridge.profile+':1')
        assert source.intent==original and source.fingerprint==fingerprint
        assert generation(tx,bridge.profile,source.id)==2
    due=datetime.fromisoformat(item(bridge)['due_at'])
    monkeypatch.setattr(store,'now',lambda _:due+timedelta(seconds=1))
    assert len(queue(bridge))==1 and queue(bridge)==[]
    drain(bridge)
    assert sum(x['text'].startswith('Напоминание №1:') for x in fake.sent)==1
    assert authority(store)==before


def test_integration_later_move_suppresses_old_queued_send_and_schedules_new(personal,store,monkeypatch):
    bridge,fake,now=fixture_reminder(personal,store,monkeypatch)
    old_due=datetime.fromisoformat(item(bridge)['due_at'])
    monkeypatch.setattr(store,'now',lambda _:old_due+timedelta(seconds=1))
    old=queue(bridge)[0]
    assert 'перенесено' in response(bridge,message(2,'Перенеси напоминание №1 на завтра в 11:00'))
    drain(bridge)
    with store.transaction() as tx:
        assert tx.get(TelegramDelivery,old).state=='CANCELLED'
    assert not any(x['text'].startswith('Напоминание №1:') for x in fake.sent)
    assert queue(bridge)==[]
    new_due=datetime.fromisoformat(item(bridge)['due_at'])
    monkeypatch.setattr(store,'now',lambda _:new_due+timedelta(seconds=1))
    queued=queue(bridge)
    assert len(queued)==1 and queued[0]!=old
    drain(bridge)
    assert queue(bridge)==[]
    assert sum(x['text'].startswith('Напоминание №1:') for x in fake.sent)==1


@pytest.mark.parametrize('pending',['SENDING','UNCERTAIN'])
def test_integration_inflight_or_unknown_send_blocks_time_change(personal,store,monkeypatch,pending):
    bridge,_,now=fixture_reminder(personal,store,monkeypatch)
    original=item(bridge)
    monkeypatch.setattr(store,'now',lambda _:datetime.fromisoformat(original['due_at'])+timedelta(seconds=1))
    oid=queue(bridge)[0]
    with store.transaction() as tx:
        tx.get(TelegramDelivery,oid).state=pending
    reply=response(bridge,message(2,'Перенеси напоминание №1 на завтра в 11:00'))
    assert 'Перенос не сохранён' in reply and item(bridge)==original
    with store.transaction() as tx:
        assert tx.get(TelegramDelivery,oid).state==pending


def test_integration_sent_then_rescheduled_and_status_changes_do_not_repeat(personal,store,monkeypatch):
    bridge,fake,now=fixture_reminder(personal,store,monkeypatch)
    old_due=item(bridge)['due_at']
    monkeypatch.setattr(store,'now',lambda _:datetime.fromisoformat(old_due)+timedelta(seconds=1))
    assert len(queue(bridge))==1
    drain(bridge)
    response(bridge,message(2,'Перенеси напоминание №1 на завтра в 11:00'))
    due=item(bridge)['due_at']
    monkeypatch.setattr(store,'now',lambda _:datetime.fromisoformat(due)+timedelta(seconds=1))
    assert len(queue(bridge))==1
    drain(bridge)
    response(bridge,message(3,'Отложи №1'))
    response(bridge,message(4,'Возобнови №1'))
    assert queue(bridge)==[]
    assert sum(x['text'].startswith('Напоминание №1:') for x in fake.sent)==2


@pytest.mark.parametrize('state',['Готово №1','Отложи №1','Это идея №1'])
def test_integration_completed_deferred_and_nonreminder_are_not_reactivated(personal,store,monkeypatch,state):
    bridge,_,_=fixture_reminder(personal,store,monkeypatch)
    response(bridge,message(2,state))
    old=item(bridge)
    assert 'только активное' in response(bridge,message(3,'Перенеси напоминание №1 на завтра в 11:00'))
    assert item(bridge)==old


def test_integration_same_time_is_noop_and_return_to_cancelled_time_uses_new_generation(personal,store,monkeypatch):
    bridge,_,now=fixture_reminder(personal,store,monkeypatch)
    old=item(bridge)
    assert 'уже назначено' in response(bridge,message(2,'Перенеси напоминание №1 на завтра в 10:00'))
    assert item(bridge)==old
    response(bridge,message(3,'Перенеси напоминание №1 на завтра в 11:00'))
    response(bridge,message(4,'Перенеси напоминание №1 на завтра в 10:00'))
    assert item(bridge)['version']==3
    monkeypatch.setattr(store,'now',lambda _:datetime.fromisoformat(old['due_at'])+timedelta(seconds=1))
    assert len(queue(bridge))==1 and queue(bridge)==[]


def test_integration_legacy_anchor_without_schedule_version_remains_one_shot(personal,store,monkeypatch):
    bridge,_,_=fixture_reminder(personal,store,monkeypatch)
    r=item(bridge)
    monkeypatch.setattr(store,'now',lambda _:datetime.fromisoformat(r['due_at'])+timedelta(seconds=1))
    with store.transaction() as tx:
        doc={k:r[k] for k in ['title','category','status','due_at']}
        oid=bridge.enqueue(tx,'personal-reminder:'+r['id'],'Public legacy reminder')
        store.audit(tx,REMINDER,'system',profile=bridge.profile,request_id=r['id'],version=r['version'],document_hash=digest(doc),delivery_id=oid,due_at=r['due_at'])
    assert queue(bridge)==[]
    response(bridge,message(2,'Перенеси напоминание №1 на завтра в 11:00'))
    drain(bridge)
    with store.transaction() as tx:
        assert tx.get(TelegramDelivery,oid).state=='CANCELLED'
    with store.transaction() as tx:
        store.check_audit(tx)
        assert len(list(tx.scalars(select(Audit).where(Audit.event['kind'].as_string()==CHANGED))))==1
