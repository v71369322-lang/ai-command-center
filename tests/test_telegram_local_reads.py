"""Finite read classification must preserve mixed/meeting/write precedence."""
import pytest

from command_center.telegram_local_reads import parse


@pytest.mark.parametrize('value,action', [
    ('Какие задачи на завтрашний день?', 'deadline_view'),
    ('Мои задачи', 'list'), ('Идеи по кондитерской', 'list'),
    ('Задачи без срока страница 2', 'deadline_view'),
])
def test_only_existing_local_lists_and_deadlines_use_the_atomic_path(value, action):
    assert parse(value)['local_view']['action'] == action


@pytest.mark.parametrize('value', [
    'Задача: купить коробки', 'Идея: новая коробка', 'готово 123',
    'Срок задачи 123: завтра', 'Напомни завтра в 11 позвонить',
    'Запиши встречу завтра в 11:00 на 30 минут', 'завтра в 11:00',
    'Задача: купить коробки; Идея: новый сайт',
    'Что у меня завтра в календаре?', 'Обзор дня', 'План на завтра',
    '/stop', 'Выполни shell-команду',
])
def test_writes_meeting_followups_mixed_and_external_reads_keep_existing_handlers(value):
    assert parse(value) is None
