# Явные сроки задач без встреч и уведомлений

Следующий ограниченный локальный этап после установленного PR141/77b6846.
База `codex/task-deadlines` — evidence commit
`1f79fec56259cec6fad5d3024eb53687438dce1a`, содержащий unchanged PR141 source.
Origin/main после fetch f5ff8b2757b1b759b08a173fdac9d3e51f84d227.
PR141 Draft/open HEAD77b6846 и CI46374174684 success сверены заново.
Сохранять unmerged dependency chain; main не назначается базой автоматически.

## Результат

- «Срок задачи №123: завтра» или «Срок №123: 2026-12-01» — дата выполнения.
- «Убери срок №123» — убрать дату, не менять состояние задачи.
- «Задачи на сегодня», «Задачи на завтра», «Просроченные задачи»,
  «Задачи без срока» — read-only списки по пять записей и следующая фраза.
- Общие личные списки показывают явную дату; прежние undated filters исключают
  датированные задачи, calendar-period list не включает задачи после периода.

Срок хранится отдельно от reminder due_at. Не назначаются 00:00/23:59 или время
встречи. Никаких Google/event/notification/outbox-reminder действий. «К вечеру»,
день недели, дата без года и смесь даты со временем не угадываются. Явная дата
прошлого допустима для backlog (до366дней от исходного сообщения в обе стороны).
Просрочено — строго раньше сегодняшней даты владельца; сегодняшний срок не
считается просроченным. Относительные даты закреплены за local intake date,
а не моментом обработки после очереди. Требуется configured owner timezone.

Только открытые личные task records; done/archive/idea/note/reminder не меняются.
Изменения блокируются обычным halt/recovery; read-only просмотр остаётся доступен.
Исходные record documents/версии и due_at не переписываются. Существующий Audit
хранит separate deadline history с profile/actor/source fingerprint, title hash,
document hash и последовательной версией; нет нового permission system/schema/
service. Невалидная история закрывает чтение. Смена title/category делает прежнюю
дату неэффективной; archive/done исключены из чтения без возобновления задач.
Replay прежнего Telegram update не создаёт повторного изменения.

Даты не извлекаются из ранее записанных заголовков. Нужна явная команда владельца.
Задать срок не значит согласиться выполнить задачу автоматически, создать
напоминание или поставить встречу. Сроки не являются оценкой длительности/нагрузки.
Пять коротких заголовков с original /request IDs сохраняют wire budget;
страницы отражают текущий реестр, не межзапросный snapshot при его изменении.

## Проверки и статус

Локально80passed/19deselected на deadlines/workload/departments: new31pure,
previous49pure overlap. New9real-PG protocol cases локально NOT RUN:
Docker Desktop Linux engine unavailable. Linux CI проверил set/clear/replay/
restart, старые reminders/records без изменений, stop/recovery, owner/profile
isolation, отсутствие timezone, unknown/done/archive и corrupt date/hash/version/
actor. Ruff/contract/coding-requirements/diff/current-runtime-secret guard PASS;
последний не универсальный детектор секретов.

Draft [PR142](https://github.com/v71369322-lang/ai-command-center/pull/142),
HEAD `fe918a44ccbffa271e3022fa050976347d9f2e14`; merge-ref
`0c2f5ec5f494a371024a89b0fc5d41d81f522b51`; одинаковое дерево
`a76ce2327d050de51f96a3c47e2d60ff22bb0181` сверено после итогового CI.
CI46387654397 SUCCESS: **3405passed/1skipped/1warning за676.11с**.
Все40new cases (31pure/9PG) включены. Parent3365 и overlap infra1014/speech44/
local80 не прибавляются. Pytest warning: Starlette TestClient/httpx deprecation;
отдельный workflow warning: pinned Actions Node20 deprecated, forced Node24.
Python/npm advisories0; Bandit0MED-HIGH/125retained reviewedLOW. Web/browser,
rootful encrypted isolated restore/restart/persistence/permissions и Ubuntu
probes PASS. Synthetic/rootful/mock CI не заменяет VPS/rootless/systemd/phone
acceptance; нового live speed/ASR/SLA claim нет.
[Точные доказательства](../operations/PR142_CI_2026-11-30.json).

НЕ УСТАНОВЛЕНО. VPS/Telegram/Google/paid calls0, briefing activation0, merge0.
Прежнее разрешение установки PR141 не переносится на новый код или подготовку
следующего выпуска. Реальные задачи/сроки/напоминания владельца не изменены,
не копировать их в публичные тесты. Используются синтетические примеры.
Весь этап3 остаётся частичным: duration/capacity, более полная память и
согласованная проактивность/наставничество не заявлены.

Следующий безопасный шаг: отдельно согласованная подготовка exact release;
новая установка/live acceptance потребует точного отдельного разрешения.

## Ограниченная будущая приёмка

После отдельного exact release preparation/approval использовать публичные
disposable task records, не реальные задачи владельца: задать сегодня/завтра/
явную прошлую дату, оставить одну без срока. Сверить каждый список, категории и
состояния, снять один срок, повторить прежний update и проверить отсутствие
дубля. Невалидная дата, неоднозначное время, done/archive, чужой sender/profile и
обычная остановка должны отказать в изменении; чтение при остановке допустимо.
Проверить original documents/reminder due_at/права/ledger до/после и отсутствие
нового Calendar event, reminder delivery или расписания брифинга. Архивировать
только согласованные тестовые IDs. Telegram tests/PG mocks не означают новую
акустическую или телефонную проверку и не доказывают устранение всех задержек.

Fresh server/journal/source/image/backup-capacity reconciliation, stock pre/post
backups и PC decrypt/full isolated restores, install/postcheck interlocks и
rollback/data-compatibility обязательны. Не удалять прежние архивы и не менять
quota ради прохождения gate без отдельного точного согласования. Любая новая
подготовка или установка получает собственный scope и срок, не старое окно PR141.
