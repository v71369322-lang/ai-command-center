"""Finite read-only transcript dispatch in the existing Telegram poller/outbox."""
import re
from datetime import datetime
from zoneinfo import ZoneInfo

from sqlalchemy import select

from .models import Audit, Control, TelegramInbox
from .store import Denied, digest

QUEUED = 'telegram_voice_read_query_queued'
COMPLETED = 'telegram_voice_read_query_completed'


def parse(value):
    from .telegram_agenda import parse as agenda_parse
    from .personal_inbox import parse as personal_parse
    agenda = agenda_parse(value)
    if agenda:
        return agenda
    local = personal_parse(value)
    if local and local['action'] in {'list', 'deadline_view'}:
        return {'kind': 'calendar_agenda', 'period': 'today', 'local_view': local}
    words = ' '.join(value.casefold().split())
    planner = re.match(r'^план на (сегодня|завтра|неделю)\b', words)
    if planner:
        return {'kind': 'calendar_agenda', 'period': {'сегодня': 'today', 'завтра': 'tomorrow',
                'неделю': 'week'}[planner[1]], 'planning': True, 'window': None}
    if re.match(r'^(?:какие\b|что у меня\b|какой у меня\b)', words):
        return {'kind': 'calendar_agenda', 'period': 'today', 'clarify': True}
    return None


def local_render(bridge, session, intent):
    if intent.get('clarify'):
        return ('Я услышал вопрос, но не понял, какой список нужен. Спросите: '
                '«Какие задачи на завтра?», «Мои задачи» или «Что у меня завтра в календаре?». '
                'Вопрос не сохранён как новая задача.')
    view = intent['local_view']
    if view['action'] == 'deadline_view':
        from .personal_deadlines import render
        return render(bridge, session, view)
    from .personal_inbox import render
    return render(bridge, session, view['category'], **{k: view[k] for k in
                  ('project_id', 'status', 'undated') if k in view})


def queue(bridge, session, proposal, *, owner_iid=None):
    intent = parse(proposal['text'])
    if intent is None:
        return False
    control = session.get(Control, 1)
    key = proposal['proposal_id']
    existing = session.scalar(select(Audit).where(Audit.event['kind'].as_string() == QUEUED,
        Audit.event['profile'].as_string() == bridge.profile,
        Audit.event['proposal_id'].as_string() == key))
    if existing and any(existing.event.get(k) != v for k, v in
            {'intent': intent, 'text_hash': proposal['text_hash'],
             'voice_inbox_id': proposal['voice_inbox_id'], 'voice_fingerprint': proposal['voice_fingerprint']}.items()):
        raise Denied('voice_read_query_conflict')
    if not existing:
        bridge.store.audit(session, QUEUED, 'owner' if owner_iid else 'transcriber',
            profile=bridge.profile, proposal_id=key, voice_inbox_id=proposal['voice_inbox_id'],
            voice_fingerprint=proposal['voice_fingerprint'], text_hash=proposal['text_hash'],
            intent=intent, intent_hash=digest(intent), epoch=control.epoch, owner_inbox_id=owner_iid)
    return True


