# PR153: подтверждение владельца после таймаута блокировки голосового worker

8 декабря 2026. Владелец «Вперед» после согласованного приоритета надёжной работы:
исправить конфликт resume, затем проверить существующий повседневный путь
голос → задачи/идеи/напоминания. Этот этап — локальная разработка и CI.
Сервер, SSH, Telegram, Google и реальные данные не затрагивались; paid AI,
deployment, merge и включение брифингов0. Предыдущее серверное окно
04:07:17–05:07:17UTC не продлевалось и не использовалось для этого этапа.

Прочитаны AGENTS/STATUS и текущий handoff. Origin/fetch/main/HEAD и actual PR152/CI
сверены: main f5ff8b2, PR152 Draft/open/unmerged/source d9901b9, CI273 SUCCESS.
Чужих изменений не было. Ветка `codex/voice-resume-contention` от checkpoint
a47e8ea, без нового worktree и без перехода на main с потерей предшественников.
Handoff сохраняется отдельно в `codex/pr153-ci-handoff`, не меняя application HEAD.

## Причина и ограниченное исправление

На PR152 два настоящих owner confirmations до TTL были отвергнуты из-за BUSY
heartbeat. `process_or_pause` ловил только точно распознанный timeout Control
admission и возвращал BUSY. Пока начинался отдельный heartbeat transaction,
блокировка успевала освободиться: в audit записывалась не наблюдавшаяся активность,
аннулирующая карточку владельца. Старый тест держал блокировку и во время
heartbeat, поэтому этот разрыв между попытками не покрывал.

Сейчас только существующий exact retryable admission timeout возвращает
внутренний `CONTENDED`. Heartbeat ничего не пишет для этого ненаблюдавшегося
состояния, даже после освобождения блокировки. `CONTENDED` не становится новым
audit/heartbeat состоянием, не означает IDLE или PAUSED и не выдаёт полномочия.
Следующая итерация заново проверяет runtime profile и Control. Старое время
heartbeat не обновляется вымышленным свидетельством работоспособности.

Advisory-leader BUSY остаётся BUSY и по-прежнему запрещает resume. Actual
STARTED/PROPOSED/FAILED, неизвестные события, source/epoch/TTL, budget, approvals,
полная audit history, source pinning и проверки внутри `_resume_locked` не
ослаблялись. `telegram_control.transport_only` **не менялся**. Ошибки audit,
другие SQL-запросы/SQLSTATE и revocation остаются fail-closed. Контрольные
состояния не исправляются прямой записью в БД.

Изменены voice_worker.py и тесты. Новых моделей, зависимостей, сервисов,
постоянных состояний БД, настроек или полномочий нет. Старые BUSY audit events
не переписываются; старые отклонённые карточки не превращаются в действующие.

## Версия и проверки

