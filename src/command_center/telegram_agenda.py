"""Owner agenda reads; no provider HTTP while holding a store transaction."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import httpx

from .models import Control, TelegramInbox
from .store import Denied


def parse(value):
    from .personal_day_plan import parse as parse_plan
    from .assistant_policy import assistant_only
    if assistant_only():
        plan = parse_plan(value)
        if plan:
            return plan
    words = ' '.join(value.lower().strip().rstrip('?!.,').split())
    if words in {'обзор дня', 'мой день', 'что главное сегодня'}:
        return {'kind': 'calendar_agenda', 'period': 'today', 'focus': True}
    aliases = {'/agenda': 'today', '/agenda сегодня': 'today', '/agenda завтра': 'tomorrow',
        '/agenda неделя': 'week', 'расписание на сегодня': 'today',
        'что у меня сегодня': 'today', 'расписание на завтра': 'tomorrow',
        'что у меня завтра': 'tomorrow', 'расписание на неделю': 'week'}
    # Explicit read-only phrasings, not substring matching: a request to add or
    # move an event must never be silently interpreted as an agenda read.
    for day, period in (('сегодня', 'today'), ('завтра', 'tomorrow')):
        for phrase in (f'что у меня {day} в календаре', f'что у меня в календаре {day}',
                       f'покажи календарь на {day}', f'покажи расписание на {day}'):
            aliases[phrase] = period
    if words in aliases:
        return {'kind': 'calendar_agenda', 'period': aliases[words]}
    if words.split()[:1] == ['/agenda']:
        raise Denied('telegram_agenda_period_invalid')
    return None


def render(result):
    zone = ZoneInfo(result['timezone'])
    lines = ['Основной календарь Google · ' + result['timezone']]
    rows = result['events']
    malformed = False
    for row in rows[:15]:
        if row.get('status') == 'cancelled':
            continue
        title = row.get('summary', 'Без названия')
        if not isinstance(title, str):
            malformed = True
            continue
        title = ' '.join(title.split())[:120] or 'Без названия'
        try:
            start = row['start']
            if 'dateTime' in start:
                moment = datetime.fromisoformat(start['dateTime'])
                if moment.tzinfo is None:
                    raise ValueError()
                label = moment.astimezone(zone).strftime('%d.%m %H:%M')
            else:
                label = datetime.strptime(start['date'], '%Y-%m-%d').strftime('%d.%m') + ' · весь день'
        except (KeyError, TypeError, ValueError):
            malformed = True
            continue
        lines.append('• ' + label + ' — ' + title)
    if len(lines) == 1:
        lines.append('Событий за выбранный период не найдено.' if not malformed else
                     'Получены неполные записи; полное расписание показать не удалось.')
    elif malformed:
        lines.append('Некоторые неполные записи не показаны.')
    if result.get('truncated') or len(rows) > 15:
        lines.append('Показана часть событий. Полный список доступен в Google Calendar.')
    lines.append('Другие календари здесь не учитываются. События не изменены.')
    return '\n'.join(lines)


def reply(bridge, iid, intent, *, query=None):
    def pending(session):
        if query is not None:
            return query.pending(session)
        row = session.get(TelegramInbox, iid)
        if row.state == 'DONE':
            return False
        if row.state != 'RECEIVED':
            raise Denied('telegram_agenda_not_pending')
        return True

    def finish(session, text):
        if query is not None:
            query.finish(session, text)
        else:
            bridge.finish(session, iid, text)

    with bridge.store.transaction() as session:
        bridge.guard()
        bridge.store.check_audit(session)
        if not pending(session):
            return
        control = session.get(Control, 1)
        if intent.get('local_view') or intent.get('clarify'):
            from .voice_read_queries import local_render
            finish(session, local_render(bridge, session, intent))
            return
        if intent.get('planning') and not intent.get('window'):
            finish(session, 'Укажите интервал, который вы готовы выделить: '
                          '«План на завтра с 09:00 до 18:00» или «План на неделю с 10:00 до 17:00». '
                          'Рабочие часы не угадываются. Ничего не изменено.')
            return
        if bridge.calendar is None:
            text = 'Google Calendar ещё не подключён. События не изменены.'
            from .assistant_policy import assistant_only
            if assistant_only():
                if intent.get('focus'):
                    from .personal_focus import render as focus_render
                    text = focus_render(bridge, session, text)
                elif not intent.get('planning'):
                    from .personal_inbox import render as personal_render
                    text += '\n\n' + personal_render(bridge, session, period=intent['period'], limit=4)
                    text += '\n\n' + personal_render(bridge, session, 'reminder', period=intent['period'], limit=4)
            finish(session, text)
            return
        if control.halted or control.recovery:
            text = 'Внешнее чтение календаря на паузе. События не изменены.'
            from .assistant_policy import assistant_only
            if assistant_only() and intent.get('focus'):
                from .personal_focus import render as focus_render
                text = focus_render(bridge, session, text)
            finish(session, text)
            return
        epoch = control.epoch
        profile = bridge.calendar.profile
        zone = ZoneInfo(profile.timezone)
        today = bridge.store.now(session).astimezone(zone).replace(hour=0, minute=0, second=0, microsecond=0)
        start = today + timedelta(days=intent['period'] == 'tomorrow')
        end = start + timedelta(days=7 if intent['period'] == 'week' else 1)
    # No Control row/audit lock is held across the potentially slow Google request.
    try:
        result = bridge.calendar.agenda(start.isoformat(), end.isoformat())
        text = render(result)
        status = 'read'
    except (Denied, httpx.HTTPError):
        text = 'Не удалось получить актуальное расписание Google. Подключение требует проверки. События не изменены.'
        status = 'unavailable'
    with bridge.store.transaction() as session:
        bridge.guard()
        bridge.store.check_audit(session)
        if not pending(session):
            if query is not None:
                # The request happened even if the voice guard discards its result.
                bridge.store.audit(session, 'telegram_google_agenda_read', 'owner', profile=bridge.profile,
                                   inbox_id=iid, period=intent['period'], status='discarded',
                                   events_changed=False, model_called=False)
            return
        control = session.get(Control, 1)
        if control.halted or control.recovery or control.epoch != epoch:
            text = 'Режим работы изменился. Расписание не показано; события не изменены.'
            status = 'discarded'
        from .assistant_policy import assistant_only
        if assistant_only() and status != 'discarded':
            from .personal_inbox import render as personal_render
            # Keep provider errors explicit while still showing local owner records.
            if intent.get('planning') and status == 'read':
                from .personal_day_plan import render as plan_render
                text = plan_render(bridge, session, result, start, end, intent['window'])
            elif intent.get('focus'):
                from .personal_focus import render as focus_render
                text = focus_render(bridge, session, text)
            elif not intent.get('planning'):
                local = personal_render(bridge, session, period=intent['period'], limit=4)
                local += '\n\n' + personal_render(bridge, session, 'reminder', period=intent['period'], limit=4)
                if len(text) > 1800:
                    text = text[:1740] + '\nЧасть расписания; полный список в Google Calendar.'
                text += '\n\n' + local[:2100]
        finish(session, text)
        bridge.store.audit(session, 'telegram_google_agenda_read', 'owner', profile=bridge.profile,
                           inbox_id=iid, period=intent['period'], status=status,
                           events_changed=False, model_called=False)
