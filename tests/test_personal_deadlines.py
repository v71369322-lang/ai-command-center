"""Date-only owner deadlines; synthetic records, no provider calls."""

from copy import deepcopy
from datetime import date, datetime, timezone
from types import SimpleNamespace

import pytest
from sqlalchemy import select

from command_center.models import Audit, Control
from command_center.personal_deadlines import EVENT, deadlines, overview, parse, resolve, select_tasks
from command_center.personal_inbox import parse as inbox_parse, records, select_view
from command_center.store import Denied, canonical
from command_center.telegram_bridge import TelegramBridge
from test_personal_inbox import personal as personal, schedule
from test_personal_workload import item
from test_telegram_bridge import OWNER, message
from test_telegram_task_status import authority, response


@pytest.mark.parametrize(
    "text,number,value",
    [
        ("Срок задачи №123: завтра", "123", "завтра"),
        ("Срок 123: сегодня", "123", "сегодня"),
        ("Срок №123: послезавтра", "123", "послезавтра"),
        ("Срок №123: 2026-12-01", "123", "2026-12-01"),
        ("Убери срок задачи №123", "123", None),
    ],
)
def test_explicit_commands(text, number, value):
    assert inbox_parse(text) == {"action": "deadline_change", "number": number, "date": value}


@pytest.mark.parametrize(
    "text",
    [
        "Срок №123: к вечеру",
        "Срок задачи №123: завтра в 19:00",
        "Срок №123: 01/12",
        "Срок №123: завтра или послезавтра",
        "Срок №123: пятница",
        "Убери срок №123 и заверши",
        "Задачи на сегодня страница 0",
        "Задачи на сегодня страница 201",
    ],
)
def test_ambiguous_mutations_and_pages_are_refused(text):
    assert inbox_parse(text) == {"action": "invalid_deadline"}


@pytest.mark.parametrize("text", ["Не ставь срок №123: завтра", "Что значит срок №123: завтра"])
def test_mentions_and_negations_are_not_deadline_commands(text):
    assert parse(text) is None


@pytest.mark.parametrize(
    "text,period",
    [
        ("Задачи на сегодня", "today"),
        ("Задачи на завтра", "tomorrow"),
        ("Просроченные задачи", "overdue"),
        ("Задачи без срока", "undated"),
    ],
)
def test_read_only_views(text, period):
    assert inbox_parse(text + " страница 2") == {"action": "deadline_view", "period": period, "page": 2}


def test_relative_date_uses_original_local_intake_even_across_midnight():
    received = datetime(2026, 11, 30, 21, 30, tzinfo=timezone.utc)
    assert resolve("сегодня", received, "Europe/Moscow") == "2026-12-01"
    assert resolve("завтра", received, "Europe/Moscow") == "2026-12-02"
    assert resolve("сегодня", received, "UTC") == "2026-11-30"
    # An explicitly past date is useful for a backlog; it is never moved to the future.
    assert resolve("2026-11-29", received, "Europe/Moscow") == "2026-11-29"


@pytest.mark.parametrize("value", ["2026-02-29", "2026-11-31", "2026-1-01", "2028-01-01", "19:00"])
def test_invalid_or_out_of_range_dates(value):
    with pytest.raises(ValueError):
        resolve(value, datetime(2026, 11, 30, tzinfo=timezone.utc), "UTC")


def test_open_states_date_boundaries_and_not_parsing_titles():
    today = date(2026, 11, 30)
    rows = [
        item(1, title="В тексте завтра, но дата не назначена"),
        item(2, "deferred"),
        item(3, "waiting"),
        item(4, "delegated"),
        item(5, "blocked"),
        item(6, "done"),
        item(7, category="reminder"),
        item(8, category="idea"),
    ]
    items = {r["id"]: r for r in rows}
    dates = {r["id"]: {"date": "2026-11-29"} for r in rows[1:]}
    dates["test:3"]["date"] = "2026-11-30"
    dates["test:4"]["date"] = "2026-12-01"
    assert [r["id"] for r in select_tasks(items, dates, today, "overdue")] == ["test:2", "test:5"]
    assert [r["id"] for r in select_tasks(items, dates, today, "today")] == ["test:3"]
    assert [r["id"] for r in select_tasks(items, dates, today, "tomorrow")] == ["test:4"]
    assert [r["id"] for r in select_tasks(items, dates, today, "undated")] == ["test:1"]


