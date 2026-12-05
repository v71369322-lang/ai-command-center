# Правильная дата и отправка готового голосового ответа

Задание владельца «Продолжай» покрывает ограниченную локальную доработку после
проверки PR147: исправить дату заголовка и порядок отправки голосового ответа.
Разрешены изменения, тесты, коммиты и Draft PR. Установка на сервер, merge,
платные AI-вызовы, новые внешние права, запись в Google и включение брифингов
в этот этап не входят.

## База и изменения

Ветка `codex/voice-reply-latency` создана от проверенного
`40d3a39904833abd3c96a36a8a81620dda46da42`. Сохранена цепочка не объединённого
PR147/source60f6d44 и отчёты его установки. При входе заново проверены открытый
PR147, merge-ref f348627, дерево f875cf9 и успешный CI47426231357.
База выбрана по фактической зависимости.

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

Новых сервисов, потоков, моделей, прав и миграций нет. ASR worker не менялся.
Прежние 43.414 секунды до полного ответа — один живой пример. Изменение порядка
стадий устраняет конкретное ожидание, но не доказывает причину всей задержки
и не устанавливает новое гарантированное время ответа. Полная проверка журнала
сохранена, её результат не кэшируется.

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

## Точная версия и CI

- [Draft PR #148](https://github.com/v71369322-lang/ai-command-center/pull/148).
- Source: `ad91ec0dd792fa2541029fa1b0d97cf036addd9e`.
- База PR: `codex/voice-read-questions`,
  `60f6d442d1bfc6a103e07040695f9b7a95ab31c9` — не объединённый PR147.
- Merge-ref: `96ff8d732bd81880c60d766e5636f877bfab0cce`.
- Дерево source и merge-ref совпадает:
  `8f63a96cd9d32ede67a94a562525fd08303c44c4`.
- [CI #266](https://github.com/v71369322-lang/ai-command-center/actions/runs/47534015439)
  завершён: **SUCCESS**, оба job успешны. Checkout в обоих журналах — указанный
  merge-ref; после завершения заново сверены текущие HEAD, база PR и оба дерева.
- Основной набор: **3634 passed, 1 skipped, 2 warnings**, 734.75 секунды.
  Все 22 новых случая включены в полный нефильтрованный набор, включая 8 PG.
- Отдельные пересекающиеся наборы: infra1014 и speech44 passed. К 3634 они
  не прибавляются; локальные 91 также не складываются с итоговым CI.
- Предупреждения: устаревшее использование httpx в Starlette TestClient и
  Pydantic UnsupportedFieldAttributeWarning в существующем password test.
  Проверки не отключались, зависимости в этом этапе не менялись.
- Статические проверки, экспорт контрактов, аудит зависимостей, контейнерные
  проверки восстановления/перезапуска/прав и Ubuntu prerequisite probe прошли.
  Это облачные rootful/synthetic проверки, не приёмка VPS/rootless/systemd/телефона.
- [Машиночитаемые результаты](../operations/PR148_CI_2026-12-05.json).

Первый [CI #265](https://github.com/v71369322-lang/ai-command-center/actions/runs/47532736780)
для `dcdd38912a5560ab55efdd852e8142ca9bbcf34f` завершился с 3632passed/2failed/
1skipped/1warning. Обе ошибки — в подготовке новых тестов: runtime role не имеет
UPDATE audit, а personal `/help` возвращает delivery ID, не inbox mapping.
Commit `ad91ec0` использует существующую synthetic admin fixture только для
искусственного повреждения журнала и фактический результат help. Права приложения,
исходный код и assertions не ослаблялись; первый прогон не считается итоговым PASS.

Отчёт сохранён в отдельной ветке `codex/voice-reply-latency-evidence` от
указанного source. Её docs-only HEAD не является application revision.
Исторический CI PR147 не подменяет проверки этого изменения.

## Следующий безопасный шаг

После итогового CI возможна отдельно разрешённая подготовка точного выпуска
и новая проверка VPS и места для резервных копий без изменений. Последнее
датированное свободное место в квоте — 40311445 байт: меньше прежнего прогноза
для трёх новых копий. Эта цифра требует свежей проверки. Удаление архивов и
изменение квоты не разрешены этим заданием.

Обращений к VPS, Telegram и Google, платных вызовов и включений брифингов в этом
этапе нет. Установка не выполнялась. Последняя проверенная установка — PR147,
`60f6d44`; её состояние не проверялось заново в данном локальном этапе.
Общий этап 3 остаётся частично выполненным. Следующий этап и другие проекты
автоматически не разрешены.
