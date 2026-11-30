# PR142 установлен: сроки задач и списки по датам

Финальная сверка 2026-11-30T10:20:36.267839+00:00. Установлен source `fe918a44ccbffa271e3022fa050976347d9f2e14`,
candidate `ad5edc0700018648028fef8c2db6e2bc87df016f8257bd61edbea2ef51deecb0`, preparation `5e149566a21104a415c8a0212fdbf7e1ff423154ff55c04b867a5f12cea871e5`.
Один штатный apply exit0, оба журнала VERIFIED; reconcile/повторный apply/ручная
подмена журналов не потребовались. PR142 остаётся Draft/open/unmerged, база PR141
сохранена; source после CI не менялся.

## Использование

- «Срок задачи №123: завтра» — дата выполнения без выдуманного времени.
- «Срок №123: 2026-12-01» — явная дата; «Убери срок №123» — снять срок.
- «Задачи на сегодня», «Задачи на завтра», «Просроченные задачи», «Задачи без срока».
- Для следующей страницы: «Задачи без срока страница 2»; полный текст через /request.

Дата выполнения сама по себе не назначает уведомление или встречу в Google.
Напоминания сохраняют отдельное due_at. Разбор даты детерминированный, смесь даты
и времени отклоняется; естественное понимание любого поручения не заявлено.

## Настоящая проверка Telegram

В существующей owner-сессии подтверждены /resume и свежая карточка epoch128;
текущий контроль OPEN129, actual4/reserved0/uncertain0, audit/ledger PASS.
Созданы ровно четыре публичные тестовые задачи №131179525–528. Проверены сегодня
(30 ноября), завтра (1 декабря), прошедшая дата (29 ноября), отсутствие срока,
повтор без дубля, отказ неоднозначному времени, снятие срока, исключение выполненной
и архивной задач. Восемь настоящих ответов совпали с проверенными source-render
snapshots и наблюдались в UI. Все четыре тестовые записи архивированы; восстановимы.
Реальные записи, проекты, приоритеты, сроки и документы напоминаний совпали с
приватным baseline; все пять дельт открытых состояний вернулись к нулю.
В Git нет реальных названий/числа задач/record fingerprints/содержимого ответов.

Все 26 выбранных ответов SENT; intake→observed SENT
min 6.170, median 12.556, max 33.228с.
Восемь отчётов: 10.415–17.243с. Это ограниченная текстовая проверка, не новый
ASR/телефонный тест, строгий A/B или гарантия скорости любых сообщений.

## Версия и сохранность

CI46387654397 SUCCESS:3405passed/1skipped/1warning за676.11с, включая40новых
кейсов (31pure+9PG); пересекающиеся1014/44/local80 не складываются.
HEAD fe918a4 и merge0c2f5ec5 имеют одинаковое дерево a76ce232.
Локально19PG deselected (Docker недоступен), не PASS. Ruff/contracts/secret guard PASS.
Starlette TestClient/httpx warning и отдельный pinned Actions Node20/forced24 warning
сохранены; advisories0, Bandit0MED-HIGH/125reviewedLOW. Rootful CI не заменяет VPS.
На VPS пять exact-pinned сервисов running/noOOM/restart0, primary DB тот же;
developer worker/broker/watchdog stopped, Telegram/voiceIDLE heartbeat свежие.
Новые сервисы, schema, SSH/firewall/units/access/credentials не добавлялись.
Paid AI/Google reads/writes0; автобрифинги off, прежний attention profile сохранён.

Все27старых DB archives сохранены с теми же bytes/SHA, добавлены3новых,
удаление0, quota512MiB не менялась: used358486293B/free178384619B.
Свежий RAM-only dump7991677B; штатный capacity inspect с измеренным forecast
2×(dump+65536B)/copy + общий2MiB резерв потребовал50440430B для3копий.
Это не гарантия трёх максимальных65MiB dumps. Hard writer quota512MiB,
per-dump64MiB и disk reserve1GiB неизменны; фактический остаток проверен после
prebackup до runtime mutation. Ротация не выполнялась.

Pre/post ciphertext скопированы на защищённый PC, независимо расшифрованы и
проверены. Оба полных штатных восстановления/audit PASS в одноразовой rootless
среде network=none/tmpfs512MiB/memory1GiB с TCP readiness. Primary restore0,
plaintext dump/keys на диск не записаны. Installed recovery capsule
2821947B/SHA256 `6f68f18427fa7dfcff58161f8e9f5cd2da17147df59df7be80aa556c4d9ba3d1` независимо проверена на PC: source/file pins,
оба журнала и прежние voice/Calendar profiles/keys совпадают. Капсула без DBdump,
model/image payload; не выдаётся за полный offsite RPO/RTO или резерв образов.
Одна локальная попытка проверки postbackup до окончания копирования дала
FileNotFoundError; после завершения той же копии проверка прошла, серверный backup
и apply не повторялись. Windows python alias заменён действующим .venv interpreter.

## Границы и продолжение

Точное разрешение: 2026-11-30T09:53:35+00:00 — 2026-11-30T10:53:35+00:00; только этот
source, штатные backups/restores/install, максимум4public test records и архив
только этих IDs. Окно не продлевать. Merge, следующий выпуск, удаление архивов,
изменение quota, внешние права, платные AI, Google и брифинги не разрешены.
Рабочее ядро этапа2 доступно; этап3 остаётся частичным. Следующие отдельные задачи:
оценка длительности/доступной нагрузки, релевантная память и управляемая проактивность.
Этапы4–6 этим выпуском не закрыты.

Доказательства: [сервер](../operations/PR142_INSTALLED_2026-11-30.json),
[Telegram](../operations/PR142_TELEGRAM_ACCEPTANCE_2026-11-30.json),
[CI](../operations/PR142_CI_2026-11-30.json).
