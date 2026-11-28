"""Explicit owner rescheduling over the existing personal record and outbox."""
import re

from sqlalchemy import func, select

from .models import Audit, TelegramDelivery, TelegramInbox
from .store import Denied, digest


def parse(value):
    if not re.match(r'^перенеси(?: мне)? напоминание\b', value, re.I):
        return None
    match = re.fullmatch(r'перенеси(?: мне)? напоминание №?([0-9]{1,16}) на (.+)', value, re.I)
    if match:
        from .personal_inbox import parse as personal_parse
        timing = personal_parse('Напомни ' + match[2] + ' перенос')
        if (timing and timing.get('action') == 'create' and timing.get('category') == 'reminder'
                and timing['title'] == 'перенос'):
            return {'action': 'reschedule', 'number': match[1], 'date': timing['date'], 'clock': timing['clock']}
    return {'action': 'invalid_reschedule'}


def generation_query(audit, profile, request_id):
    return select(func.max(audit.event['version'].as_integer())).where(
        audit.event['kind'].as_string() == 'personal_inbox_record_changed',
        audit.event['profile'].as_string() == profile,
        audit.event['request_id'].as_string() == request_id,
        audit.event['rescheduled'].as_boolean().is_(True))


def generation(session, profile, request_id):
    version = session.scalar(generation_query(Audit, profile, request_id))
    if version is None:
        return 1  # Historical one-shot reminder anchors had no schedule version.
    if type(version) is not int or version < 2:
        raise Denied('personal_reminder_schedule_invalid')
    return version


def handle(bridge, session, iid, intent, *, received_at=None):
    from .attention_schedule import current
    from .personal_inbox import records, due_at, CHANGED, REMINDER
    if intent['action'] == 'invalid_reschedule':
        bridge.finish(session, iid, 'Укажите номер и точное новое время: '
                      '«Перенеси напоминание №123 на завтра в 10:30». Google Calendar не изменён.')
        return True
    rid = bridge.profile + ':' + intent['number']
    item = records(bridge, session, [rid]).get(rid)
    if not item:
        bridge.finish(session, iid, 'Личное напоминание с таким номером не найдено.')
        return True
    if item['category'] != 'reminder' or item['status'] != 'active':
        bridge.finish(session, iid, 'Перенести можно только активное личное напоминание. '
                      'Выполненные и отложенные записи не возобновлены; Google Calendar не изменён.')
        return True
    schedule = current(session)
    if not schedule.get('configured'):
        bridge.finish(session, iid, 'Перенос не сохранён: сначала настройте часовой пояс владельца.')
        return True
    row = session.get(TelegramInbox, iid)
    try:
        due = due_at(intent, received_at or row.created_at, schedule['timezone'], bridge.store.now(session))
    except (ValueError, KeyError):
        bridge.finish(session, iid, 'Перенос не сохранён: нужны точная будущая дата и время.')
        return True
    if due == item['due_at']:
        bridge.finish(session, iid, 'Это время уже назначено. Ничего не изменено.')
        return True
    pending = session.scalar(select(TelegramDelivery.id).join(Audit,
        Audit.event['delivery_id'].as_string() == TelegramDelivery.id).where(
        Audit.event['kind'].as_string() == REMINDER, Audit.event['profile'].as_string() == bridge.profile,
        Audit.event['request_id'].as_string() == rid,
        TelegramDelivery.state.in_(['SENDING', 'UNCERTAIN'])).limit(1))
    if pending:
        bridge.finish(session, iid, 'Перенос не сохранён: прежнее уведомление отправляется '
                      'или результат отправки неизвестен. Сначала проверьте его доставку.')
        return True
    document = {k: item[k] for k in ('title', 'category', 'status', 'due_at')}
    document['due_at'] = due
    source = session.get(TelegramInbox, rid)
    bridge.store.audit(session, CHANGED, 'owner', profile=bridge.profile, request_id=rid,
        request_fingerprint=source.fingerprint, version=item['version'] + 1,
        document=document, document_hash=digest(document), source_iid=iid, rescheduled=True)
    bridge.finish(session, iid, f"Напоминание №{intent['number']} перенесено: {due} в Telegram.\n"
                  f"{item['title']}\nGoogle Calendar не изменён.")
    return True
