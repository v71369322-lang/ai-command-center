"""Telegram intents reuse F1 authority; external transport is separately scoped."""
from datetime import timedelta
import hashlib
import json
import re
import secrets
from uuid import UUID, uuid5, NAMESPACE_URL

import httpx
from sqlalchemy import select, func, and_, or_

from .api import Command
from .latency import profile, stage, timed
from .models import TelegramInbox, TelegramDelivery, TelegramCard, Control, Audit, Task
from .store import Denied, canonical, digest
from .telegram_requests import capture_receipt, request_reply
from .telegram_menu import BUTTONS, keyboard
from .telegram_transport import ConfiguredTelegramHTTP, token_fingerprint
from .telegram_experiment_scope import RecoveryBridge, key as experiment_key


class MockTelegramHTTP:
    """Documented Bot API method shapes through MockTransport ONLY."""
    def __init__(self, transport):
        if not isinstance(transport, httpx.MockTransport):
            raise ValueError('telegram_live_transport_disabled')
        self.client = httpx.Client(transport=transport, timeout=5, trust_env=False,
                                  base_url='https://api.telegram.org/bot123456789:PUBLIC_SYNTHETIC_FIXTURE/')

    def call(self, method, body):
        if method not in {'getUpdates', 'sendMessage'}:
            raise ValueError('telegram_method_forbidden')
        response = self.client.post(method, json=body)
        if len(response.content) > 65536:
            raise ValueError('telegram_response_too_large')
        response.raise_for_status()
        value = response.json()
        if value.get('ok') is not True or 'result' not in value:
            raise ValueError('telegram_response_invalid')
        return value['result']

    def close(self):
        self.client.close()


