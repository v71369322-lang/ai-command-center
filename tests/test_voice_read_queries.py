import pytest

from command_center.personal_deadlines import parse as deadline_parse
from command_center.voice_read_queries import parse


@pytest.mark.parametrize('value', ['Какие задачи на завтрашний день?',
    'Какие у меня задачи на завтра?', 'Какие у меня завтра задачи?',
    'Какие у меня дела на завтрашний день?', 'Покажи задачи на завтрашний день',
    'Какие задачи у меня завтра?', 'Какие дела на завтра?'])
def test_screenshot_question_is_a_read_not_a_record(value):
    expected = {'action': 'deadline_view', 'period': 'tomorrow', 'page': 1}
    assert deadline_parse(value) == expected
    assert parse(value)['local_view'] == expected


@pytest.mark.parametrize('value', ['Мои задачи', 'Мои идеи', 'Мои заметки', 'Мои напоминания',
                                 'Мои планы', 'Задачи без срока', 'Задачи на сегодня'])
def test_existing_local_views_are_read_only(value):
    assert parse(value)['local_view']['action'] in {'list', 'deadline_view'}


@pytest.mark.parametrize('value', ['Что у меня завтра?', 'Покажи календарь на сегодня',
                                 'Расписание на неделю'])
def test_agenda_reads_reuse_existing_intent(value):
    assert parse(value)['kind'] == 'calendar_agenda' and 'local_view' not in parse(value)


@pytest.mark.parametrize('value', ['Какие мои приоритеты по неизвестному разделу?',
                                 'Что у меня завтра и перенеси встречу?'])
def test_unsupported_or_mixed_question_clarifies_without_mutation(value):
    assert parse(value)['clarify'] is True


@pytest.mark.parametrize('value', ['Задача: купить упаковку', 'Запиши идею: открыть отдел',
    'Напомни завтра в 11:00 позвонить', 'Готово №123', 'Срок №123: завтра',
    'Перенеси встречу на завтра', 'Не показывай мои задачи',
    'Заметка: Какие задачи на завтрашний день?', 'Выполни shell-команду', 'Брифинги: включить'])
def test_mutations_and_quoted_questions_never_auto_execute(value):
    assert parse(value) is None


def test_explicit_and_unrecognized_planning_windows(monkeypatch):
    monkeypatch.setenv('F1_ASSISTANT_ONLY', '1')
    assert parse('План на завтра с 09:00 до 18:00')['window'] == ['09:00', '18:00']
    assert parse('План на завтра с девяти утра до шести вечера')['window'] is None
