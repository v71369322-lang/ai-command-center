# PR142: готовый пакет сроков задач

Финальная сверка 2026-11-30T09:45:30.332617+00:00. **ПОДГОТОВЛЕН, НЕ УСТАНОВЛЕН**.
«Давай» владельца относится к подготовке выпуска после verified PR142. Scope
2026-11-30T09:39:17+00:00 — 2026-11-30T10:39:17+00:00: preparation/read-only only,
не installation/retention/quota activation/paid/provider/briefing permission.
Не продлевать окно и не переносить его на новый source или установку.

## Exact source и пакет

Draft PR142, source `fe918a44ccbffa271e3022fa050976347d9f2e14`; база unmerged PR141/77b6846 сохранена.
Origin/main после fetch f5ff8b2757b1b759b08a173fdac9d3e51f84d227.
CI46387654397 SUCCESS3405passed/1skipped/1warning за676.11с. HEAD и merge0c2f5ec5,
tree a76ce2327d050de51f96a3c47e2d60ff22bb0181 совпали. Все40new cases включены,
overlap1014/44/local80 не складывать. Starlette warning и отдельный Actions
Node20/forced24 warning не скрыты; advisories0/Bandit0MED-HIGH/125reviewedLOW.
Local PG NOT RUN (Docker unavailable), Linux CI PASS; не выдаётся за live acceptance.

- Candidate `ad5edc0700018648028fef8c2db6e2bc87df016f8257bd61edbea2ef51deecb0`.
- Preparation `5e149566a21104a415c8a0212fdbf7e1ff423154ff55c04b867a5f12cea871e5`.
- Source bundle SHA256 `6d477a6876fd561f3f407cccd17a3f8577ad98dc28a4bcf221d66c843e7dfe63`.
- App `sha256:8da87232ca09dc64f6c75428a61e41f9e890676e89f6f30a7901369fbc0dc516`.
- Speech `sha256:5c4ba6efa8b6c8ed982a3ceed2526dd2ef258537542352f87ee0b6f20e05cbd2`.
- Каталог `/home/acc-control/jarvis-deadlines-fe918a4-release/candidate`.

Один exact-source build, один stock prepare/inspect; relabel старого image0,
apply0/reconcile0/runtime restart0. Source bindings новые, прежние модель и
Calendar keys/read-write capabilities неизменны. Provider calls0, модель не
скачивалась. Schema/services/permissions/SSH/units/credentials/другие проекты
не менялись. Новая release/activation authorization отсутствует.

## Фактическое рабочее состояние и ёмкость

Live PR141/77b6846, bundle137b5245df95eff76fbec6afbab857bf05cf07c0304fa8662fc6e3e84657af97,
оба журнала VERIFIED. Те же5IDs/start/images/noOOM/restart0 до/после подготовки,
основная DB сохранена. OPEN126/auditPASS/actual4/reserved0/uncertain0, fresh
Telegram/voiceIDLE. Developer services stopped, брифинги off/attention unchanged.
Новых Telegram/Google/paid calls0. Личные records/reminders не менялись.

Все27archive names/bytes/SHA и latest совпали до/после. Delete0, active512MiB
неизменён; used334481520B/free202389392B. Stock capacity inspection
READY_WITHOUT_ROTATION, remove_exact_files пуст, новые DB archives не создавались.

Для нового scope используется **штатный inspect(archive_bytes=...)** с текущим
измерением, а не историческое допущение о размере базы. Pg_dump7986960B
прочитан только в RAM и освобождён. Assumption = max(исторический максимум,
2×(fresh dump+65536B envelope allowance)), до существующего предела65MiB.
Получено16104992B на copy;3copies+2MiB reserve
требуют50412128B. Прогноз достаточен без удаления архивов.

Это прогноз с запасом роста, **не гарантия трёх одновременно максимальных65MiB
архивов**. Исторический helper использовал такой дополнительный worst-case reserve;
его не переносили слепо в новое окно. Production writer quota512MiB, per-dump64MiB,
filesystem reserve1GiB, crypto/restore/audit/source guards не изменялись. Перед
установкой требуется новое RAM-измерение/stock forecast; при недостатке остановиться,
не удалять/поднимать quota/ослаблять writer. После prebackup дополнительно сверить
фактический остаток под apply и postbackup+2MiB до изменения runtime.

## Защищённая PC копия

`C:/Users/Zver/.codex/private-backups/jarvis-2/deadlines-prepare-20261130-0939` — owner/System-only ACL проверен. Ciphertext2821995B,
SHA256 `d7656eee868dcdc57f55605794deea592588ff801de24efaac8b64e1a15f20d5`. Независимая расшифровка в памяти подтвердила все
source/prepared file pins, прежнюю модель и Calendar keys/capabilities.
Plaintext keys/dumps0. Начальная ошибка старого suffix пути в local verifier
исправлена в helper; пакет не пересоздавался и production source не менялся.

Пакет не содержит свежий DB dump, model/image payload; он не заменяет stock
pre/post DB backups, full isolated restores или полный offsite/RPO/RTO.

## Следующий конкретный scope для отдельного подтверждения

Установка **PR142/fe918a4**, именно этих candidate/preparation, cap512MiB без
изменения, в новом часовом окне от ответа владельца:

1. Fresh source/CI/journals/images/archive/custody/RAM-dump/capacity reconciliation.
   Если preconditions изменились — до apply остановиться, не ослаблять gates.
2. Stock prebackup, protected PC copy/decrypt/full rootless networkless disposable
   restore/audit anchor. Сохранить все27старых архивов. Проверить остаток под ещё
   2фактических copies+2MiB. Никакой rotation не разрешается автоматически.
3. Один existing-interlocks apply с activation backup; при ошибке сначала
   фактический результат. Не повторять apply/не подменять журналы. Stock reconcile
   только при всех exact preconditions/postchecks. Primary не восстанавливать.
4. Owner resume при необходимости, без старых cancelled. Максимум4public
   disposable tasks: today/tomorrow/явная прошлая дата/без даты. Проверить списки,
   снятие срока и повтор такого же значения, done/archive exclusions и отказ
   неоднозначному времени. Только тестовые IDs изменять/архивировать. Реальные
   task documents/deadlines/project assignments/priorities/reminder due_at до/после
   сверить; новых уведомлений/Calendar events не создавать. Replay/restart PG
   tests не выдавать за повтор одного реального Telegram update из браузера.
5. Postbackup/PC decrypt/full isolated restore; final VERIFIED/source/runtime/
   permissions/heartbeat/OOM/ledger checks и independently verified installed
   encrypted recovery copy. Резервные архивы и действующие личные напоминания сохранить.

Paid AI, Google reads/writes, включение брифингов, merge, retention/удаление,
quota/access/SSH/daemon/credentials/другие проекты не входят в этот scope.
Весь этап3 не закрыт: duration/capacity, расширенная память и согласованная
проактивность/наставничество остаются отдельными пунктами.

[Публичные pins и фактическая сверка](../operations/PR142_RELEASE_PREPARED_2026-11-30.json).
[Feature/CI handoff](JARVIS_TASK_DEADLINES_2026-11-30.md).
Private operator checkpoints `.runtime/deadlines-release`.