class TelegramBridge:
    def __init__(self, store, client, owner_id, *, calendar=None, calendar_writer=None):
        if (type(owner_id) is not int or not 0 < owner_id < 2**52
                or not isinstance(client, (MockTelegramHTTP, ConfiguredTelegramHTTP))):
            raise ValueError('synthetic_private_owner_binding_required')
        self.store, self.client, self.owner = store, client, owner_id
        from .google_calendar_access import PersonalCalendarHTTP
        from .google_script_calendar import ScriptCalendarHTTP
        if calendar is not None and (not isinstance(calendar, (PersonalCalendarHTTP, ScriptCalendarHTTP))
                or calendar.profile.owner_id != owner_id
                or calendar.profile.source_revision != store.settings.source_revision):
            raise Denied('telegram_calendar_connection_scope_mismatch')
        self.calendar = calendar
        from .google_script_calendar_write import ScriptWriteHTTP
        if calendar_writer is not None and (not isinstance(calendar_writer, ScriptWriteHTTP)
                or calendar_writer.profile.owner_id != owner_id
                or calendar_writer.profile.source_revision != store.settings.source_revision):
            raise Denied('telegram_calendar_write_scope_mismatch')
        self.calendar_writer = calendar_writer
        self.profile = digest({'owner': owner_id, 'revision': store.settings.source_revision, 'mode': 'http_mock'})
        if isinstance(client, ConfiguredTelegramHTTP):
            if client.owner != owner_id or client.revision != store.settings.source_revision:
                raise Denied('telegram_connection_scope_mismatch')
            # Stable across code/credential rotation: remote Update IDs must not
            # be treated as new work when the application is upgraded.
            self.profile = digest({'owner': owner_id, 'bot_id': client.bot_id, 'mode': client.mode})

    def guard(self):
        if isinstance(self.client, ConfiguredTelegramHTTP):
            self.client.check_enabled()
            if getattr(self.client, 'runtime_guard', None):
                self.client.runtime_guard()

    def enqueue(self, session, key, text, markup=None):
        oid = digest({'profile': self.profile, 'event': key})
        if not session.get(TelegramDelivery, oid):
            if session.scalar(select(func.count()).select_from(TelegramDelivery)) >= 1000:
                raise Denied('telegram_delivery_capacity')
            body = {'chat_id': self.owner, 'text': text}
            if markup:
                body['reply_markup'] = markup
            session.add(TelegramDelivery(id=oid, profile=self.profile, body=body, state='NEW'))
            session.flush()
            self.store.audit(session, 'telegram_delivery_queued', 'system', delivery_id=oid, request_hash=digest(body))
        return oid

    @staticmethod
    def card_binding(card):
        return digest({k: getattr(card, k) for k in ('profile', 'delivery_id', 'task_id', 'version',
            'payload_hash', 'epoch', 'revision')} | {'expires_at': card.expires_at.isoformat()})

    def normalize(self, update):
        if not isinstance(update, dict) or len(json.dumps(update).encode()) > 8192:
            raise Denied('telegram_update_size_or_type')
        uid = update.get('update_id')
        if type(uid) is not int or not 0 <= uid < 2**53:
            raise Denied('telegram_update_id_invalid')
        callback = update.get('callback_query')
        if callback is not None and not isinstance(callback, dict):
            raise Denied('telegram_callback_invalid')
        message = callback.get('message') if isinstance(callback, dict) else update.get('message')
        sender = callback.get('from') if isinstance(callback, dict) else (
            message.get('from') if isinstance(message, dict) else None)
        chat = message.get('chat') if isinstance(message, dict) else None
        if (not isinstance(message, dict) or not isinstance(sender, dict) or not isinstance(chat, dict)
                or type(sender.get('id')) is not int or sender['id'] != self.owner
                or sender.get('is_bot') is not False
                or type(chat.get('id')) is not int or chat['id'] != self.owner or chat.get('type') != 'private'
                or 'forward_origin' in message or 'sender_chat' in message):
            raise Denied('telegram_owner_private_chat_required')
        if callback is not None:
            token = callback.get('data', '')
            if (not isinstance(token, str) or type(message.get('message_id')) is not int
                    or message['message_id'] <= 0):
                raise Denied('telegram_callback_invalid')
            if token.startswith('af:'):
                from .telegram_attachment_retrieval import number
                intent = {'kind': 'attachment_get', 'number': number(token[3:])}
            elif token.startswith('pj:'):
                from .telegram_project_picker import parse_callback
                intent = parse_callback(token) | {'message_id': message['message_id']}
            elif token.startswith('rs:'):
                from .telegram_control import parse_callback
                intent = parse_callback(token) | {'message_id': message['message_id']}
            elif token.startswith(('fx:', 'rx:')):
                from .telegram_experiment_authorize import parse_callback
                intent = parse_callback(token) | {'message_id': message['message_id']}
            elif token.startswith('pa:'):
                from .telegram_planning_authorize import parse_callback
                intent = parse_callback(token) | {'message_id': message['message_id']}
            elif token.startswith('pc:'):
                from .telegram_plan_acceptance import parse_callback
                intent = parse_callback(token) | {'message_id': message['message_id']}
            elif token.startswith('cg:'):
                from .telegram_code_generation import parse_callback
                intent = parse_callback(token) | {'message_id': message['message_id']}
            elif token.startswith('ca:'):
                from .telegram_coding_approval import parse_callback
                intent = parse_callback(token) | {'message_id': message['message_id']}
            elif token.startswith('cl:'):
                from .telegram_calendar import parse_callback
                intent = parse_callback(token) | {'message_id': message['message_id']}
            elif token.startswith('mi:'):
                from .mixed_review import parse_callback
                intent = parse_callback(token) | {'message_id': message['message_id']}
            elif token.startswith('vr:'):
                from .telegram_voice_transcripts import parse_callback
                intent = parse_callback(token) | {'message_id': message['message_id']}
            else:
                if not re.fullmatch(r'tg:[A-Za-z0-9_-]{32}', token):
                    raise Denied('telegram_callback_invalid')
                intent = {'kind': 'approve', 'card': hashlib.sha256(token[3:].encode()).hexdigest(),
                          'message_id': message['message_id']}
            if isinstance(self.client, ConfiguredTelegramHTTP):
                query_id = callback.get('id')
                if (not isinstance(query_id, str) or not 1 <= len(query_id) <= 128
                        or self.client.sensitive(query_id)):
                    raise Denied('telegram_callback_invalid')
                intent['callback_query_id'] = query_id
            return str(uid), intent
        value = message.get('text')
        if value is None and ('photo' in message or 'document' in message):
            from .telegram_attachments import parse_message, summary
            sensitive = self.client.sensitive if isinstance(self.client, ConfiguredTelegramHTTP) else lambda _: False
            try:
                attachment = parse_message(message, sensitive)
                self.check_text(summary(attachment))
            except (Denied, UnicodeError):
                # Fixed receipt only: rejected captions/file references never reach the database or reply.
                return str(uid), {'kind': 'attachment_rejected'}
            return str(uid), attachment
        if value is None and 'voice' in message:
            sensitive = self.client.sensitive if isinstance(self.client, ConfiguredTelegramHTTP) else lambda _: False
            if message.get('caption') == '/calendar':
                from .telegram_calendar_voice import parse_message
            else:
                from .telegram_voice_requests import parse_message
            return str(uid), parse_message(message, sensitive)
        self.check_text(value)
        from .telegram_voice_transcripts import parse_edit
        voice_edit = parse_edit(message)
        if voice_edit:
            return str(uid), voice_edit
        value = dict(BUTTONS).get(value, value)
        from .telegram_agenda import parse as parse_agenda
        agenda = parse_agenda(value)
        if agenda:
            return str(uid), agenda
        if value.startswith('/demo '):
            try:
                payload = Command(kind='approved_render', values={'request': value[6:]}).model_dump()
            except ValueError:
                raise Denied('telegram_demo_scope_invalid') from None
            return str(uid), {'kind': 'demo', 'payload': payload}
        if value.startswith('/cancel '):
            try:
                task_id = str(UUID(value[8:]))
            except ValueError:
                raise Denied('telegram_task_id_invalid') from None
            return str(uid), {'kind': 'cancel', 'task_id': task_id}
        if value == '/stop':
            return str(uid), {'kind': 'stop'}
        if value == '/resume':
            return str(uid), {'kind': 'resume_request'}
        if value.split()[:1] == ['/resume']:
            raise Denied('telegram_resume_arguments_forbidden')
        if value == '/tasks':
            return str(uid), {'kind': 'tasks'}
        if value == '/readiness':
            return str(uid), {'kind': 'readiness'}
        recovery_commands = {'/recovery': 'recovery', '/prepare_recovery': 'prepare_recovery',
                             '/authorize_recovery': 'recovery_authorize_request',
                             '/cancel_recovery': 'cancel_recovery', '/watch_recovery': 'watch_recovery',
                             '/unwatch_recovery': 'unwatch_recovery'}
        if value in recovery_commands:
            return str(uid), {'kind': recovery_commands[value]}
        if value.split()[:1] and value.split()[0] in recovery_commands:
            raise Denied('telegram_recovery_arguments_forbidden')
        if value == '/experiment':
            return str(uid), {'kind': 'experiment'}
        if value == '/prepare_experiment':
            return str(uid), {'kind': 'prepare_experiment'}
        if value == '/authorize_experiment':
            return str(uid), {'kind': 'experiment_authorize_request'}
        if value.split()[:1] == ['/authorize_experiment']:
            raise Denied('telegram_experiment_authorize_arguments_forbidden')
        if value.split()[:1] == ['/prepare_experiment']:
            raise Denied('telegram_experiment_prepare_arguments_forbidden')
        if value == '/cancel_experiment':
            return str(uid), {'kind': 'cancel_experiment'}
        if value.split()[:1] == ['/cancel_experiment']:
            raise Denied('telegram_experiment_cancel_arguments_forbidden')
        if value in {'/watch_experiment', '/unwatch_experiment'}:
            return str(uid), {'kind': value[1:]}
        if value.split()[:1] in [['/watch_experiment'], ['/unwatch_experiment']]:
            raise Denied('telegram_experiment_watch_arguments_forbidden')
        if value.split()[:1] == ['/experiment']:
            raise Denied('telegram_experiment_arguments_forbidden')
        if value.split()[:1] == ['/readiness']:
            raise Denied('telegram_readiness_arguments_forbidden')
        if value in {'/coding_demo', '/coding_plan'}:
            return str(uid), {'kind': value[1:]}
        if value.split()[:1] in [['/coding_demo'], ['/coding_plan']]:
            raise Denied('telegram_coding_fixed_scope_required')
        if value == '/requests':
            return str(uid), {'kind': 'requests'}
        if value.split()[:1] == ['/requests']:
            from .project_inbox import IDS
            parts = value.split()
            if len(parts) != 2 or parts[1] not in IDS | {'all', 'unassigned'}:
                raise Denied('telegram_project_filter_invalid')
            return str(uid), {'kind': 'requests', 'project': parts[1]}
        if value == '/projects':
            return str(uid), {'kind': 'projects'}
        if value.split()[:1] == ['/queue']:
            from .request_preparation import telegram_parse
            return str(uid), telegram_parse(value)
        if value.split()[:1] == ['/project']:
            from .project_catalog import IDS
            parts = value.split()
            if len(parts) != 2 or parts[1] not in IDS:
                raise Denied('telegram_project_reference_invalid')
            return str(uid), {'kind': 'project', 'project_id': parts[1]}
        if value in {'/voice', '/system'}:
            return str(uid), {'kind': value[1:]}
        if value.split()[:1] in [['/voice'], ['/system']]:
            raise Denied('telegram_query_arguments_forbidden')
        if value == '/calendar' or value.split()[:1] == ['/calendar']:
            from .telegram_calendar import parse_command
            return str(uid), parse_command(value)
        attention_commands = {'/attention': 'attention', '/reminders': 'reminders'}
        if value in attention_commands:
            return str(uid), {'kind': attention_commands[value]}
        if value.split()[:1] and value.split()[0] in attention_commands:
            raise Denied('telegram_attention_arguments_forbidden')
        if value.split()[:1] == ['/review']:
            parts = value.split()
            if (len(parts) != 2 or not re.fullmatch(r'0|[1-9][0-9]{0,15}', parts[1])
                    or int(parts[1]) >= 2**53):
                raise Denied('telegram_review_reference_invalid')
            return str(uid), {'kind': 'request_review', 'number': parts[1]}
        if value.split()[:1] == ['/plan_edit']:
            parts = value.split()
            from .telegram_manual_plan import number
            if len(parts) != 2:
                raise Denied('telegram_manual_plan_arguments_invalid')
            number(parts[1], 2**53-1)
            return str(uid), {'kind': 'manual_plan_template', 'number': parts[1]}
        if value.split()[:1] == ['/plan_prepare']:
            parts = value.split()
            if (len(parts) != 2 or not re.fullmatch(r'0|[1-9][0-9]{0,15}', parts[1])
                    or int(parts[1]) >= 2**53):
                raise Denied('telegram_plan_preparation_reference_invalid')
            return str(uid), {'kind': 'plan_prepare', 'number': parts[1]}
        if value.split()[:1] in (['/plan_accept'], ['/plan_acceptance']):
            parts = value.split()
            if (len(parts) != 2 or not re.fullmatch(r'0|[1-9][0-9]{0,15}', parts[1]) or int(parts[1]) >= 2**53):
                raise Denied('plan_content_command_invalid')
            return str(uid), {'kind': 'plan_accept_request' if parts[0] == '/plan_accept' else 'plan_accept_status', 'number': parts[1]}
        if value.split()[:1] == ['/coding_prepare']:
            from .telegram_coding_preparation import parse
            return str(uid), parse(value)
        if value.split()[:1] in (['/coding_authorize'], ['/coding_status']):
            from .telegram_coding_approval import parse
            return str(uid), parse(value)
        if value.split()[:1] == ['/code_authorize']:
            from .telegram_code_generation import parse
            return str(uid), parse(value)
        if value.split()[:1] == ['/develop']:
            parts = value.split()
            if len(parts) != 2 or not re.fullmatch(r'0|[1-9][0-9]{0,15}', parts[1]) or int(parts[1]) >= 2**53:
                raise Denied('develop_request_number_required')
            return str(uid), {'kind': 'develop', 'number': parts[1]}
        if value.split()[:1] == ['/plan_authorize']:
            parts = value.split()
            if (len(parts) != 2 or not re.fullmatch(r'0|[1-9][0-9]{0,15}', parts[1])
                    or int(parts[1]) >= 2**53):
                raise Denied('telegram_plan_authorization_reference_invalid')
            return str(uid), {'kind': 'plan_authorize_request', 'number': parts[1]}
        if value.split()[:1] == ['/draft_plan']:
            from .telegram_manual_plan import parse
            return str(uid), parse(value)
        if value.split()[:1] == ['/connection']:
            from .project_catalog import IDS
            parts = value.split()
            if len(parts) > 2 or len(parts) == 2 and parts[1] not in IDS:
                raise Denied('telegram_project_connection_invalid')
            return str(uid), {'kind': 'project_connection',
                              'project_id': parts[1] if len(parts) == 2 else None}
        from .telegram_project_setup import COMMANDS as setup_commands, parse as parse_setup
        if value.split()[:1] and value.split()[0] in setup_commands:
            return str(uid), parse_setup(value)
        if value == '/plan':
            return str(uid), {'kind': 'help'}
        if value.split()[:1] == ['/plan']:
            from .telegram_plan_review import MAX_PAGES
            from .request_plan_store import MAX_PROPOSALS
            parts = value.split()
            version, page = (parts[2], parts[3]) if len(parts) == 4 else ('1', '1')
            if (len(parts) not in {2, 4} or not re.fullmatch(r'0|[1-9][0-9]{0,15}', parts[1])
                    or int(parts[1]) >= 2**53 or not re.fullmatch(r'[1-9][0-9]?', page)
                    or int(page) > MAX_PAGES or not re.fullmatch(r'[1-9][0-9]{0,2}', version)
                    or int(version) > MAX_PROPOSALS):
                raise Denied('telegram_plan_reference_invalid')
            return str(uid), {'kind': 'plan_review', 'number': parts[1], 'page': int(page),
                             'version': int(version) if len(parts) == 4 else None}
        if value.startswith('/assign '):
            from .project_inbox import IDS
            parts = value.split()
            if (len(parts) != 4 or not re.fullmatch(r'0|[1-9][0-9]{0,15}', parts[1])
                    or int(parts[1]) >= 2**53 or parts[2] not in IDS | {'none'}
                    or not re.fullmatch(r'0|[1-9][0-9]{0,3}', parts[3]) or int(parts[3]) > 1000):
                raise Denied('telegram_project_assignment_invalid')
            return str(uid), {'kind': 'assign', 'number': parts[1],
                             'project_id': None if parts[2] == 'none' else parts[2], 'version': int(parts[3])}
        file_match = re.fullmatch(r'(?:/file |[Пп]ришли файл\s*№?\s*)([0-9]+)', value)
        if file_match:
            from .telegram_attachment_retrieval import number
            return str(uid), {'kind': 'attachment_get', 'number': number(file_match[1])}
        if value.startswith('/request '):
            number = value[9:]
            if not re.fullmatch(r'0|[1-9][0-9]{0,15}', number) or int(number) >= 2**53:
                raise Denied('telegram_request_number_invalid')
            return str(uid), {'kind': 'request', 'number': number}
        if value.split()[:1] and value.split()[0] in {'/archive_request', '/restore_request'}:
            parts = value.split()
            if (len(parts) != 2 or not re.fullmatch(r'0|[1-9][0-9]{0,15}', parts[1])
                    or int(parts[1]) >= 2**53):
                raise Denied('telegram_request_lifecycle_reference_invalid')
            return str(uid), {'kind': value[1:value.index('_request')] + '_request', 'number': parts[1]}
        if value.startswith('/status '):
            try:
                task_id = str(UUID(value[8:]))
            except ValueError:
                raise Denied('telegram_task_id_invalid') from None
            return str(uid), {'kind': 'status', 'task_id': task_id}
        if value in {'/start', '/help', '/menu', '/status', '/request', '/assign'}:
            return str(uid), {'kind': 'help'}
        if value.startswith('/task '):
            captured = value[6:]
            if not captured.strip():
                raise Denied('telegram_empty_request')
            return str(uid), {'kind': 'capture', 'text': captured}
        if value.startswith('/'):
            return str(uid), {'kind': 'unknown_command'}
        captured = value
        if not captured.strip():
            raise Denied('telegram_empty_request')
        return str(uid), {'kind': 'capture', 'text': captured}

    def check_text(self, value):
        """Same limits and secret guard for incoming text and stored previews."""
        if not isinstance(value, str) or not 1 <= len(value.encode()) <= 2000:
            raise Denied('telegram_text_only')
        known = [*self.store.settings.identities.values(), self.store.settings.redis_password,
                 self.store.settings.database_url.password]
        if (any(v and v in value for v in known)
                or (isinstance(self.client, ConfiguredTelegramHTTP) and self.client.sensitive(value))
                or re.search(r'PRIVATE KEY|\bsk-[A-Za-z0-9_-]{20,}|\bgh[pousr]_[A-Za-z0-9]{20,}|\b[0-9]{6,20}:[A-Za-z0-9_-]{30,128}', value)):
            raise Denied('telegram_secret_content_forbidden')

    def finish(self, session, iid, text, markup=None):
        self.guard()
        self.store.check_audit(session)
        row = session.get(TelegramInbox, iid)
        if row.state == 'DONE':
            raise Denied('telegram_update_already_committed')
        row.state = 'DONE'
        return self.enqueue(session, iid + ':reply', text, markup)

    @timed('telegram.update')
    def receive(self, update):
        self.guard()
        update_id, intent = self.normalize(update)
        from .assistant_policy import assistant_only, PERSONAL_INTENTS
        if assistant_only() and intent['kind'] not in PERSONAL_INTENTS:
            intent = {'kind': 'assistant_disabled', 'disabled_intent_hash': digest(intent)}
        local_read = None
        if assistant_only() and intent['kind'] == 'capture':
            from .telegram_local_reads import parse as local_query
            local_read = local_query(intent['text'])
        iid = self.profile + ':' + update_id
        with self.store.transaction() as session:
            self.store.check_audit(session)
            row = session.get(TelegramInbox, iid)
            if row:
                if row.fingerprint != digest(intent):
                    raise Denied('telegram_update_reused_with_different_content')
                if row.state in {'DONE', 'NEEDS_PLANNING', 'ARCHIVED'}:
                    return {'inbox_id': iid, 'state': row.state, 'task_id': row.task_id}
            else:
                admission = {}
                if intent['kind'] == 'code_authorize_request':
                    from .telegram_code_generation import binding
                    admission['code_review_pin'] = binding(self, session, intent['task'])
                if intent['kind'] == 'develop':
                    from .telegram_code_workflow import intake
                    admission['code_workspace_pin'] = intake(self, session, intent['number'])
                if intent['kind'] == 'coding_authorize_request':
                    from .telegram_coding_approval import binding
                    admission['coding_task_review_pin'] = binding(self, session, intent['task'])
                if intent['kind'] == 'coding_prepare' and intent['scope'] is not None:
                    from .plan_acceptance import read_locked
                    rid = self.profile + ':' + intent['number']
                    accepted = None
                    if session.get(TelegramInbox, rid) is not None:
                        try:
                            accepted = read_locked(self.store, session, rid)
                        except Denied as error:
                            if str(error) != 'plan_acceptance_command_center_only':
                                raise
                    admission['coding_acceptance_digest'] = (accepted['receipt']['snapshot_digest']
                        if accepted and accepted['state'] == 'CURRENT' else None)
                if intent['kind'] == 'coding_demo':
                    control = session.get(Control, 1)
                    if control.halted or control.recovery:
                        raise Denied('control_blocked')
                    admission = {'admission_epoch': control.epoch,
                                 'expires_at': (self.store.now(session) + timedelta(seconds=120)).isoformat()}
                scope = RecoveryBridge(self) if 'recovery' in intent['kind'] else self
                if intent['kind'] in {'cancel_experiment', 'cancel_recovery'}:
                    from .telegram_experiment_cancel import bind
                    admission[experiment_key(scope, 'experiment_cancel_binding')] = bind(scope, session)
                if intent['kind'] in {'prepare_experiment', 'prepare_recovery'}:
                    from .telegram_experiment_prepare import bind
                    admission = {'admission_epoch': session.get(Control, 1).epoch,
                                 experiment_key(scope, 'experiment_prepare_binding'): bind(scope, session)}
                if session.scalar(select(func.count()).select_from(TelegramInbox)) >= 1000:
                    raise Denied('telegram_inbox_capacity')
                row = TelegramInbox(id=iid, profile=self.profile, fingerprint=digest(intent), intent=intent,
                                    state='RECEIVED', created_at=self.store.now(session))
                session.add(row)
                self.store.audit(session, 'telegram_update_received', 'owner', update_id=update_id, profile=self.profile,
                                 intent_hash=digest(intent), **admission)
                if local_read is not None:
                    # A new, authenticated local read needs no external I/O or
                    # second admission. Full history was verified above and the
                    # same Control lock still covers intake, render and outbox.
                    # Existing RECEIVED rows retain normal recovery/source checks.
                    self.guard()
                    from .calendar_dialogue import handle_locked
                    if handle_locked(self, session, iid, intent['text']):
                        raise Denied('telegram_local_read_dispatch_changed')
                    from .voice_read_queries import local_render
                    reply = local_render(self, session, local_read)
                    self.guard()
                    row.state = 'DONE'
                    self.enqueue(session, iid + ':reply', reply)
                    return {'inbox_id': iid, 'state': row.state, 'task_id': None}
        return self._apply_pending(iid, intent)

    def _apply_pending(self, iid, intent):
        from .assistant_policy import assistant_only, PERSONAL_INTENTS
        if assistant_only() and (intent['kind'] not in PERSONAL_INTENTS or intent['kind'] == 'assistant_disabled'):
            with self.store.transaction() as session:
                return self.finish(session, iid, 'Функции AI-разработчика отключены. '
                                   'Jarvis сохраняет поручения, идеи и заметки; код и серверы обслуживает Codex.')
        if assistant_only() and intent['kind'] == 'help':
            with self.store.transaction() as session:
                return self.finish(session, iid, 'Jarvis: отправьте текстовое или голосовое поручение. '
                                   'Например: «Купить упаковку», «Идея: новая коробка», '
                                   '«Напомни завтра в 11 позвонить поставщику». '
                                   'Спросите «мои задачи», «мои идеи», «мои напоминания» или «что у меня сегодня?». '
                                   '«Обзор дня» покажет активные дела и календарь; '
                                   '«Итоги дня» и «Недельный обзор» покажут изменения задач. '
                                   '«Какая у меня нагрузка?» покажет незавершённые дела по проектам. '
                                   '«Направления по кондитерской» — CRM, маркетинг, финансы и общие; '
                                   '«Все задачи по автосервису» — открытые дела по страницам. '
                                   'Найти сохранённое: «Найди в памяти: каталог». '
                                   '«Мои брифинги» — расписание; «Предпросмотр утреннего брифинга» — пример. '
                                   '«Приоритет №123: высокий» изменит порядок дел. '
                                   '«Срок задачи №123: завтра» задаст дату без уведомления; '
                                   '«Задачи на сегодня» и «Просроченные задачи» покажут сроки. '
                                   '«Длительность №123: 30 минут» сохранит вашу оценку; '
                                   '«Нагрузка на сегодня: 120 минут» сравнит задачи с вашим бюджетом и резервом. '
                                   'Сохранённые запросы: /requests; проекты: /projects. '
                                   'Фото и документы сохраняются как ссылки на оригиналы в Telegram; '
                                   'содержимое пока не читается. '
                                   'Разработка и платные AI-вызовы не включены.')
        self.guard()
        kind = intent['kind']
        scope = RecoveryBridge(self) if 'recovery' in kind else self
        if kind in {'develop', 'code_authorize_request'}:
            with self.store.transaction() as session:
                self.guard()
                self.store.check_audit(session)
                if session.get(TelegramInbox, iid).state == 'DONE':
                    return
                if kind == 'develop':
                    from .telegram_code_workflow import apply
                    apply(self, session, iid, intent['number'])
                else:
                    from .telegram_code_generation import issue
                    issue(self, session, iid)
        elif kind == 'code_authorize_confirm':
            from .telegram_code_generation import confirm
            confirm(self, iid, intent)
        elif kind == 'coding_status':
            from .telegram_coding_approval import status
            with self.store.transaction() as session:
                self.guard()
                self.store.check_audit(session)
                if session.get(TelegramInbox, iid).state != 'DONE':
                    status(self, session, iid, intent['task'])
        elif kind == 'coding_authorize_request':
            from .telegram_coding_approval import issue
            with self.store.transaction() as session:
                self.guard()
                self.store.check_audit(session)
                if session.get(TelegramInbox, iid).state != 'DONE':
                    issue(self, session, iid)
        elif kind == 'coding_authorize_confirm':
            from .telegram_coding_approval import confirm
            confirm(self, iid, intent)
        elif kind in {'plan_accept_request', 'plan_accept_status', 'coding_prepare'}:
            with self.store.transaction() as session:
                self.guard()
                self.store.check_audit(session)
                if session.get(TelegramInbox, iid).state == 'DONE':
                    return
                if session.get(TelegramInbox, self.profile + ':' + intent['number']) is None:
                    return self.finish(session, iid, 'Запрос не найден в этом Telegram-подключении. Задача не создана.')
                if kind == 'plan_accept_request':
                    from .telegram_plan_acceptance import issue
                    issue(self, session, iid)
                elif kind == 'coding_prepare':
                    from .telegram_coding_preparation import reply
                    reply(self, session, iid, intent)
                else:
                    from .plan_acceptance import read_locked
                    value = read_locked(self.store, session, self.profile + ':' + intent['number'])
                    self.finish(session, iid, f'Принятие содержания плана: {value["state"]}. '
                        'Это не разрешение выполнения или расходов.')
        elif kind == 'plan_accept_confirm':
            from .telegram_plan_acceptance import confirm
            confirm(self, iid, intent)
        elif kind == 'plan_authorize_request':
            from .telegram_planning_authorize import issue
            with self.store.transaction() as session:
                self.guard()
                self.store.check_audit(session)
                if session.get(TelegramInbox, iid).state != 'DONE':
                    issue(self, session, iid)
        elif kind == 'plan_authorize_confirm':
            from .telegram_planning_authorize import confirm
            confirm(self, iid, intent)
        elif kind in {'experiment_authorize_request', 'recovery_authorize_request'}:
            from .telegram_experiment_authorize import issue
            with self.store.transaction() as session:
                self.guard()
                self.store.check_audit(session)
                if session.get(TelegramInbox, iid).state != 'DONE':
                    issue(scope, session, iid)
        elif kind in {'experiment_authorize_confirm', 'recovery_authorize_confirm'}:
            from .telegram_experiment_authorize import confirm
            confirm(scope, iid, intent)
        elif kind in {'prepare_experiment', 'prepare_recovery'}:
            from .telegram_experiment_prepare import apply
            apply(scope, iid)
        elif kind == 'coding_demo':
            from .telegram_coding import accepted, exercise
            self.store.create('owner', 'tg:' + iid, exercise(),
                              _scope_installer=lambda session, task: accepted(self, session, iid, task))
        elif kind == 'demo':
            # Crash-safe stable F1 idempotency key. A duplicate never creates another task.
            task = self.store.create('owner', 'tg:' + iid, intent['payload'])
            with self.store.transaction() as session:
                self.store.check_audit(session)
                row = session.get(TelegramInbox, iid)
                if row.state != 'DONE':
                    row.task_id = task['id']
                    current = self.store.task(session, task['id'])
                    if current.state != 'WAITING_APPROVAL':
                        raise Denied('telegram_demo_not_waiting')
                    token = secrets.token_urlsafe(24)
                    expires = self.store.now(session) + timedelta(seconds=120)
                    markup = {'inline_keyboard': [[{'text': 'Подтвердить синтетический тест', 'callback_data': 'tg:' + token}]]}
                    text = (f'Только синтетический тест. Task {current.id}; версия {current.version}; '
                            f'Параметры: {current.payload["values"]}; hash {current.payload_hash}; epoch {current.epoch}; '
                            f'Git {self.store.settings.source_revision}; карточка действует до {expires.isoformat()}. '
                            'Эффект: JSON/Markdown в изолированном исполнителе, без внешних операций.')
                    delivery = self.enqueue(session, iid + ':card', text, markup)
                    card = TelegramCard(id=hashlib.sha256(token.encode()).hexdigest(), profile=self.profile,
                        delivery_id=delivery, task_id=current.id, version=current.version, payload_hash=current.payload_hash,
                        epoch=current.epoch, revision=self.store.settings.source_revision,
                        expires_at=expires)
                    session.add(card)
                    self.store.audit(session, 'telegram_card_created', 'owner', current.id,
                                     card_id=card.id, binding=self.card_binding(card))
                    row.state = 'DONE'
        elif kind == 'approve':
            with self.store.transaction() as session:
                card = session.get(TelegramCard, intent['card'])
                if not card or card.profile != self.profile:
                    raise Denied('telegram_card_unknown')
                task_id, version, expires = card.task_id, card.version, card.expires_at
            def consume(session, task):
                self.guard()
                card = session.get(TelegramCard, intent['card'])
                delivery = session.get(TelegramDelivery, card.delivery_id)
                anchored = session.execute(select(Audit).where(Audit.event['kind'].as_string() == 'telegram_card_created',
                    Audit.event['card_id'].as_string() == card.id,
                    Audit.event['binding'].as_string() == self.card_binding(card))).first()
                observed = session.execute(select(Audit).where(Audit.event['kind'].as_string() == 'telegram_delivery_observed',
                    Audit.event['delivery_id'].as_string() == delivery.id,
                    Audit.event['message_id'].as_integer() == intent['message_id'],
                    Audit.event['state'].as_string() == 'SENT')).first()
                if (card.consumed_update is not None or card.expires_at <= self.store.now(session)
                        or card.version != task.version or card.payload_hash != task.payload_hash
                        or card.epoch != task.epoch or card.epoch != session.get(Control, 1).epoch
                        or card.revision != self.store.settings.source_revision
                        or delivery.state != 'SENT' or delivery.message_id != intent['message_id']
                        or task.payload['kind'] != 'approved_render' or not anchored or not observed):
                    raise Denied('telegram_card_stale_or_used')
                card.consumed_update = iid
                self.finish(session, iid, 'Синтетический тест подтверждён. Ожидаем проверяемый результат.')
                self.store.audit(session, 'telegram_card_consumed', 'owner', task.id, version=task.version)
            self.store.approve('owner', task_id, version, _scope_installer=consume, _deadline=expires)
        elif kind in {'cancel_experiment', 'cancel_recovery'}:
            from .telegram_experiment_cancel import apply
            apply(scope, iid)
        elif kind == 'cancel':
            self.store.cancel('owner', intent['task_id'], _scope_installer=lambda session, task:
                              self.finish(session, iid, 'Намерение отмены сохранено; фактическая остановка проверяется.'))
        elif kind == 'stop':
            self.store.halt('owner', _scope_installer=lambda session, control:
                            self.finish(session, iid, 'Новые запуски остановлены; активные исполнения требуют сверки.'))
        elif kind in {'resume_request', 'resume_confirm'}:
            from .telegram_control import issue, confirm
            with self.store.transaction() as session:
                self.guard()
                self.store.check_audit(session)
                row = session.get(TelegramInbox, iid)
                if row.state == 'DONE':
                    return {'inbox_id': iid, 'state': row.state, 'task_id': row.task_id}
                anchor = session.execute(select(Audit).where(
                    Audit.event['kind'].as_string() == 'telegram_update_received',
                    Audit.event['profile'].as_string() == self.profile,
                    Audit.event['update_id'].as_string() == iid.rsplit(':', 1)[1],
                    Audit.event['intent_hash'].as_string() == digest(intent),
                    Audit.event['revision'].as_string() == self.store.settings.source_revision)).first()
                if row.state != 'RECEIVED' or row.fingerprint != digest(intent) or row.intent != intent or not anchor:
                    raise Denied('telegram_control_intent_integrity_or_source_changed')
                if kind == 'resume_request':
                    issue(self, session, iid)
                else:
                    confirm(self, session, iid, intent)
        elif kind == 'project_setup_change':
            from .telegram_project_setup import apply as apply_setup
            apply_setup(self, iid, intent)
        elif kind == 'manual_plan_save':
            from .telegram_manual_plan import apply as apply_manual_plan
            apply_manual_plan(self, iid, intent)
        elif kind == 'assign':
            from .project_inbox import classify, PROJECTS
            from .telegram_project_picker import verify
            if 'picker_callback' in intent:
                with self.store.transaction() as session:
                    self.store.check_audit(session)
                    verify(self, session, intent)
            def confirm(session, event):
                self.guard()
                row = session.get(TelegramInbox, iid)
                if row.state == 'DONE':
                    return
                if row.state != 'RECEIVED':
                    raise Denied('telegram_assignment_not_pending')
                if 'picker_callback' in intent:
                    verify(self, session, intent)
                label = dict(PROJECTS).get(event['project_id'], 'Не распределён')
                self.finish(session, iid, f'Запрос №{intent["number"]}: {label}. Версия назначения {event["version"]}. '
                            'Выбор проекта сохранён; выполнение не запускалось.')
            try:
                classify(self.store, 'owner', self.profile + ':' + intent['number'], intent['project_id'],
                         intent['version'], str(uuid5(NAMESPACE_URL, 'acc:telegram-project:' + iid)), _scope_installer=confirm)
            except Denied as error:
                if 'picker_callback' not in intent or str(error) != 'project_assignment_stale_version':
                    raise
                with self.store.transaction() as session:
                    self.guard()
                    self.store.check_audit(session)
                    verify(self, session, intent)
                    row = session.get(TelegramInbox, iid)
                    if row.state != 'DONE':
                        if row.state != 'RECEIVED':
                            raise Denied('telegram_assignment_not_pending')
                        self.finish(session, iid, 'Проект не изменён: карточка устарела. '
                                    f'Откройте /request {intent["number"]}, чтобы выбрать проект заново.')
        elif kind == 'calendar_agenda':
            from .telegram_agenda import reply as agenda_reply
            agenda_reply(self, iid, intent)
        elif kind == 'calendar_create':
            from .telegram_calendar import create_card
            create_card(self, iid, intent)
        elif kind == 'calendar_decide':
            from .telegram_calendar import apply_decision
            apply_decision(self, iid, intent)
        elif kind == 'calendar_voice':
            from .telegram_calendar_voice import capture
            with self.store.transaction() as session:
                self.store.check_audit(session)
                capture(self, session, iid, intent)
        elif kind == 'attachment_rejected':
            with self.store.transaction() as session:
                self.store.check_audit(session)
                row = session.get(TelegramInbox, iid)
                if row.state != 'DONE':
                    self.finish(session, iid, 'Вложение не сохранено: не подходят размер, формат или подпись. '
                        'Принимаю фото и документы до 10 МБ с короткой подписью. '
                        'Попробуйте отправить файл меньшего размера или сократить подпись.')
        elif kind == 'attachment':
            from .telegram_attachments import capture
            with self.store.transaction() as session:
                self.store.check_audit(session)
                capture(self, session, iid, intent)
        elif kind == 'voice_request':
            from .telegram_voice_requests import capture
            with self.store.transaction() as session:
                self.store.check_audit(session)
                capture(self, session, iid, intent)
        elif kind in {'mixed_confirm', 'mixed_refresh'}:
            from .mixed_review import decide
            decide(self, iid, intent)
        elif kind == 'voice_confirm':
            from .telegram_voice_transcripts import decide
            decide(self, iid, intent)
        elif kind == 'voice_edit':
            from .telegram_voice_transcripts import edit
            edit(self, iid, intent)
        elif kind == 'plan_prepare':
            from .telegram_planning import prepare
            prepare(self, iid, intent)
        elif kind in {'tasks', 'status', 'requests', 'request', 'projects', 'attention', 'reminders',
                      'calendar_list', 'voice', 'system', 'project', 'project_connection',
                      'project_setup', 'project_setup_history', 'request_review', 'preparation_queue',
                      'manual_plan_template', 'plan_review', 'coding_plan', 'readiness', 'experiment',
                      'watch_experiment', 'unwatch_experiment', 'recovery', 'watch_recovery', 'unwatch_recovery'}:
            with self.store.transaction() as session:
                self.store.check_audit(session)
                row = session.get(TelegramInbox, iid)
                if row.state == 'DONE':
                    return {'inbox_id': iid, 'state': row.state, 'task_id': row.task_id}
                if row.state != 'RECEIVED':
                    raise Denied('telegram_query_not_pending')
                suffix = '\n\nРабота по реальной бизнес-задаче не выполнялась.'
                control = session.get(Control, 1)
                if assistant_only():
                    suffix = ('\n\nРаспознавание голоса на паузе. Снять обычную остановку: /resume.'
                              if control.halted and not control.recovery else '')
                elif control.halted or control.recovery:
                    suffix += '\n\nНовые запуски остановлены; чтение статуса не возобновляет выполнение.'
                if kind == 'readiness':
                    from .telegram_readiness import reply as readiness_reply
                    reply = readiness_reply(self, session)
                elif kind in {'experiment', 'recovery'}:
                    from .telegram_experiment import reply as experiment_reply
                    reply = experiment_reply(scope, session)
                elif kind in {'watch_experiment', 'unwatch_experiment', 'watch_recovery', 'unwatch_recovery'}:
                    from .telegram_experiment_watch import change
                    reply = change(scope, session, iid, kind in {'watch_experiment', 'watch_recovery'})
                elif kind == 'coding_plan':
                    from .telegram_coding import plan
                    reply = plan()
                elif kind == 'projects':
                    from .telegram_requests import projects_reply
                    reply = projects_reply(self, session)
                elif kind == 'project':
                    from .telegram_requests import project_reply
                    reply = project_reply(session, intent['project_id'])
                elif kind == 'attention':
                    if assistant_only():
                        reply = request_reply(self, session, {'kind': 'requests'}, suffix=suffix)
                    else:
                        from .attention import telegram_reply
                        reply = telegram_reply(self.store, session)
                elif kind == 'reminders':
                    if assistant_only():
                        from .personal_inbox import render as personal_render
                        reply = personal_render(self, session, 'reminder')
                    else:
                        from .attention_schedule import telegram_reply
                        reply = telegram_reply(session)
                elif kind == 'calendar_list':
                    from .telegram_calendar import list_reply
                    reply = list_reply(session, self.profile, self.calendar_writer)
                elif kind == 'voice':
                    from .telegram_voice_requests import reply as voice_reply
                    reply = voice_reply(session, self.profile)
                elif kind == 'system':
                    from .telegram_system import reply as system_reply
                    reply = system_reply(session, self.profile)
                elif kind == 'project_connection':
                    from .telegram_project_connection import reply as connection_reply
                    reply = connection_reply(intent['project_id'])
                elif kind == 'preparation_queue':
                    from .request_preparation import telegram_reply
                    reply = telegram_reply(self, session, intent, suffix)
                elif kind == 'request_review':
                    from .request_review import telegram_reply
                    reply = telegram_reply(self, session, intent, suffix)
                elif kind == 'manual_plan_template':
                    from .telegram_manual_plan import template
                    suffix = '\n'.join('# ' + line if line else '' for line in suffix.splitlines())
                    reply = template(self, session, intent, suffix)
                elif kind in {'project_setup', 'project_setup_history'}:
                    from .telegram_project_setup import reply as setup_reply
                    reply = setup_reply(self, session, intent, suffix)
                elif kind == 'plan_review':
                    from .telegram_plan_review import reply as plan_reply
                    reply = plan_reply(self, session, intent, suffix)
                    reply += '\n/assign номер project-id версия — выбрать проект; none — снять назначение. '
                    reply += 'Номер и текущая версия: /request номер. AI-разработка проектов не подключена.'
                elif kind in {'requests', 'request'}:
                    reply = request_reply(self, session, intent, suffix=suffix)
                else:
                    # Scope is derived from the durable F1 request key, never from a
                    # supplied UUID alone or a mutable inbox task_id link alone.
                    query = self.scoped_tasks()
                    if kind == 'status':
                        query = query.where(Task.id == intent['task_id'])
                    tasks = session.execute(query.order_by(Task.created_at.desc(), Task.id.desc()).limit(5)).scalars().all()
                    if not tasks:
                        reply = ('Синтетических тестов в этом Telegram-подключении пока нет.' if kind == 'tasks'
                                 else 'Задача не найдена среди синтетических тестов этого Telegram-подключения.')
                    else:
                        reply = ('Последние синтетические тесты (до 5):\n\n' if kind == 'tasks' else '')
                        reply += '\n\n'.join(self.task_summary(session, task, compact=True) if kind == 'tasks'
                                             else self.task_summary(session, task) for task in tasks)
                from .telegram_project_picker import saved_version, keyboard as picker_keyboard, issue
                version = saved_version(self, session, intent['number']) if kind == 'request' else None
                markup = picker_keyboard(intent['number'], version) if version is not None else None
                if markup and len(canonical({'chat_id': self.owner, 'text': reply + suffix,
                                             'reply_markup': markup}).encode()) > 8192:
                    # Preserve the full readback and the existing transport limit.
                    self.finish(session, iid, reply + suffix)
                    delivery = self.enqueue(session, iid + ':picker',
                        f'Выберите проект запроса №{intent["number"]}. Выполнение не запускалось.', markup)
                else:
                    delivery = scope.finish(session, iid, reply + suffix, markup)
                if markup:
                    issue(self, session, delivery, intent['number'], version)
                if kind == 'request':
                    from .telegram_attachment_retrieval import offer
                    offer(self, session, iid, intent['number'])
        else:
            with self.store.transaction() as session:
                self.store.check_audit(session)
                if kind in {'archive_request', 'restore_request'}:
                    from .request_lifecycle import apply
                    apply(self, session, iid, intent)
                elif kind == 'attachment_get':
                    from .telegram_attachment_retrieval import queue
                    queue(self, session, iid, intent['number'])
                elif kind == 'capture':
                    row = session.get(TelegramInbox, iid)
                    if row.state == 'NEEDS_PLANNING':
                        return {'inbox_id': iid, 'state': row.state, 'task_id': row.task_id}
                    if row.state != 'RECEIVED':
                        raise Denied('telegram_capture_not_pending')
                    self.check_text(intent.get('text'))
                    if not intent['text'].strip():
                        raise Denied('telegram_empty_request')
                    self.guard()
                    from .mixed_inbox import hold_locked
                    if hold_locked(self, session, iid, intent['text']):
                        return {'inbox_id': iid, 'state': row.state, 'task_id': None}
                    from .calendar_dialogue import handle_locked
                    if handle_locked(self, session, iid, intent['text']):
                        return {'inbox_id': iid, 'state': 'DONE', 'task_id': None}
                    from .personal_inbox import handle_locked as personal_handle
                    if personal_handle(self, session, iid, intent['text']):
                        return {'inbox_id': iid, 'state': row.state, 'task_id': None}
                    row.state = 'NEEDS_PLANNING'
                    from .telegram_project_picker import keyboard as picker_keyboard, issue
                    number = iid.rsplit(':', 1)[1]
                    delivery = self.enqueue(session, iid + ':reply', capture_receipt(iid), picker_keyboard(number, 0))
                    issue(self, session, delivery, number, 0)
                elif kind == 'unknown_command':
                    row = session.get(TelegramInbox, iid)
                    if row.state == 'DONE':
                        return {'inbox_id': iid, 'state': row.state, 'task_id': row.task_id}
                    if row.state != 'RECEIVED':
                        raise Denied('telegram_help_not_pending')
                    self.finish(session, iid, 'Неизвестная команда. Она не сохранена как запрос. '
                        'Откройте /menu или отправьте обычный текст без символа / в начале.')
                else:
                    row = session.get(TelegramInbox, iid)
                    if row.state == 'DONE':
                        return {'inbox_id': iid, 'state': row.state, 'task_id': row.task_id}
                    if row.state != 'RECEIVED':
                        raise Denied('telegram_help_not_pending')
                    self.finish(session, iid, 'Меню команд. Текст сохраняется и ожидает планирования.\n\n'
                        '/menu — меню; /demo текст — синтетический тест с подтверждением; '
                        '/requests — сохранённые запросы; /requests project-id — очередь проекта; '
                        '/request номер — открыть запрос; '
                        '/plan номер — черновик; /plan_prepare номер — задача плана; '
                        '/plan_authorize номер — условия AI-плана; '
                        '/plan_accept номер — принять содержание; /plan_acceptance номер — статус принятия; '
                        '/develop номер — следующий шаг кода; /code_authorize UUID — условия AI; '
                        '/coding_prepare номер — спецификация; /coding_authorize UUID — условия; '
                        '/coding_status UUID — coding-статус; '
                        '/projects — проекты и назначение; /project project-id — подключение и границы; '
                        '/queue — стадии и фильтры; '
                        '/connection project-id — план подключения; /setup project-id — черновик настройки; '
                        '/review номер — обзор запроса; /plan_edit номер — ручной план; '
                        '/attention — центр внимания; /reminders — расписание сводок; '
                        '/voice — голосовые поручения; /system — роли и компоненты; '
                        '/readiness — состояние Commander и условия первого AI-запуска; '
                        '/experiment — первый AI-эксперимент; '
                        '/prepare_experiment — подготовка без запуска; '
                        '/authorize_experiment — условия платного разрешения; '
                        '/cancel_experiment — отмена; '
                        '/watch_experiment — включить уведомления; /unwatch_experiment — отключить; '
                        '/recovery — отдельный восстановительный тест; /prepare_recovery — подготовить; '
                        '/authorize_recovery — условия платного разрешения; /cancel_recovery — отмена; '
                        '/watch_recovery, /unwatch_recovery — уведомления; '
                        '/coding_plan — план тестового разработчика; /coding_demo — запустить mock-упражнение; '
                        '/tasks — последние тесты; /status UUID — состояние теста; /cancel UUID; /stop; '
                        '/resume — запросить снятие обычной остановки с подтверждением. '
                        'Обычное голосовое или голосовое с подписью /task сохраняется как поручение; '
                        'подпись /calendar направляет его в календарь. Файл не скачивается до доверенной расшифровки. '
                        'Обычные запросы ожидают планирования; '
                        'AI-эксперимент требует отдельного разрешения. Условия: /readiness.', keyboard())
        with self.store.transaction() as session:
            row = session.get(TelegramInbox, iid)
            return {'inbox_id': iid, 'state': row.state, 'task_id': row.task_id}

    def scoped_tasks(self):
        from .telegram_coding import exercise
        fixed = exercise()
        accepted = select(Audit).where(
            Audit.event['kind'].as_string() == 'telegram_coding_accepted',
            Audit.event['actor'].as_string() == 'owner',
            Audit.event['task_id'].as_string() == Task.id,
            Audit.event['profile'].as_string() == self.profile,
            Audit.event['inbox_id'].as_string() == TelegramInbox.id,
            Audit.event['request_fingerprint'].as_string() == TelegramInbox.fingerprint,
            Audit.event['payload_hash'].as_string() == digest(fixed)).exists()
        return select(Task).join(TelegramInbox,
            (TelegramInbox.task_id == Task.id) & (Task.request_key == 'owner:tg:' + TelegramInbox.id)).where(
                TelegramInbox.profile == self.profile, TelegramInbox.state == 'DONE', Task.owner_role == 'owner',
                or_(and_(TelegramInbox.intent['kind'].as_string() == 'demo',
                         Task.payload['kind'].as_string() == 'approved_render'),
                    and_(TelegramInbox.intent == {'kind': 'coding_demo'},
                         TelegramInbox.fingerprint == digest({'kind': 'coding_demo'}),
                         Task.payload == fixed, Task.payload_hash == digest(fixed), accepted)))

    def confirmed_result(self, session, task):
        return bool(task.state == 'SUCCEEDED' and isinstance(task.artifact, str)
            and hashlib.sha256(task.artifact.encode()).hexdigest() == task.artifact_hash
            and session.execute(select(Audit).where(
                Audit.event['kind'].as_string() == 'verified',
                Audit.event['task_id'].as_string() == task.id,
                Audit.event['actor'].as_string() == 'verifier',
                Audit.event['artifact_hash'].as_string() == task.artifact_hash,
                Audit.event['fence'].as_integer() == task.fence,
                Audit.event['revision'].as_string() == self.store.settings.source_revision)).first())

    def task_summary(self, session, task, *, compact=False):
        states = {
            'WAITING_APPROVAL': 'Ожидает отдельного подтверждения синтетического теста.',
            'READY': 'Ожидает исполнителя.',
            'RUNNING': 'Выполняется.',
            'VERIFYING': 'Результат проверяется.',
            'CANCEL_REQUESTED': 'Намерение отмены сохранено; фактическая остановка ещё не подтверждена.',
            'CANCELLED': 'В записи задачи: отменена.',
            'RECONCILING': 'Результат неопределён; нужна сверка. Повторный запуск не разрешён этой командой.',
            'SECURITY_BLOCKED': 'Выполнение заблокировано проверкой безопасности.',
            'FAILED': 'Тест не завершился успешно.',
        }
        summary = states.get(task.state, 'Неизвестное состояние; нужна сверка.')
        if task.state == 'SUCCEEDED':
            summary = ('Результат независимо проверен; SHA-256 ' + task.artifact_hash if self.confirmed_result(session, task)
                       else 'Успех не подтверждён; нужна сверка состояния.')
            if task.payload['kind'] == 'coding_synthetic':
                from .telegram_coding import summary as coding_summary
                summary = coding_summary(self, session, task, compact=compact)
        if task.state == 'RUNNING' and (task.lease_until is None or task.lease_until <= self.store.now(session)):
            summary = 'Lease истёк или отсутствует; текущее выполнение не подтверждено, нужна сверка.'
        # Only fixed explanations leave the control plane: no arbitrary reason,
        # payload, artifact, provider output, credentials or repository content.
        reasons = {'budget_limit': 'Исчерпан лимит бюджета.', 'attempt_limit': 'Исчерпан лимит попыток.',
                   'expired_lease': 'Истёк срок полномочий исполнителя.',
                   'isolation_policy_mismatch': 'Изоляция исполнителя не соответствует требованиям.'}
        if task.reason in reasons:
            summary += ' ' + reasons[task.reason]
        label = 'Тестовый разработчик (mock)' if task.payload['kind'] == 'coding_synthetic' else 'Синтетический тест'
        return f'{label} {task.id}\n{summary}\nПодробнее: /status {task.id}'

    @timed('telegram.background')
    def collect_results(self):
        from .assistant_policy import assistant_only
        if assistant_only():
            with self.store.transaction() as session:
                self.store.check_audit(session)
                from .attention_schedule import collect
                from .telegram_calendar import collect_reminders
                collect(self, session)
                collect_reminders(self, session)
                from .personal_inbox import collect_reminders as collect_personal
                collect_personal(self, session)
            return
        with self.store.transaction() as session:
            self.store.check_audit(session)
            for task in session.execute(self.scoped_tasks()).scalars():
                if task.state in {'SUCCEEDED', 'FAILED', 'CANCELLED', 'RECONCILING', 'SECURITY_BLOCKED'}:
                    if task.payload['kind'] == 'coding_synthetic':
                        text = task.state + '\n' + self.task_summary(session, task)
                    else:
                        text = f'Синтетический тест {task.id}: {task.state}. '
                        verified = self.confirmed_result(session, task)
                        text += ('Результат независимо проверен; SHA-256 ' + str(task.artifact_hash)
                                 if verified else 'Успех не подтверждён; нужна сверка состояния.')
                    text += ' Работа по реальной бизнес-задаче не выполнялась.'
                    self.enqueue(session, f'task:{task.id}:{task.version}:{task.state}', text)
            from .telegram_code_workflow import collect as collect_code
            collect_code(self, session)
            from .telegram_experiment_watch import collect
            collect(self, session)
            collect(RecoveryBridge(self), session)
            from .attention_schedule import collect as collect_attention
            collect_attention(self, session)
            from .telegram_calendar import collect_reminders
            collect_reminders(self, session)

    def deliver_one(self):
        self.guard()
        with self.store.transaction() as session:
            row = session.execute(select(TelegramDelivery).join(Audit,
                Audit.event['delivery_id'].as_string() == TelegramDelivery.id).where(
                    TelegramDelivery.profile == self.profile, TelegramDelivery.state == 'NEW',
                    Audit.event['kind'].as_string() == 'telegram_delivery_queued')
                .order_by(Audit.sequence).limit(1)).scalar_one_or_none()
            if not row:
                return None
            self.store.check_audit(session)
            from .assistant_policy import assistant_only
            from .personal_briefings import delivery_allowed as briefing_allowed
            if not briefing_allowed(self, session, row):
                return {'id': row.id, 'state': row.state}
            if assistant_only():
                from .personal_inbox import delivery_allowed
                if not delivery_allowed(self, session, row):
                    return {'id': row.id, 'state': row.state}
            row.state, row.deadline = 'SENDING', self.store.now(session) + timedelta(seconds=30)
            oid, body = row.id, dict(row.body)
            anchored = session.execute(select(Audit).where(Audit.event['kind'].as_string() == 'telegram_delivery_queued',
                Audit.event['delivery_id'].as_string() == oid,
                Audit.event['request_hash'].as_string() == digest(body))).first()
            if not anchored or body.get('chat_id') != self.owner:
                raise Denied('telegram_delivery_scope_or_integrity_invalid')
            attachment = None
            if 'attachment' in body:
                from .telegram_attachment_retrieval import payload
                try:
                    attachment = payload(self, session, body)
                except Denied:
                    row.state = 'CANCELLED'
                    self.store.audit(session, 'telegram_attachment_delivery_suppressed', 'system', delivery_id=oid)
                    from .telegram_attachment_retrieval import notice
                    notice(self, session, row)
                    return {'id': oid, 'state': row.state}
            else:
                if (not isinstance(body.get('text'), str) or not 1 <= len(body['text']) <= 4096
                        or set(body) - {'chat_id', 'text', 'reply_markup'}):
                    raise Denied('telegram_delivery_scope_or_integrity_invalid')
                from .project_inbox import check_content
                check_content(self.store, body['text'])
            self.store.audit(session, 'telegram_delivery_intent', 'system', delivery_id=oid)
        send_phase = 'request'
        try:
            with stage('telegram.send'):
                result = (self.client.send_document(*attachment) if attachment is not None
                          else self.client.call('sendMessage', body))
            send_phase = 'receipt'
            if (not isinstance(result, dict) or type(result.get('message_id')) is not int
                    or result['message_id'] <= 0 or result.get('chat', {}).get('id') != self.owner):
                raise ValueError('telegram_message_receipt_invalid')
        except Exception as error:
            from .telegram_send_failure import describe
            failure = describe(error, send_phase)
            with self.store.transaction() as session:
                row = session.get(TelegramDelivery, oid)
                row.state = 'UNCERTAIN'
                self.store.audit(session, 'telegram_delivery_uncertain', 'system', delivery_id=oid,
                                 method='sendDocument' if attachment is not None else 'sendMessage', failure=failure)
                if attachment is not None:
                    from .telegram_attachment_retrieval import notice
                    notice(self, session, row)
            return {'id': oid, 'state': 'UNCERTAIN'}
        with self.store.transaction() as session:
            row = session.get(TelegramDelivery, oid)
            if row.state != 'SENDING' or row.deadline <= self.store.now(session):
                row.state = 'UNCERTAIN'
            else:
                row.state, row.message_id = 'SENT', result['message_id']
            self.store.audit(session, 'telegram_delivery_observed', 'system', delivery_id=oid,
                             state=row.state, message_id=row.message_id)
            if attachment is not None:
                from .telegram_attachment_retrieval import notice
                notice(self, session, row)
            return {'id': oid, 'state': row.state}

    def recover(self):
        with self.store.transaction() as session:
            rows = session.execute(select(TelegramDelivery).where(TelegramDelivery.profile == self.profile,
                TelegramDelivery.state == 'SENDING', TelegramDelivery.deadline <= self.store.now(session))).scalars().all()
            if not rows:
                return
            self.store.check_audit(session)
            for row in rows:
                row.state = 'UNCERTAIN'
                self.store.audit(session, 'telegram_delivery_recovery_uncertain', 'system', delivery_id=row.id)
                from .telegram_attachment_retrieval import notice
                notice(self, session, row)

    def resume_pending(self):
        with self.store.transaction() as session:
            rows = session.execute(select(TelegramInbox).where(TelegramInbox.profile == self.profile,
                TelegramInbox.state == 'RECEIVED').order_by(TelegramInbox.created_at).limit(20)).scalars().all()
            if not rows:
                return
            self.store.check_audit(session)
            pending = []
            for row in rows:
                anchor = session.execute(select(Audit).where(
                    Audit.event['kind'].as_string() == 'telegram_update_received',
                    Audit.event['profile'].as_string() == self.profile,
                    Audit.event['update_id'].as_string() == row.id.split(':')[-1],
                    Audit.event['intent_hash'].as_string() == digest(row.intent),
                    Audit.event['revision'].as_string() == self.store.settings.source_revision)).first()
                if row.fingerprint != digest(row.intent) or not anchor:
                    raise Denied('telegram_pending_integrity_or_source_revision_changed')
                pending.append((row.id, row.intent))
        for iid, intent in pending:
            try:
                self._apply_pending(iid, intent)
            except Denied as error:
                self.guard()
                if 'capacity' in str(error):
                    raise
                with self.store.transaction() as session:
                    self.store.check_audit(session)
                    row = session.get(TelegramInbox, iid)
                    if row.state == 'RECEIVED':
                        row.state = 'REJECTED'
                        self.store.audit(session, 'telegram_pending_rejected', 'owner', inbox_id=iid)

    def acknowledge(self, update_id, query_id):
        key = token_fingerprint(self.profile + ':' + update_id)
        with self.store.transaction() as session:
            self.store.check_audit(session)
            seen = session.execute(select(Audit).where(Audit.event['kind'].as_string() == 'telegram_callback_ack_intent',
                                                       Audit.event['ack_id'].as_string() == key)).first()
            if seen:
                return
            self.guard()
            self.store.audit(session, 'telegram_callback_ack_intent', 'system', ack_id=key)
        result = 'UNCERTAIN'
        try:
            if self.client.call('answerCallbackQuery', {'callback_query_id': query_id}) is True:
                result = 'ACKNOWLEDGED'
        except Exception:
            pass  # Never undo a committed approval or repeat an uncertain acknowledgement.
        with self.store.transaction() as session:
            self.store.check_audit(session)
            self.store.audit(session, 'telegram_callback_ack_result', 'system', ack_id=key, state=result)

    def personal_reply_batch(self, updates, offset):
        """Only authenticated personal text/read bursts may release replies early.

        Inspect the entire fetched batch first: a late control, callback or
        invalid update retains the existing controls-before-sends ordering.
        This is delivery scheduling, never an admission or audit shortcut.
        """
        from .assistant_policy import assistant_only
        if not assistant_only() or not updates:
            return False
        previous = offset - 1
        for update in updates:
            uid = update.get('update_id') if isinstance(update, dict) else None
            if (type(uid) is not int or not previous <= uid < 2**53 or uid < offset
                    or 'callback_query' in update):
                return False
            previous = uid
            try:
                _, intent = self.normalize(update)
            except Denied:
                return False
            if intent['kind'] not in {'capture', 'calendar_agenda'}:
                return False
        return True

    def recovery_hints(self):
        """Fresh read-only hints, never authority to recover, apply or send.

        Empty queues need no Control admission. A positive hint still uses the
        original locked/audited handlers; the poll snapshot below always takes
        Control and verifies full history, even after two negative hints.
        """
        with self.store.engine.connect() as connection:
            return connection.execute(select(
                select(TelegramDelivery.id).where(
                    TelegramDelivery.profile == self.profile, TelegramDelivery.state == 'SENDING',
                    TelegramDelivery.deadline <= func.clock_timestamp()).exists(),
                select(TelegramInbox.id).where(
                    TelegramInbox.profile == self.profile, TelegramInbox.state == 'RECEIVED').exists(),
            )).one()

    @profile('telegram.poll')
    def poll_once(self, timeout=0):
        from .assistant_policy import assistant_only
        personal = assistant_only()
        self.guard()
        if personal:
            recover, pending_intake = self.recovery_hints()
            if recover:
                self.recover()
            if pending_intake:
                self.resume_pending()
        else:
            self.recover()
            self.resume_pending()
        with self.store.transaction() as session:
            self.store.check_audit(session)
            rows = session.execute(select(TelegramInbox).where(TelegramInbox.profile == self.profile)).scalars().all()
            pending = sorted((r for r in rows if r.state == 'RECEIVED'), key=lambda r: int(r.id.split(':')[-1]))
            recent = [r for r in rows if r.created_at >= self.store.now(session) - timedelta(days=7)]
            offset = min(int(r.id.split(':')[-1]) for r in pending) if pending else max(
                (int(r.id.split(':')[-1]) + 1 for r in recent), default=0)
            reply_pending = session.scalar(select(select(TelegramDelivery.id).where(
                TelegramDelivery.profile == self.profile, TelegramDelivery.state == 'NEW').exists()))
            voice_pending = False
            if personal:
                from .voice_read_queries import pending_query
                voice_pending = session.scalar(select(pending_query(self.profile).exists()))
        # Check inbound controls before sending, but do not long-poll while a
        # durable reply is waiting. Sending first could stall a queued /stop.
        with stage('telegram.get_updates'):
            updates = self.client.call('getUpdates', {'offset': offset, 'limit': 20,
                                                     'timeout': 0 if reply_pending or voice_pending or personal and pending else timeout,
                                                     'allowed_updates': ['message', 'callback_query']})
        if not isinstance(updates, list) or len(updates) > 20:
            raise Denied('telegram_batch_invalid')
        stream_replies = self.personal_reply_batch(updates, offset)
        results = []
        previous = offset - 1
        for update in updates:
            uid = update.get('update_id') if isinstance(update, dict) else None
            if type(uid) is not int or not previous <= uid < 2**53 or uid < offset:
                raise Denied('telegram_batch_order_invalid')
            previous = uid
            try:
                self.receive(update)
                if isinstance(self.client, ConfiguredTelegramHTTP) and isinstance(update.get('callback_query'), dict):
                    self.acknowledge(str(uid), update['callback_query']['id'])
            except Denied:
                self.guard()  # Revocation/leadership loss must not discard a pending command.
                # Rejected records retain no external text, files or sender metadata.
                with self.store.transaction() as session:
                    self.store.check_audit(session)
                    iid = self.profile + ':' + str(uid)
                    row = session.get(TelegramInbox, iid)
                    if row is None:
                        if session.scalar(select(func.count()).select_from(TelegramInbox)) >= 1000:
                            raise Denied('telegram_inbox_capacity')
                        session.add(TelegramInbox(id=iid, profile=self.profile, fingerprint=digest({'rejected': uid}),
                            intent={'kind': 'rejected'}, state='REJECTED', created_at=self.store.now(session)))
                    elif row.state == 'RECEIVED':
                        row.state = 'REJECTED'
                    self.store.audit(session, 'telegram_update_rejected', 'unauthenticated', update_id=uid)
            if stream_replies and len(results) < 20:
                result = self.deliver_one()
                if result is not None:
                    results.append(result)
        self.guard()
        # All fetched controls have now run. In personal-assistant mode, durable
        # replies need not wait for background reminder/result collection. The
        # existing sender still checks audit, source, recipient and revocation;
        # All drains share the same twenty-delivery budget. Existing replies
        # also precede a voice query that may need a slow Calendar read.
        if personal and (reply_pending or updates):
            for _ in range(20 - len(results)):
                result = self.deliver_one()
                if result is None:
                    break
                results.append(result)
        if personal:
            from .voice_read_queries import collect as collect_voice_reads
            with stage('voice.collect'):
                voice_work = collect_voice_reads(self)
            if voice_work:
                # The verified voice reply need not wait for reminder scans,
                # including a query queued after this cycle's pending peek.
                for _ in range(20 - len(results)):
                    result = self.deliver_one()
                    if result is None:
                        break
                    results.append(result)
        self.collect_results()
        for _ in range(20 - len(results)):
            result = self.deliver_one()
            if result is None:
                break
            results.append(result)
        return results
