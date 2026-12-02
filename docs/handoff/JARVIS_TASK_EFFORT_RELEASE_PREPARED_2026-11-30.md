# PR143: пакет длительности задач и дневного бюджета

Финальная сверка 2026-11-30T11:51:12.873249+00:00. **ПОДГОТОВЛЕН, НЕ УСТАНОВЛЕН**.
Прямое разрешение владельца: preparation/read-only только для PR143/89ec856,
2026-11-30T11:43:30+00:00 — 2026-11-30T12:43:30+00:00. Это не разрешение установки,
merge, удаления архивов, quota change, платных AI, Google или брифингов.
Не продлевать окно, не переносить его на другую версию или установку.

## Версия и состав

Draft PR143, source `89ec8569849c5b836a4160da33917aea22ab94a6`, база unmerged PR142/codex/task-deadlines.
CI46400170503 SUCCESS:3440passed/1skipped/1warning за584.92с, все35new cases
(23pure+12PG) включены. Mergeafc940adb3442e7b0efe68b4192e4dcfbc5820ca и HEAD
имеют одно дерево ed03ce5d73064d638b62ed6e9c349afe8221db1c; source/CI повторно
проверены. Origin/main после fetch f5ff8b2757b1b759b08a173fdac9d3e51f84d227.
Пересекающиеся103/1014/44 и parent3405 не складываются; local PG NOT RUN.
Starlette и Actions Node20/forced24/punycode warnings сохранены; advisories0,
Bandit0MED-HIGH/125reviewedLOW. Rootful CI не заменяет live rootless acceptance.

- Candidate `aa4d9b9bba1c88232555e3988a355c5c4bef426e5bca600ca415f723e2898403`.
- Preparation `d9afdeeebd93d41b249c46a96b98a8d7e8b0fd8fabbcd45221290840a39bbfd6`.
- Source bundle SHA256 `4ca4b164fc01948011f4b239a137aaae5f51edae3e8d6536519eb09594ecd3d1`.
- App `sha256:2b3343a6f483e7792f0253332bf559663284dbd0120ed861fb643612da05bc20`.
- Speech `sha256:eba047e2d0a6a1d1f1b343213f9bf399ca69f246e0a7f69819acba751769bd38`.
- Candidate directory `/home/acc-control/jarvis-effort-89ec856-release/candidate`.

Одна фактическая пара image builds из exact source и один штатный prepare/inspect
прошли. Первый запуск подготовительного shell helper остановился на Windows CRLF
до source clone/build; LF исправлен только в helper, проверено отсутствие результата
перед новым запуском. Production/source/guards не менялись, установка не запускалась.

Зашифрованный package 2843839B/SHA256 `3dafe109ade7afb518a98c96855de576ba85fa78c886ee63ba8640a7e0541438`
скопирован на защищённый PC (owner+SYSTEM ACL), независимо расшифрован и проверен:
source/bundle/preparation/all-file pins, прежняя модель и Calendar profiles/keys/
capabilities совпали с independently verified installed PR142 recovery capsule,
отличается только требуемое source binding. Plaintext keys/dumps на диск не писались.
Package без DBdump/model/image payload; не доказательство нового DB restore,
полного offsite recovery или RPO/RTO. Полные pre/post restores нужны при установке.

## Свежая сверка работающего выпуска

Live PR142/fe918a4, оба журнала VERIFIED, bundle ad5edc0700018648028fef8c2db6e2bc87df016f8257bd61edbea2ef51deecb0.
Пять intended services имеют прежние IDs/start/images, running/noOOM/restart0;
primary DB сохранён. Audit/ledger PASS, OPENepoch129, actual4/
reserved0/uncertain0; Telegram heartbeat свежий, voiceIDLE. Developer worker/
broker/watchdog остаются остановлены, одноразовых restore targets нет.
Docker user journal просмотрен без публикации сообщений; итоговые счётчики в JSON.
Прежний attention profile сохранён, briefings off. Stop/restart/apply0,
Telegram send/Google read/write/paid calls0. SSH/users/firewall/units/access и
инфраструктура других проектов не менялись.

Все30архивов сохранены byte/SHA-идентично, cap512MiB не менялась:
used358486293B/free178384619B. Свежий pg_dump только в RAM
8055547B; штатный capacity inspect с measured assumption
16242166B/copy (2×dump+65536B allowance внутри умножения)
и общим2MiB резервом требует50823650B для3копий.
READY_WITHOUT_ROTATION; удаления0, список удаления пуст. Это прогноз роста,
не гарантия трёх максимальных65MiB dumps. Hard writer quota512MiB/per-dump64MiB/
disk reserve1GiB не изменялись. Перед будущей установкой повторить свежую сверку
и RAM measurement; после prebackup проверить реальный остаток до runtime mutation.

## Следующее отдельное разрешение

После подготовки можно согласовать одну точную установку source/candidate/preparation
выше через штатные interlocks, pre/post backups и полные изолированные audit restores,
независимую PC проверку и максимум4публичные Telegram tasks. Проверка:30минут+
одна неизвестная сегодня, blocked сегодня и задача завтра исключены из суммы;
бюджет120 даёт96 для задач. После оценки второй100:130против96, превышение34.
Done исключается, снятие оценки возвращает неизвестность, повтор не добавляетверсию.
Архивировать только4test IDs; реальные records/projects/priorities/deadlines/
reminders/effort history сравнить с baseline, открытые дельты вернуть к нулю.
Наблюдать реальные ответы в owner Telegram UI; телефонная акустика не заявляется.
Paid AI/Google/briefing activation/merge/deletion/quota change не входят.

Общий этап3 остаётся частичным. Автоматическая доступность календаря, релевантная
память и управляемая проактивность не завершены этим пакетом.

[Scope](JARVIS_TASK_EFFORT_2026-11-30.md) ·
[готовность](../operations/PR143_RELEASE_PREPARED_2026-11-30.json) ·
[CI](../operations/PR143_CI_2026-11-30.json).
