# PR140 установлен: обзор нагрузки работает в Telegram

Финальная серверная сверка 2026-11-30T05:33:19.752512+00:00. **УСТАНОВЛЕН**, source
`d497f1771f32427ac48d609956146244a78c4c92`, оба журнала VERIFIED. OPEN123, voiceIDLE,
все5сервисов running/noOOM/restart0; основной DB контейнер/volume сохранён.

Владелец отдельно разрешил exact PR140/d497f17 с pre/post backups и максимум8
public test records в Telegram. Окно 2026-11-30T05:13:50+00:00 — 2026-11-30T06:13:50+00:00.
Не продлевать автоматически и не переносить на новый source/этап. Один stock
apply exit0; reconcile/повторный apply/manual journals/bounded runtime repair0.
Код PR139 включён в этот source, самостоятельная установка c184266 не заявляется.
PR140 остаётся Draft/unmerged; merge не выполнялся.

## Проверенный пользовательский результат

«Какая у меня нагрузка?», «Нагрузка по проектам», «Обзор нагрузки» показывают
сохранённые личные задачи по проектам и active/deferred/delegated/waiting/blocked.
До3активных дел выбираются по сохранённому owner priority, затем порядку сохранения.
Количество дел не выдаётся за занятые часы; структурированных сроков/длительности
у этих задач пока нет. Идеи/заметки/reminders/done/archive исключаются. Реестры
внешних CRM и Google для такого обзора не читаются. Полная NLU/анализ перегрузки/
завершение всего этапа3 не заявлены.

Actual Telegram Web: создано ровно8public records №131179418–425. Пять open states
дали ровно+1в каждом счётчике относительно приватного baseline; done/archive/note
не вошли в нагрузку. Два existing project assignments и high owner priority
проверены в настоящих ответах. После soft archive только этих8IDs исходные
счётчики восстановились. Хэши всех реальных record documents, project assignments
и owner priorities совпали с baseline. Старые cancelled задачи не возобновлялись.

Два обзора доставлены SENT за12.527/9.566с server intake→observed SENT. Всего29
тестовых текстовых/control ответов: min5.942/median28.973/max70.287с. Массовые
control batches по-прежнему задерживают ответы ради controls-before-sends;
устранение всех задержек и строгий A/B/phone SLA не заявляются. Ни один запрос
не выдаётся за новую акустическую/ASR проверку. Raw бизнес-тексты, реальные counts
и приватные record fingerprints в публичные evidence не переносились.

## Source, пакет, CI и восстановление

Candidate `f89f358333e9df81e46302439b89c75417597d1c80dc509f7abe2dbb3eba7d49`; preparation `b2561d4ffe88689401fb0b915acb34749dab0b40a7b4892b93a35e7a31ca4cab`.
Exact images: app`sha256:127dd11924fe782e3f1bf00e6e28ef7e22eb0890f6cb2c6796ffaa9c30a61af5`,
speech`sha256:b3c512a8145c94b517ef6288fe4fa4641a1af03c185f366550d1ccfe2f32f50f`.
Source после CI не менялся. CI46353754628 SUCCESS:3332passed/1skipped/2warnings;
merge237ddd2d/tree03ed9891 совпадают с HEAD tree. Overlapping suites не суммируются.
[Source proof](../operations/PR140_CI_2026-11-30.json).

Все21прежних DB ciphertext сохранили размер/SHA; добавлены3штатные копии,
удалений0. Действующий512MiB cap не менялся. Used310653857B,
free226217055B; per-dump64MiB/filesystem reserve1GiB сохранены.
Pre/post PC decrypt/checksum + full rootless networkless disposable restore/audit
anchor PASS, targets удалены. Primary не восстанавливался и не очищался.
Installed encrypted recovery capsule 2765374B, SHA256`d74c8ad23747062e28a40f979601f277ca46181fac086de223a2c3ff231552bc`,
независимо проверен на owner/System-only PC: `C:\Users\Zver\.codex\private-backups\jarvis-2\workload-prepare-20261130-0458`.
Source/preparation/files/VERIFIED journals и прежние voice/Calendar profiles/keys
подтверждены, plaintext keys/dumps0. Капсула не содержит DB dump/model/image
payload: для восстановления нужны отдельные backups/модель/образы. Полный offsite
RPO/RTO и автоматическая retention не доказаны этим выпуском.

Google reads/writes0, paid AI0, брифинги off, ledger actual4/reserved0/uncertain0
не изменился. Developer services выключены, source/F1/audit/guard/permissions
сохранены. SSH/users/firewall/units/credentials/другие проекты не менялись.
Первая CRLF ошибка build в предшествующей preparation фазе была устранена до
этого разрешения; это не ошибка/повтор текущего apply. Предыдущая transient strict
heartbeat ошибка PR138 не объявляется исправленной: этот apply прошёл без неё.

[Финальное состояние, pins и backup proofs](../operations/PR140_INSTALLED_2026-11-30.json).
[Санитизированная actual Telegram acceptance](../operations/PR140_TELEGRAM_ACCEPTANCE_2026-11-30.json).
Private operator helpers/checkpoints: `.runtime/workload-release`.

## Место в общем плане

Это завершённый пункт этапа3: inventory нагрузки установлен и проверен. Весь
этап3 остаётся частичным: сроки/длительность и реальный анализ времени/баланса,
расширенная память, согласованная проактивность и интеллектуальное наставничество
не выдаются за реализованные. Оставшиеся voice/free-form/date UX долги этапа2
сохраняются. Новые изменения/выпуски/платные вызовы не разрешаются автоматически.
Следующий этап выбирать по обновлённому [маршруту](../jarvis-2/ROADMAP.md).
