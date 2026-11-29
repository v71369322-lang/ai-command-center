"""Opt-in personal content for existing attention slots/outbox, never new authority."""
import re
from datetime import datetime, timedelta, timezone
from uuid import NAMESPACE_URL, uuid5
from zoneinfo import ZoneInfo

from sqlalchemy import select

from .models import Audit, Control
from .store import Denied, digest

EVENT = 'owner_personal_briefings_changed'
FIELDS = ('enabled', 'timezone', 'report_times', 'quiet_start', 'quiet_end')
DAYS = ('пн', 'вт', 'ср', 'чт', 'пт', 'сб', 'вс')
MODES = ('morning', 'evening', 'weekly')


def parse(value):
    low = value.lower()
    if low in {'мои брифинги', 'расписание брифингов'}:
        return {'action': 'briefing_status'}
    previews = {'предпросмотр утреннего брифинга': 'morning',
        'предпросмотр вечернего брифинга': 'evening', 'предпросмотр недельного брифинга': 'weekly'}
    if low in previews:
        return {'action': 'briefing_preview', 'mode': previews[low]}
    if low == 'брифинги: выключить':
        return {'action': 'briefing_change', 'enabled': False}
    match = re.fullmatch(r'брифинги: утро ([0-2][0-9]:[0-5][0-9]), вечер ([0-2][0-9]:[0-5][0-9]), '
                         r'неделя (пн|вт|ср|чт|пт|сб|вс) ([0-2][0-9]:[0-5][0-9])', low)
    if match and all(clock[:2] <= '23' for clock in (match[1], match[2], match[4])):
        times = dict(zip(MODES, (match[1], match[2], match[4])))
        if len(set(times.values())) == 3:
            return {'action': 'briefing_change', 'enabled': True, 'times': times, 'weekday': DAYS.index(match[3])}
    return {'action': 'invalid_briefing'} if low.startswith('брифинги:') else None


def schedule_hash(schedule):
    return digest({key: schedule[key] for key in FIELDS}) if schedule.get('configured') else None


def current(bridge, session, schedule):
    rows = list(session.scalars(select(Audit).where(Audit.event['kind'].as_string() == EVENT,
        Audit.event['profile'].as_string() == bridge.profile).order_by(Audit.sequence).limit(1001)))
    if len(rows) > 1000:
        raise Denied('personal_briefing_history_limit')
    for version, row in enumerate(rows, 1):
        e, doc = row.event, row.event.get('document')
        if (e.get('actor') != 'owner' or type(e.get('version')) is not int or e['version'] != version
                or not isinstance(doc, dict) or set(doc) != {'enabled', 'times', 'weekday', 'attention_version', 'schedule_hash'}
                or type(doc['enabled']) is not bool or not isinstance(doc['times'], dict)
                or e.get('document_hash') != digest(doc) or type(doc['attention_version']) is not int
                or doc['attention_version'] < 0):
            raise Denied('personal_briefing_history_invalid')
        times = doc['times']
        if times:
            if (set(times) != set(MODES)
                    or any(not isinstance(t, str) or not re.fullmatch(r'(?:[01][0-9]|2[0-3]):[0-5][0-9]', t)
                           for t in times.values()) or len(set(times.values())) != 3
                    or type(doc['weekday']) is not int or not 0 <= doc['weekday'] <= 6):
                raise Denied('personal_briefing_history_invalid')
        elif doc['enabled'] or doc['weekday'] is not None:
            raise Denied('personal_briefing_history_invalid')
        if doc['schedule_hash'] is not None and (not isinstance(doc['schedule_hash'], str)
                or not re.fullmatch('[a-f0-9]{64}', doc['schedule_hash'])):
            raise Denied('personal_briefing_history_invalid')
        if doc['enabled'] and (doc['attention_version'] < 1 or doc['schedule_hash'] is None):
            raise Denied('personal_briefing_history_invalid')
    if not rows:
        return {'configured': False, 'enabled': False, 'version': 0}
    doc = rows[-1].event['document']
    stale = doc['attention_version'] != schedule['version'] or doc['schedule_hash'] != schedule_hash(schedule)
    return {'configured': True, 'version': len(rows), 'stale': stale, **doc}


def change(bridge, session, iid, intent):
    from .attention_schedule import current as attention, configure_locked, _quiet
    schedule = attention(session)
    before = current(bridge, session, schedule)
    if before['configured'] and before['enabled'] == intent['enabled'] and (
            not intent['enabled'] or (not before['stale'] and before['times'] == intent['times']
                                     and before['weekday'] == intent['weekday'])):
        bridge.finish(session, iid, status(bridge, session))
        return True
    if before['version'] >= 1000:
        raise Denied('personal_briefing_history_limit')
    if intent['enabled']:
        control = session.get(Control, 1)
        if control.halted or control.recovery:
            raise Denied('personal_briefing_control_paused')
        if not schedule.get('configured'):
            bridge.finish(session, iid, 'Сначала настройте часовой пояс и тихие часы владельца. Брифинги не включены.')
            return True
        if any(_quiet(t, schedule['quiet_start'], schedule['quiet_end']) for t in intent['times'].values()):
            bridge.finish(session, iid, 'Выбранное время попадает в тихие часы. Брифинги не изменены.')
            return True
        document = {key: schedule[key] for key in FIELDS}
        document.update(enabled=True, report_times=sorted(intent['times'].values()))
        schedule = configure_locked(bridge.store, session, 'owner', document, schedule['version'],
            str(uuid5(NAMESPACE_URL, 'personal-briefing:' + iid)))
        times, weekday = intent['times'], intent['weekday']
    else:
        times, weekday = before.get('times', {}), before.get('weekday')
    doc = {'enabled': intent['enabled'], 'times': times, 'weekday': weekday,
           'attention_version': schedule['version'], 'schedule_hash': schedule_hash(schedule)}
    bridge.store.audit(session, EVENT, 'owner', profile=bridge.profile, version=before['version'] + 1,
        document=doc, document_hash=digest(doc), source_iid=iid)
    bridge.finish(session, iid, status(bridge, session))
    return True


