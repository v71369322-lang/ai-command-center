# Предложение плана дня и недели — локальная разработка

## Финальный checkpoint

Draft [PR146](https://github.com/v71369322-lang/ai-command-center/pull/146),
base PR145 `8210f7ecd96d832aa018ccb79065f58ba93e1e35`,
source `ac8fc2de9f12b0d71935da9c2a8cab0cb0cf80a7`,
merge-ref `36842fa6619040aa11f827e1f7d07a1acc837408`, identical tree
`cd25d2b5dc708b4fcfa0532433936662889c5e7e` повторно проверены после CI.
[CI47308167662/run262](https://github.com/v71369322-lang/ai-command-center/actions/runs/47308167662)
SUCCESS: **3566 passed /1 skipped /2 warnings за605.56с**.
Все38новых cases (29pure+9real-PG/mock) включены в полный unfiltered tests/.
Пересекающиеся local103/infra1014/speech44 не складываются с основным набором.
Оба jobs SUCCESS; нет failed/retried запусков этого SHA.

Ruff/API+coding contracts/current-runtime-secret guard/diff PASS. Dependency/static
security gates PASS, npm advisories0, speech dependency audit0. Существующие
Starlette-httpx и Pydantic Field-alias warnings сохранены; также Actions
Node20→forced24/punycode, pip audit/root-user notices и Docker disable-token
flag-name warning. Ничего не отключалось ради успешной проверки.
Encrypted networkless audit restore, rootful transition/reply-loss/reconcile,
restart/persistence/permissions/web/Ubuntu prerequisite probes PASS; это не
rootless/systemd/VPS/phone/ASR acceptance. Сохранённые developer synthetic smokes
не означают повторного включения AI-разработчика на сервере.

Дополнительный локальный infrastructure run не собрался на Windows:8collection
errors из-за отсутствующего Linux fcntl. Не считать PASS и не заменять заглушкой;
тот же полный набор в Linux CI —1014passed. Новые PG локально collected-only,
но в полном CI прошли. Предварительные pending записи ниже исторические.

Все возвращённые события консервативно заняты: существующий reader не передаёт
transparency, поэтому даже событие со статусом «свободен» может блокировать окно.
Это не Google free/busy API и не полный оптимизатор. Повторный запрос нужен для
актуализации; ранее сохранённый Update возвращает исходный snapshot.

**НЕ УСТАНОВЛЕНО.** VPS/Telegram/Google/paid/briefings0. Последняя live проверка
3декабря остаётся датированной. Следующий разрешаемый шаг — часовая read-only
сверка VPS и подготовка exact PR146/ac8fc2d штатными build/prepare/inspect с
проверкой backup headroom и защищённым PC пакетом; без apply/Google/paid.
Квота512MiB/все архивы сохраняются; при нехватке места остановиться, не чистить.
Затем exact candidate/preparation approval перед install/postcheck/owner UI тестом.
Этап3 частичный; 4–6 не начинаются этим выпуском.

Следующий ограниченный пункт этапа 3: «План на завтра с 09:00 до 18:00»,
«План на сегодня с 10:00 до 17:00», «План на неделю с 09:00 до 18:00».
Без интервала запрашивается уточнение, Google не вызывается. Интервал действует
только для запроса, ежедневно, включая выходные; рабочие часы не сохраняются.

Переиспользованы owner Telegram agenda, существующий подписанный Calendar reader,
Audit, task deadline/effort/priority/title/source guards и прежняя доставка ответа.
Новых сервисов, моделей, схемы, полномочий, расписаний или зависимостей нет.

## Правила предложения

- Сведения только основного Google Calendar, без гарантии полноты обязательств.
- Занятые пересекающиеся интервалы объединяются, события целого дня блокируют
  день с исключающим концом Google. Время переводится в timezone профиля.
- Прошедшие минуты не предлагаются; текущая неполная минута округляется вверх.
- Неполная выдача/truncated, отсутствие конца, неверный интервал, timezone или
  границы ответа блокируют предложение. Ошибка чтения не означает пустой календарь.
- Только active task с заданным сроком в соответствующий день. Без срока,
  просроченные, другие состояния, идеи/заметки/напоминания не размещаются.
- Явная owner priority, затем существующий порядок сохранения. Длительность
  берётся только из проверенной оценки; отсутствие оценки явно подсчитывается.
- Задачи не дробятся; 20% свободных минут резервируются с округлением вверх.
  До 3 предложений для одного дня; недельный обзор — до 1 в день, максимум 7.
  Это ограниченная выборка, не оптимизатор всех задач. Названия сокращаются;
  оригиналы доступны по /request. Неразмещённые остаются в реестре.
- HTTP вне DB transaction; stop/epoch после чтения отбрасывает результат.
  Повтор сохранённого Update возвращает snapshot без нового Google вызова.
- Только предложение: сроки/status/project/оценки/Calendar/уведомления не меняются.

## Проверки и границы

База: `codex/telegram-poll-recovery-release`/895f9ce, включающая PR145/source8210f7e.
Отдельная ветка `codex/calendar-day-planning`; main f5ff8b2 проверен после fetch,
PR145 open/Draft/unmerged, CI47036170026 success повторно подтверждён.
Новая реализация зависит от этой неслитой цепочки; main не назначается базой.

Локально: 103 passed /27 integration deselected по day planning/effort/deadlines/
workload, включая 29 новых pure cases. Девять новых real-PG/mock-calendar cases
собраны, но НЕ ЗАПУЩЕНЫ локально: Docker Desktop engine недоступен. Полный CI
не заменяется этими проверками. Ruff и API contract/diff проверяются перед commit.
Недельный wire-budget с длинными emoji проверен после исправления размера ответа.

VPS, Telegram, настоящий Google и платные AI не вызывались; брифинги не включены.
Новая функция НЕ УСТАНОВЛЕНА. Последняя серверная проверка — PR145 3 декабря;
она не является свежей проверкой 4 декабря. Этап 3 остаётся частичным.

Первоначальный следующий шаг: финальный exact-source CI и Draft PR (выполнен выше), затем отдельно согласованные
prepare/inspect/backup/exact install/postcheck. Действующие старые окна отсутствуют.
Live acceptance требует отдельного Google-read scope, без записи событий:
проверить одно заданное окно, настоящее занятое время, резерв, отсутствие дублей
и неизменность реальных задач. До этого mock не выдаётся за live результат.
