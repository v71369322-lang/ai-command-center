# Правильная дата и отправка готового голосового ответа

Владелец «Продолжай» разрешил следующий локальный ограниченный ремонт после
проверки PR147: дата заголовка и ожидание голосового ответа. Разрешены обычные
edits/tests/commit/Draft PR. Новый server deployment/merge/paidAI/внешние права/
Google writes/briefing activation этим заданием не разрешены.

## База и изменения

Ветка codex/voice-reply-latency создана от проверенного40d3a39904833abd3c96a36a8a81620dda46da42.
Сохранена цепочка не объединённого PR147/source60f6d44 и его operational evidence.
PR147 open/unmerged, mergef348627/tree f875cf9 и CI47426231357 SUCCESS проверены
при входе; main не назначался базой вместо фактического предшественника.

1. `personal_deadlines.overview` отображает tomorrow date в заголовке списка на
   завтра. Существующий фильтр today+1 и преобразование timezone не изменены.
   Для today/overdue/undated сохранена reference date. Нет изменений данных/сроков.
2. `voice_read_queries.pending_query` переиспользует прежний profile-scoped выбор
   QUEUED без COMPLETED. Он применяется как scheduling hint в существующем poller,
   без выдачи read authority. `collect` по-прежнему проверяет полный audit и все
   Query.pending guards; сообщает poller только о найденной работе.
3. `TelegramBridge.poll_once` не ждёт долгий getUpdates при уже готовом voice query.
   Все fetched controls выполняются первыми. Старые готовые ответы отправляются
   перед voice Calendar HTTP; голосовой ответ — перед фоновым reminder collection,
   в том числе при появлении query между peek и collect. Общий20-delivery budget,
   существующий sender/UNKNOWN/UNCERTAIN/lease/source/epoch/fencing сохранены.

Не добавлены услуги, потоки, модель, новые permissions или миграция. ASR worker
не менялся. Источник43.414s live latency — один предыдущий пример; перестановка
известных стадий не доказывает причину всей задержки и не обещает нового SLA.
Стоимость full audit не ослаблялась и не кэшировалась.

## Проверки до CI

- Local91passed/9PG-dependent deselected: новый poll-order protocol и date boundary
  scope вместе с существующими read aliases/batch/deadline pure checks.
- Новых22cases:14pure (7date/7poll scheduling),8real-PG/mock HTTP.
- PG8 collected-only локально: Docker Desktop Linux engine pipe отсутствует.
  Docker daemon не запускался; это не PG PASS. Полный synthetic CI обязателен.
- Ruff по src/tests/scripts/infra, API/coding contract checks, diff PASS.
- Pure scheduling clock доказывает порядок без реального ожидания, не live speed.
  PG cases проверяют готовый query, race после peek, поздний /stop, общий20budget,
  completion dedupe/profile isolation, изменённый source/audit и отправку обычного
  ответа перед voice Calendar HTTP. Подтверждение полномочий не заменено stub-тестом.

Draft PR/exact source/final merge-ref/CI будут зафиксированы после создания и
завершения полного прогона. До этого CI считается NOT RUN/PENDING, не PASS.
Исторический CI PR147 не подменяет проверки этого изменения.

## Следующий безопасный шаг

Сверить итоговый CI с final source и merge-ref, сохранить exact evidence. После
этого возможна отдельно разрешённая подготовка exact release и новая read-only
VPS/capacity reconciliation. Последний датированный free40311445B меньше прежнего
3-copy forecast; не удалять архивы и не менять quota без точного нового разрешения.
В этом задании VPS/Telegram/Google/paid/briefing действий0, установка не выполнялась.
Whole Stage3 остаётся частичным. Следующий этап и другие проекты автоматически
не разрешены.
