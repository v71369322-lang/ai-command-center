# PR140: пакет подготовлен, установка ожидает отдельного разрешения

30 ноября2026; свежая сверка 2026-11-30T05:09:07.114967+00:00. **НЕ УСТАНОВЛЕН. APPLY0.**
Подготовка разрешена текущим продолжением владельца после названного шага
подготовки выпуска; это не разрешение переключить production. Scope preparation-only
2026-11-30T04:58:16.740600+00:00 — 2026-11-30T05:58:16.740600+00:00; не продлевать и не переносить
старое часовое разрешение PR138 на новую версию.

## Что войдёт в выпуск

PR140/source `d497f1771f32427ac48d609956146244a78c4c92` включает PR139 (готовые ответы до фонового сбора)
и обзор нагрузки: «Какая у меня нагрузка?», дела по проектам/пяти open states,
до3активных дел по сохранённому приоритету. Даты, длительность и занятость не
придумываются. Никаких новых таблиц/сервисов/полномочий. Общий этап3 не закрыт.
[Функция, тесты и ограничения](JARVIS_WORKLOAD_2026-11-30.md).

Итоговый CI46353754628 SUCCESS:3332passed/1skipped/2existing warnings,790.21с.
Merge237ddd2d/tree03ed9891 совпадает с HEAD tree; source после CI не менялся.
26новых pure/PG mock cases входят в полный набор, overlapping infra1014/speech44/
local36 не суммируются. Cloud/rootful не выдаётся за VPS/phone/ASR acceptance.

## Exact pins и защищённая копия

- Previous `3cf2e052c6043981ed5cc80bfd0fdff140bfeec4`, bundle `d64250c58f4211550eff89b0b33e93a3748b9108a096720b3d27210d63ba0327`.
- Candidate `f89f358333e9df81e46302439b89c75417597d1c80dc509f7abe2dbb3eba7d49`.
- Preparation `b2561d4ffe88689401fb0b915acb34749dab0b40a7b4892b93a35e7a31ca4cab`.
- Git source bundle SHA256 `fe17cd65d8f5d5906fc35a6ca738d2e7e206eb0e230b8fd425dc1ab76b9a2d2f`.
- App `sha256:127dd11924fe782e3f1bf00e6e28ef7e22eb0890f6cb2c6796ffaa9c30a61af5`.
- Speech `sha256:b3c512a8145c94b517ef6288fe4fa4641a1af03c185f366550d1ccfe2f32f50f`.
- Каталог `/home/acc-control/jarvis-workload-d497f17-release/candidate`.
- Encrypted preparation package 2765053B, SHA256 `3a4da844836afface45fbfef8a5153764800967c2eb2780041c0c908f4877c07`.

Оба образа реально собраны из exact source, relabel0. Первый shell attempt
остановился на первой строке из-за CRLF, до checkout/сборки; первичный лог сохранён.
Только shell newline исправлены, второй build SUCCESS, prepare один раз и stock
inspect PASS. Никакого apply или замены существующих образов/журналов не было.
Временный acc-f1-app:local tag восстановлен finally; running services неизменны.

PC owner/System-only `C:\Users\Zver\.codex\private-backups\jarvis-2\workload-prepare-20261130-0458`. Копия независимо расшифрована:
source/preparation/все file pins PASS, те же GigaAM model и Calendar read/write
keys/capabilities. Только source/connection bindings новые. DPAPI envelope/DB key
остались в памяти, plaintext key/dump0. В пакете нет DB dump/model/image payload;
самодостаточное offsite восстановление/RPO/RTO не заявляются.

## Production и запас копий

По свежей read-only сверке остаётся PR138/3cf2e05, оба VERIFIED, те же5IDs/starts/
images, running/noOOM/restart0; OPEN120/auditPASS/actual4/reserved0/uncertain0,
свежие Telegram/voiceIDLE. Все21DB archive SHA/size/latest совпали до/после
подготовки. Developer services и автобрифинги выключены. Новых provider calls0.

Действующий cap512MiB **не менялся**. Used287252446B/free249618466B;
stock forecast READY_WITHOUT_ROTATION, empty removal list. Даже3архива по65MiB
+2MiB (206569472B) помещаются. Per-dump64MiB/filesystem reserve1GiB сохранены.
Архивы/образы не удалялись; DB backup в preparation не создавался. Fresh prebackup
и его PC/full isolated restore выполняются только после нового install approval.

## Конкретное следующее разрешение

Установить exact PR140/d497f17 с указанными candidate/preparation pins в новом
часовом окне от ответа владельца. Сохранить все21исходных архива и cap512MiB.
Разрешение должно включать стандартный prebackup/PC/full isolated restore,
один apply/interlocks/postcheck, обычную остановку на cutover и owner resume
через настоящую Telegram карточку, только новые разрешённые поручения.

При ошибке — сначала actual target/source/images/journals/heartbeat/ledger. Не
повторять apply. Stock reconcile только при всех exact preconditions; genuine
PAUSED ждать bounded≤40с, strict freshness45с/source/profile/model не ослаблять.
Предыдущая transient maintenance RuntimeError причина остаётся неподтверждённой;
новый workload reader не выдаётся за исправление этой причины. Blind rollback
или restore-over-primary не разрешать; восстановление данных требует отдельного
подтверждения после проверки совместимости.

Acceptance — максимум8public test records с явным PR140 marker:5open states,
одна выполненная, одна предварительно архивированная и одна заметка. Проверить
два существующих раздела/приоритет, приращения к baseline и исключение done/
archive/non-task. Исходные реальные записи не менять; soft-архивировать только
созданные test IDs и вернуть исходные counts. Проверить реальные delivery times,
все SENT, audit/ledger/heartbeats/noOOM и postbackup/PC/full isolated restore.
Не выдавать mock replay за реальный Update replay или typed input за новое ASR.

Paid AI, Google reads/writes, включение брифингов, quota changes, retention deletion,
merge, SSH/users/firewall/units и чужие проекты **не входят** в будущую установку.
Полная автоматическая retention, вечный uptime и завершение всех6этапов не заявлены.
[Публичные proof/pins](../operations/PR140_RELEASE_PREPARED_2026-11-30.json).
Private helpers/checkpoints: `.runtime/workload-release`.