@pytest.mark.parametrize('today,target', [
    (date(2026, 12, 5), '2026-12-06'),
    (date(2026, 12, 31), '2027-01-01'),
    (date(2028, 2, 28), '2028-02-29'),
    (date(2028, 2, 29), '2028-03-01'),
])
def test_tomorrow_heading_matches_selected_deadline_across_date_boundaries(today, target):
    items = {'test:1': item(1, title='Public today'), 'test:2': item(2, title='Public tomorrow')}
    dates = {'test:1': {'date': today.isoformat()}, 'test:2': {'date': target}}
    before = deepcopy((items, dates))
    text = overview(SimpleNamespace(owner=1234567), items, dates, {}, today,
                    'Europe/Moscow', parse('Какие задачи на завтрашний день?'))
    assert text.splitlines()[0] == f'Задачи на завтра · {target} · Europe/Moscow'
    assert 'Public tomorrow' in text and 'Public today' not in text
    assert (items, dates) == before


@pytest.mark.parametrize('value', ['Задачи на сегодня', 'Просроченные задачи', 'Задачи без срока'])
def test_other_deadline_headings_keep_the_local_reference_date(value):
    text = overview(SimpleNamespace(owner=1234567), {}, {}, {}, date(2026, 12, 5),
                    'Europe/Moscow', parse(value))
    assert text.splitlines()[0] == f'{value} · 2026-12-05 · Europe/Moscow'


def test_existing_undated_and_calendar_period_lists_respect_explicit_deadline():
    rows = [dict(item(1), due_at=None, task_deadline="2026-12-05"), dict(item(2), due_at=None)]
    assert [r["id"] for r in select_view(rows, {}, "task", undated=True)] == ["test:2"]
    assert [r["id"] for r in select_view(rows, {}, "task", through=date(2026, 11, 30))] == ["test:2"]


@pytest.mark.parametrize("symbol", ["я", "😀", '"', "\\"])
def test_pagination_covers_every_record_once_without_modifying_titles(symbol):
    import re

    items = {"test:" + str(n): item(n, title=str(n) + symbol * 450) for n in range(37)}
    dates = {rid: {"date": "2026-11-30"} for rid in items}
    before = deepcopy(items)
    ids = []
    for page in range(1, 9):
        text = overview(
            SimpleNamespace(owner=9223372036854775807),
            items,
            dates,
            {},
            date(2026, 11, 30),
            "Europe/Moscow",
            parse("Задачи на сегодня страница " + str(page)),
        )
        ids += re.findall(r"Полностью: /request ([0-9]+)", text)
        assert len(canonical({"chat_id": 9223372036854775807, "text": text}).encode()) <= 7900
        assert len(text) <= 4096
        if page < 8:
            assert parse(re.search(r"Дальше: «(.+)»", text)[1])["page"] == page + 1
    assert ids == [str(n) for n in range(37)] and items == before


def test_integration_set_clear_restart_replay_and_no_notification(personal, store):
    bridge, _ = personal
    schedule(store)
    response(bridge, message(1, "Задача: Синтетический пункт"))
    response(bridge, message(2, "Напомни завтра в 19:00 Синтетическое уведомление"))
    before = authority(store)
    with store.transaction() as tx:
        original = records(bridge, tx)
    update = message(3, "Срок задачи №1: завтра")
    text = response(bridge, update)
    assert "Уведомление не назначено" in text
    assert response(TelegramBridge(store, bridge.client, OWNER), update) == text
    assert "уже такой" in response(bridge, message(4, "Срок №1: завтра"))
    assert "Синтетический пункт" in response(bridge, message(5, "Задачи на завтра"))
    assert "Синтетическое уведомление" not in response(bridge, message(6, "Задачи на завтра"))
    assert "Синтетический пункт" not in response(bridge, message(7, "Дела без срока"))
    assert " · срок " in response(bridge, message(8, "Мои задачи"))
    assert "открытая личная задача" in response(bridge, message(9, "Срок №2: завтра"))
    assert "убран" in response(bridge, message(10, "Убери срок №1"))
    assert "Синтетический пункт" in response(bridge, message(11, "Задачи без срока"))
    with store.transaction() as tx:
        assert records(bridge, tx) == original
        events = list(tx.scalars(select(Audit).where(Audit.event["kind"].as_string() == EVENT)))
        assert len(events) == 2
        assert not deadlines(bridge, tx, original)[bridge.profile + ":1"]["date"]
        kinds = list(tx.scalars(select(Audit.event["kind"].as_string())))
        assert "telegram_google_agenda_read" not in kinds
        assert "personal_inbox_reminder_queued" not in kinds
    assert authority(store) == before