class Query:
    def __init__(self, bridge, queued):
        self.bridge, self.queued = bridge, queued

    def pending(self, session):
        from .telegram_voice_transcripts import PROPOSED, CORRECTED, DECIDED, ACCEPTED
        bridge, e = self.bridge, self.queued
        done = session.scalar(select(Audit.sequence).where(Audit.event['kind'].as_string() == COMPLETED,
            Audit.event['profile'].as_string() == bridge.profile,
            Audit.event['proposal_id'].as_string() == e['proposal_id']).limit(1))
        if done:
            return False
        if e.get('revision') != bridge.store.settings.source_revision:
            self.finish(session, 'Версия помощника изменилась. Повторите голосовой вопрос.', status='discarded')
            return False
        record = session.scalar(select(Audit).where(
            Audit.event['kind'].as_string().in_((PROPOSED, CORRECTED)),
            Audit.event['profile'].as_string() == bridge.profile,
            Audit.event['proposal_id'].as_string() == e['proposal_id']))
        p = record.event if record else {}
        source = session.get(TelegramInbox, e.get('voice_inbox_id'))
        from .telegram_voice_requests import INTAKE
        anchor = session.scalar(select(Audit.sequence).where(Audit.event['kind'].as_string() == INTAKE,
            Audit.event['profile'].as_string() == bridge.profile,
            Audit.event['inbox_id'].as_string() == e.get('voice_inbox_id')).limit(1))
        if (not source or not anchor
                or source.profile != bridge.profile or source.state != 'DONE'
                or source.intent.get('kind') != 'voice_request'
                or source.fingerprint != digest(source.intent) or source.fingerprint != e.get('voice_fingerprint')
                or p.get('voice_inbox_id') != source.id or p.get('voice_fingerprint') != source.fingerprint
                or p.get('text_hash') != e.get('text_hash') or p.get('text_hash') != digest(p.get('text'))
                or e.get('intent_hash') != digest(e.get('intent')) or parse(p['text']) != e['intent']
                or type(e.get('epoch')) is not int):
            raise Denied('voice_read_query_binding_invalid')
        bridge.check_text(p['text'])
        if e.get('owner_inbox_id') is not None:
            owner = session.get(TelegramInbox, e['owner_inbox_id'])
            if (e.get('actor') != 'owner' or not owner or owner.profile != bridge.profile or owner.state != 'DONE'
                    or owner.intent.get('kind') != 'voice_confirm' or owner.intent.get('confirm') is not True
                    or owner.intent.get('proposal_id') != e['proposal_id'] or owner.fingerprint != digest(owner.intent)
                    or not session.scalar(select(Audit.sequence).where(
                        Audit.event['kind'].as_string() == 'telegram_update_received',
                        Audit.event['actor'].as_string() == 'owner',
                        Audit.event['profile'].as_string() == bridge.profile,
                        Audit.event['update_id'].as_string() == owner.id.removeprefix(bridge.profile + ':'),
                        Audit.event['intent_hash'].as_string() == owner.fingerprint).limit(1))
                    or not session.scalar(select(Audit.sequence).where(
                        Audit.event['kind'].as_string() == DECIDED,
                        Audit.event['profile'].as_string() == bridge.profile,
                        Audit.event['proposal_id'].as_string() == e['proposal_id'],
                        Audit.event['confirmed'].as_boolean().is_(True)).limit(1))):
                raise Denied('voice_read_query_owner_binding_invalid')
        elif (e.get('actor') != 'transcriber' or record.event['kind'] != PROPOSED or record.event.get('actor') != 'transcriber'
                or record.event.get('revision') != bridge.store.settings.source_revision):
            raise Denied('voice_read_query_transcriber_binding_invalid')
        closed = session.scalar(select(Audit.sequence).where(
            Audit.event['kind'].as_string().in_((ACCEPTED, CORRECTED)),
            Audit.event['profile'].as_string() == bridge.profile,
            Audit.event['voice_inbox_id'].as_string() == source.id,
            Audit.sequence > record.sequence).limit(1))
        if closed:
            self.finish(session, 'Текст уже обработан или исправлен. Повторный ответ не создан.', status='discarded')
            return False
        control = session.get(Control, 1)
        from .attention_schedule import current
        timezone = current(session).get('timezone')
        now = bridge.store.now(session)
        stale = ((now - datetime.fromisoformat(e['time'])).total_seconds() > 900
                 or bool(timezone and source.created_at.astimezone(ZoneInfo(timezone)).date()
                         != now.astimezone(ZoneInfo(timezone)).date()))
        if control.halted or control.recovery or control.epoch != e['epoch'] or stale:
            self.finish(session, 'Режим работы изменился. Голосовой вопрос не выполнен; повторите его.', status='discarded')
            return False
        return True

    def finish(self, session, text, *, status='answered'):
        bridge, e = self.bridge, self.queued
        delivery = bridge.enqueue(session, 'voice-read-answer:' + e['proposal_id'], text)
        bridge.store.audit(session, COMPLETED, 'system', profile=bridge.profile,
            proposal_id=e['proposal_id'], voice_inbox_id=e['voice_inbox_id'], text_hash=e['text_hash'],
            delivery_id=delivery, status=status, task_created=False, project_selected=False,
            events_changed=False, model_called=False)


def pending_query(profile):
    """Scheduling hint only; Query.pending still proves authority before a read."""
    done = select(Audit.event['proposal_id'].as_string()).where(
        Audit.event['kind'].as_string() == COMPLETED, Audit.event['profile'].as_string() == profile)
    return select(Audit).where(Audit.event['kind'].as_string() == QUEUED,
        Audit.event['profile'].as_string() == profile,
        Audit.event['proposal_id'].as_string().not_in(done)).order_by(Audit.sequence).limit(1)


def collect(bridge):
    from .assistant_policy import assistant_only
    if not assistant_only():
        return
    with bridge.store.transaction() as session:
        bridge.guard()
        row = session.scalar(pending_query(bridge.profile))
        if row is None:
            return
        bridge.store.check_audit(session)
        query = Query(bridge, dict(row.event))
        if query.queued['intent'].get('local_view') or query.queued['intent'].get('clarify'):
            # No external I/O: verify the existing Query authority and commit its
            # local answer under this same audited Control lock. Calendar reads
            # still use reply's independent before/after-network transactions.
            bridge.guard()
            if query.pending(session):
                query.finish(session, local_render(bridge, session, query.queued['intent']))
            return True
    from .telegram_agenda import reply
    reply(bridge, query.queued['voice_inbox_id'], query.queued['intent'], query=query)
    return True