def status(bridge, session):
    from .attention_schedule import current as attention
    schedule = attention(session)
    state = current(bridge, session, schedule)
    if not state['configured']:
        text = 'Автоматические персональные брифинги не настроены.'
    elif not state['enabled']:
        text = 'Автоматические персональные брифинги выключены.'
    elif state['stale']:
        text = 'Расписание изменено: персональные брифинги на паузе. Нужен новый выбор часов.'
    else:
        text = (f"Персональные брифинги · {schedule['timezone']}\nУтро {state['times']['morning']}; "
            f"вечер {state['times']['evening']}; неделя {DAYS[state['weekday']]} {state['times']['weekly']}.\n"
            'Просроченные более чем на 30 минут выпуски пропускаются.')
    return text + ('\nПример выбора: «Брифинги: утро 09:00, вечер 21:00, неделя вс 18:00». '
        'Выключить: «Брифинги: выключить». Критические технические оповещения сохраняются. '
        'Платный AI и чтение Google этим не включаются.')


def slot_time(slot, zone_name):
    local = datetime.fromisoformat(slot)
    if local.tzinfo is not None or slot != local.strftime('%Y-%m-%dT%H:%M'):
        raise Denied('personal_briefing_slot_invalid')
    zone = ZoneInfo(zone_name)
    moment = local.replace(tzinfo=zone)
    if (moment.astimezone(timezone.utc).astimezone(zone).replace(tzinfo=None) != local
            or moment.replace(fold=0).utcoffset() != moment.replace(fold=1).utcoffset()):
        return None
    return moment


def fresh(slot, schedule, now):
    moment = slot_time(slot, schedule['timezone'])
    return moment is not None and timedelta(0) <= now.astimezone(timezone.utc) - moment.astimezone(timezone.utc) <= timedelta(minutes=30)


def selection(bridge, session, schedule, now, slot):
    state = current(bridge, session, schedule)
    if not state['configured']:
        return None
    mode = None
    reason = 'personal_disabled'
    control = session.get(Control, 1)
    if state['enabled'] and state['stale']:
        reason = 'personal_stale'
    elif state['enabled'] and (control.halted or control.recovery):
        reason = 'personal_stopped'
    if state['enabled'] and not state['stale'] and not control.halted and not control.recovery:
        mode = next((key for key, value in state['times'].items() if value == slot[-5:]), None)
        if mode == 'weekly' and now.weekday() != state['weekday']:
            mode = None
        reason = 'personal_not_due'
        if slot_time(slot, schedule['timezone']) is None:
            mode, reason = None, 'personal_clock_invalid'
        elif not fresh(slot, schedule, now):
            mode, reason = None, 'personal_expired'
    return {'mode': mode, 'reason': reason, 'version': state['version']}


def render(bridge, session, mode):
    if mode == 'morning':
        from .personal_focus import render as focus
        return focus(bridge, session,
            'Google в автоматическом брифинге не запрашивается. Расписание: «Что у меня сегодня».',
            heading='Утренний брифинг · личные записи')
    from .personal_review import render as review
    return review(bridge, session, 'day' if mode == 'evening' else 'week')


def delivery_allowed(bridge, session, row):
    from .assistant_policy import assistant_only
    from .attention_schedule import NOTICE, current as attention, _quiet
    notice = session.scalar(select(Audit).where(Audit.event['kind'].as_string() == NOTICE,
        Audit.event['profile'].as_string() == bridge.profile, Audit.event['delivery_id'].as_string() == row.id,
        Audit.event['personal_briefing'].as_string().in_(MODES)).limit(1))
    if notice is None:
        return True
    schedule = attention(session)
    state = current(bridge, session, schedule)
    control = session.get(Control, 1)
    now = bridge.store.now(session)
    allowed = (assistant_only() and state['configured'] and state['enabled'] and not state['stale']
        and state['version'] == notice.event.get('briefing_version') and not control.halted and not control.recovery
        and schedule.get('enabled') and fresh(notice.event['slot'], schedule, now)
        and not _quiet(now.astimezone(ZoneInfo(schedule['timezone'])).strftime('%H:%M'),
                       schedule['quiet_start'], schedule['quiet_end']))
    if not allowed:
        row.state = 'CANCELLED'
        bridge.store.audit(session, 'owner_personal_briefing_cancelled', 'system', profile=bridge.profile,
            delivery_id=row.id, slot=notice.event['slot'])
    return bool(allowed)