@pytest.mark.parametrize("state", ["halted", "recovery"])
def test_integration_stop_blocks_change_but_keeps_readable_views(personal, store, state):
    bridge, _ = personal
    schedule(store)
    response(bridge, message(1, "Задача: Синтетическая пауза"))
    response(bridge, message(2, "Срок №1: сегодня"))
    with store.transaction() as tx:
        setattr(tx.get(Control, 1), state, True)
    before = authority(store)
    assert "на паузе" in response(bridge, message(3, "Убери срок №1"))
    assert "Синтетическая пауза" in response(bridge, message(4, "Задачи на сегодня"))
    assert authority(store) == before


def test_integration_profile_and_sender_isolation(personal, store):
    bridge, _ = personal
    schedule(store)
    response(bridge, message(1, "Задача: Закрытый пункт"))
    response(bridge, message(2, "Срок №1: сегодня"))
    from command_center.personal_deadlines import render

    with store.transaction() as tx:
        assert "Закрытый пункт" not in render(
            TelegramBridge(store, bridge.client, OWNER + 1), tx, parse("Задачи на сегодня")
        )
    with pytest.raises(Denied):
        bridge.receive(message(3, "Срок №1: завтра", owner=OWNER + 1, chat=OWNER + 1))


def test_integration_missing_timezone_unknown_done_archive_invalid_dates(personal, store):
    bridge, _ = personal
    response(bridge, message(1, "Задача: Пункт"))
    assert "часовой пояс" in response(bridge, message(2, "Срок №1: завтра"))
    assert "часовой пояс" in response(bridge, message(3, "Задачи на сегодня"))
    schedule(store)
    assert "не сохранён" in response(bridge, message(4, "Срок №1: 2026-02-30"))
    assert "открытая личная задача" in response(bridge, message(5, "Срок №999: завтра"))
    response(bridge, message(6, "Готово №1"))
    assert "открытая личная задача" in response(bridge, message(7, "Срок №1: завтра"))
    response(bridge, message(8, "/archive_request 1"))
    assert "открытая личная задача" in response(bridge, message(9, "Срок №1: завтра"))


@pytest.mark.parametrize("corruption", ["date", "hash", "version", "actor"])
def test_integration_corrupt_history_fails_closed(personal, store, corruption):
    bridge, _ = personal
    schedule(store)
    response(bridge, message(1, "Задача: Пункт"))
    response(bridge, message(2, "Срок №1: сегодня"))
    with store.transaction() as tx:
        event = tx.scalar(select(Audit).where(Audit.event["kind"].as_string() == EVENT))
        bad = dict(event.event)
        bad["version"] = 2
        if corruption == "date":
            bad["document"] = {**bad["document"], "date": "2026-02-30"}
        elif corruption == "hash":
            bad["document_hash"] = "a" * 64
        elif corruption == "version":
            bad["version"] = 4
        else:
            bad["actor"] = "worker"
        # A second audit event preserves the outer chain but violates deadline history.
        bad.pop("kind")
        bad.pop("time", None)
        actor = bad.pop("actor")
        store.audit(tx, EVENT, actor, **bad)
    with store.transaction() as tx:
        with pytest.raises(Denied, match="personal_deadline_history_invalid"):
            deadlines(bridge, tx, records(bridge, tx))