[Draft PR153](https://github.com/v71369322-lang/ai-command-center/pull/153),
base unmerged PR152 `codex/telegram-send-failure-diagnostics` /
`d9901b93943b362ac3f4a3c1e353407c1a56de83`.
Final source: `62b3dc289497d63fd5e19249a7a80e991d40b8fb`.
Фактический merge-ref: `2f013341bd56260b82dab9c1f01b50ca917f57ee`.
Source/merge tree: `0e05e3045ffa620095b6b6a19b054ca106cd6670`, совпадение проверено.

- Ruff src/tests/scripts/infra/vps, оба contract exports и проверка текущих
  synthetic credential values прошли; последняя не универсальный secret detector.
- Host offline/finite-diagnostics: 42 passed / 0.99s.
- Выбранные host проверки смешанного текста/явных сроков: 14 passed / 0.32s.
- Новые PG/control/worker тесты: 70 collected; collection не выдаётся за execution.
- Локальный PostgreSQL/container run **NOT RUN**: Docker Desktop Linux daemon
  выключен, pipe отсутствует. Ошибка prerequisite сохранена. Старый образ не
  перемаркировывался, новый образ локально не собран. Другие проекты и их
  контейнеры не запускались ради тестов. Реальный PostgreSQL есть в штатном CI.

Новые PG-тесты держат настоящий Control lock, получают admission timeout,
освобождают lock **до** heartbeat, проверяют отсутствие новых audit writes и
успешный подлинный owner callback. Отдельный настоящий advisory lock подтверждает,
что лидерская занятость остаётся барьером. Дополнительно прямой BUSY heartbeat
отклоняется старым строгим projection. Существующие проверки audit timeout,
contention после скачивания, source/TTL/budget/duplicates сохраняются.

[CI274](https://github.com/v71369322-lang/ai-command-center/actions/runs/47993555766)
завершился SUCCESS на финальном source62b3dc2 и указанном merge-ref.
Фактические checkout и final cloud gate в журнале подтверждают merge2f01334;
его tree совпадает с source. Оба jobs завершились SUCCESS.

- Основной набор: **3742 passed, 1 skipped, 2 warnings / 827.36s**.
- Отдельный infra/vps набор: **1014 passed / 86.20s**.
- Отдельный speech job: **44 passed / 0.55s**, source-pinned image/import PASS,
  speech dependency advisories0. Пересекающиеся наборы и local counts не складываются.
- Python64 dependencies/advisories0, npm advisories0; Bandit medium/high0,
  reviewed low127. Warning Starlette/httpx и Pydantic alias не скрывались;
  GitHub actions также предупреждают о Node20/punycode deprecation.
- Clean-source/static/security, isolated encrypted PG restore, Telegram transition,
  container restart/persistence, независимый watchdog/exact resume, runtime boundaries,
  fake Telegram service, deployment/profile restore, operations mailbox/permissions и
  Ubuntu24.04 networkless/read-only prerequisites прошли. Cleanup owned CI services PASS.

CI использует rootful synthetic containers. Это не VPS/rootless/systemd/iPhone
acceptance и не новые реальные ASR/Telegram/Google операции. Неиспользуемые ныне
coding-регрессии остаются в штатном CI и не активируют AI-разработчика на сервере.

## Повседневные поручения: используем готовые компоненты

Существующий `test_mixed_inbox` проверяет сохранение исходной расшифровки,
ручную коррекцию, выбор task/idea/reminder, распределение Vanilla & Sugar/LNAuto,
отсутствие придуманных сроков у задач/идей, точное время reminder, один результат
после restart и отсутствие дублирования. `test_mixed_review` проверяет длинный
public voice fixture и отдельные выбранные literal spans, реальные owner callbacks,
конкурентные повторы и устаревшие карточки. `test_spoken_reminder_minutes`
проверяет 9:15 вместо 9:00 и отказ при невозможных минутах. Они включены в полный CI.

Это actual PostgreSQL с synthetic ASR/Telegram/Calendar, а не новый телефонный
sample и не запись в Google. Некоторые synthetic тесты вызывают fake Calendar
create; настоящего Google/API-вызова нет. Автоматического преобразования любой
идеи в задачу или выдумывания сроков эти проверки не разрешают. Механизм уже
реализован, второй Inbox и новый registry не создаются.

## Продолжение и ограничения

PR153 не установлен. Последняя проверенная production версия — PR152, свежий
voice SENT51.997s и text SENT9.548s после intake. Эта локальная доработка не
доказывает ни меньшую задержку, ни успешный live resume новой версии. Её критерий
после отдельного release: остановка и новая настоящая owner card, затем resume
при обычном работающем voice worker без временного operator pause, без выдачи
paid rights и без возобновления старых задач.

После финального CI следующий отдельный шаг — конкретная серверная подготовка
этого SHA: новое ограниченное разрешение, read-only reconciliation, exact образы,
stock prepare/inspect/capacity и защищённый review package. Установку согласовывать
после готового пакета; не менять квоту и не удалять копии из прежних списков.
Ранее разрешённая версия/список/окно не покрывают этот выпуск. Откат — только
после data/binding compatibility и отдельного exact решения, без restore-over-primary.

Общий этап3 частичный. Надёжность ежедневных поручений и напоминаний остаётся
приоритетом. Нагрузочный benchmark, новая модель, платный AI, Google writes,
брифинги и следующий этап памяти/Decision Log этим handoff не активируются.
[Точные metadata](../operations/PR153_CI_2026-12-08.json).
