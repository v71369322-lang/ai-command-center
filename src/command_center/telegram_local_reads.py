"""Finite local text reads; never bypass meeting/mixed-input precedence."""


def parse(value):
    from .calendar_dialogue import extract
    from .mixed_inbox import multiple_requests
    from .personal_inbox import parse as personal_parse

    # The normal capture handler gives these two flows precedence. Only take
    # the atomic read path when neither can consume this text, including an
    # active meeting dialogue's date/time follow-up.
    if (multiple_requests(value) or extract(value, initial=True) is not None
            or extract(value) is not None):
        return None
    intent = personal_parse(value)
    if intent and intent['action'] in {'list', 'deadline_view'}:
        return {'local_view': intent}
    return None
