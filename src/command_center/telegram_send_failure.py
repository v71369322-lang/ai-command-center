"""Finite diagnostic metadata only; never exception text, URLs, credentials or retries."""
import re
from sqlalchemy.exc import SQLAlchemyError

from .store import Denied
from .telegram_transport import FAILURE_KINDS, TelegramHTTPError, failure_phase

_HTTP_CODES = frozenset({'telegram_response_invalid', 'telegram_response_too_large',
    'telegram_transport_unavailable', 'telegram_network_or_response_uncertain',
    'telegram_document_receipt_invalid', 'telegram_document_delivery_uncertain'})
_DENIED_CODES = frozenset({'telegram_connection_invalid_or_unavailable',
    'telegram_connection_revoked_or_changed', 'telegram_credential_rotated_restart_required',
    'telegram_token_binding_invalid_or_unavailable', 'telegram_private_file_required',
    'telegram_private_directory_required', 'telegram_request_scope_invalid',
    'telegram_method_or_scope_forbidden', 'telegram_service_stopping',
    'telegram_leadership_required', 'telegram_leadership_lost'})


def describe(error, phase):
    result = {'schema': 1, 'phase': 'unknown', 'kind': 'unknown', 'code': 'unclassified',
              'http_status': None, 'retryable': False, 'retry_after': 0}
    if type(phase) is str and phase == 'receipt':
        return {**result, 'phase': 'receipt', 'kind': 'receipt', 'code': 'telegram_message_receipt_invalid'}
    result['phase'] = failure_phase(error)
    if isinstance(error, SQLAlchemyError):
        return {**result, 'kind': 'database', 'code': 'database_error'}
    # Exact trusted types only: a hostile __str__, subclass property, method name,
    # exception chain or arbitrary provider body is never formatted or persisted.
    if type(error) not in {TelegramHTTPError, Denied}:
        return result
    code = error.args[0] if error.args else None
    if type(code) is not str or len(code) > 80:
        return result
    if type(error) is Denied:
        return {**result, 'kind': 'denied', 'code': code if code in _DENIED_CODES else 'unclassified'}
    match = re.fullmatch(r'telegram_http_([1-5][0-9]{2})', code)
    kind = getattr(error, 'failure_kind', 'unknown')
    return {**result,
            'kind': 'http_status' if match else kind if type(kind) is str and kind in FAILURE_KINDS else 'unknown',
            'code': code if match or code in _HTTP_CODES else 'unclassified',
            'http_status': int(match[1]) if match else None,
            'retryable': error.retryable if type(getattr(error, 'retryable', None)) is bool else False,
            'retry_after': error.retry_after if type(getattr(error, 'retry_after', None)) is int
            and 0 <= error.retry_after <= 30 else 0}
