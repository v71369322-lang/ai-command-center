"""A decision and its reason over existing personal notes, not execution authority."""
import re
from datetime import datetime
from zoneinfo import ZoneInfo

from sqlalchemy import select

from .models import Audit, TelegramInbox
from .store import Denied, digest, canonical

RECORDED = 'personal_decision_recorded'


def parse(value):
    if value.lower() in {'мои решения', 'покажи решения', 'журнал решений'}:
        return {'action': 'decisions'}
    if not re.match(r'^решение\s*:', value, re.I):
        return None
    match = re.fullmatch(r'решение\s*:\s*(.+?)\s+причина\s*:\s*(.+)', value, re.I)
    if not match or len(re.findall(r'\bпричина\s*:', value, re.I)) != 1 or len(value) > 500:
        return {'action': 'invalid_decision'}
    decision, reason = match[1].strip(), match[2].strip()
    if not decision or not reason:
        return {'action': 'invalid_decision'}
    title = f'Решение: {decision}\nПричина: {reason}'
    if len(title) > 500:
        return {'action': 'invalid_decision'}
    return {'action': 'create', 'category': 'note', 'title': title,
            'decision_log': {'decision': decision, 'reason': reason}}


def record(bridge, session, row, intent, document):
    detail = intent.get('decision_log')
    if detail is None:
        return
    if (document['category'] != 'note' or document['status'] != 'active'
            or document['due_at'] is not None
            or document['title'] != f"Решение: {detail['decision']}\nПричина: {detail['reason']}"):
        raise Denied('personal_decision_binding_invalid')
    bridge.store.audit(session, RECORDED, 'owner', profile=bridge.profile,
        request_id=row.id, request_fingerprint=row.fingerprint, personal_version=1,
        document_hash=digest(document), decision=detail['decision'], reason=detail['reason'])


def render(bridge, session):
    from .personal_inbox import records
    from .project_inbox import history, PROJECTS
    from .attention_schedule import current
    anchors = list(session.scalars(select(Audit).where(
        Audit.event['kind'].as_string() == RECORDED,
        Audit.event['profile'].as_string() == bridge.profile).order_by(Audit.sequence).limit(1001)))
    if len(anchors) > 1000:
        raise Denied('personal_decision_history_limit')
    items = records(bridge, session, [a.event.get('request_id') for a in anchors])
    assigned, _ = history(session)
    zone = ZoneInfo(current(session).get('timezone', 'Europe/Moscow'))
    labels, found, seen = dict(PROJECTS), [], set()
    for anchor in anchors:
        e = anchor.event
        rid = e.get('request_id')
        source = session.get(TelegramInbox, rid) if isinstance(rid, str) else None
        if (not source or source.profile != bridge.profile or rid in seen
                or e.get('actor') != 'owner' or e.get('personal_version') != 1
                or source.fingerprint != e.get('request_fingerprint')
                or not all(isinstance(e.get(k), str) and e[k].strip() for k in ('decision', 'reason'))):
            raise Denied('personal_decision_history_invalid')
        seen.add(rid)
        title = f"Решение: {e['decision']}\nПричина: {e['reason']}"
        document = {'title': title, 'category': 'note', 'status': 'active', 'due_at': None}
        if len(title) > 500 or digest(document) != e.get('document_hash'):
            raise Denied('personal_decision_history_invalid')
        item = items.get(rid)
        # Ordinary note lifecycle stays authoritative: archive/reclassification
        # does not silently resurrect an old decision as the current version.
        if not item or item['category'] != 'note' or item['version'] != 1:
            continue
        if any(item[k] != value for k, value in document.items()):
            raise Denied('personal_decision_binding_invalid')
        project = labels.get(assigned.get(rid, {}).get('project_id'), 'Не распределён')
        recorded = datetime.fromisoformat(e['time']).astimezone(zone).strftime('%d.%m.%Y')
        found.append(f"№{rid.rsplit(':', 1)[1]} · записано {recorded} · {project}\n{title}")
    if not found:
        return ('Журнал решений пока пуст. Например: «Решение: отложить тестовый каталог. '
                'Причина: сначала закрыть текущие задачи».')
    chosen = []
    for entry in reversed(found[-5:]):
        candidate = 'Журнал решений:\n\n' + '\n\n'.join(reversed([*chosen, entry]))
        if len(canonical({'chat_id': bridge.owner, 'text': candidate}).encode()) > 7800:
            break
        chosen.append(entry)
    text = 'Журнал решений:\n\n' + '\n\n'.join(reversed(chosen))
    if len(found) > len(chosen):
        text += f'\n\nПоказаны последние {len(chosen)} решений из {len(found)}.'
    return text
