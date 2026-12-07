# PR150: кандидат и защищённый пакет подготовлены, установка ожидает разрешения

7 декабря 2026, 08:38МСК. Ответ владельца «Делай» относится к предложенной
подготовке точного пакета PR150. Новое ограниченное окно05:26:06–06:26:06UTC:
reconciliation, exact image builds, stock prepare/inspect, необходимые isolated
restores и protected PC custody. Установка, удаление архивов, изменение квоты,
merge, paid AI, Google changes и брифинги **не разрешены и не выполнялись**.
Старые install/read-only окна не продлевались. Ветка `codex/pr150-preparation`
от проверенного evidence checkpointdef041d, без дополнительного worktree.

## Точный выпуск

- [Draft PR150](https://github.com/v71369322-lang/ai-command-center/pull/150), open/unmerged,
  base `codex/voice-latency-profiling` (unmergedPR149), не main.
- Source `18f8380e688a5fa2a44786279ffc2f815a5eac07`.
- Merge-ref `b939aa9aea2a2d0b08f02da4a8e3f6ea6fe58936`; оба дерева
  `632bd8248a5020f67ab245bca5402845ca55af70`.
- [CI47750659962/run269](https://github.com/v71369322-lang/ai-command-center/actions/runs/47750659962)
  SUCCESS повторно сверен с actual head/merge-ref:3663passed/1skipped/2warnings,
  все11new cases включены. Infra1014/speech44/local55 не прибавляются.
- App `sha256:db8d1572048dcb7ed880ea60189f0beef234342dbd9b32e7c621514071b6298a`.
- Speech `sha256:84413b1f297b0b3e0a407598d0f7b500abd6ec15f8a0e6f5c59de8bc2a76da3e`.
- Candidate `49359aea4199e5e3f4d1220490e959202b14dc3de916c8041aae7310e1bca44f`.
- Preparation `6a949d8d57c33b2eb3d535f220dca297a3a5470ffe0487ab236b05fae8def46f`.
- Каталог `/home/acc-control/jarvis-atomic-voice-18f8380-release/candidate`.
- Source bundle SHA256 `121b3c8c04cd2905a5c8b2a15fa6a9670d5f2626ba87b381539e1c8848df3c59`.

Новые образы собраны из exact source и проверены в disposable networkless/read-only/
cap-dropALL/no-new-privileges контейнерах без credentials. В обоих совпали десять
module SHA с Git blobs, включая три изменённых модуля; speech filelock4.3.3.
Модель и параметры ASR не менялись. Migration hash, DB/Redis images, owner login,
Telegram owner/bot и права, voice/Calendar profiles/keys сохранены; изменён только
предусмотренный source binding. Stock prepare/inspect PASS, STAGED_NOT_ACTIVATED.
Activation/install grant отсутствует; candidate/activation.json не создан.

При первом запуске shell остановился на CRLF в служебном build.sh ещё до clone
и Docker. Причина проверена, исходный лог сохранён. Только этот staged script
нормализован в LF, последующая сборка PASS. Application source/CI и production
не менялись, apply не запускался. Штатный временный app tag после prepare восстановлен;
старые immutable images не переименовывались через смену revision label.

## Сохранившееся рабочее состояние

Перед подготовкой и при итоговой сверке05:36:50UTC работает PR149/source3fb1d69,
candidateb7c9aa80. Deployment/activation VERIFIED, прежние пять IDs/images/start,
primary PostgreSQL без рестарта, running/restarts0/noOOM/nonprivileged. Rootless
runtime policy PASS, developer worker/broker/watchdog остаются остановленными.
Все41архива и latest сохранены byte/SHA. Старые failed apply units не запускались
и не сбрасывались; прежние исторические ошибки не объявляются исправленными.

Audit/ledger PASS, OPEN150/recoveryFalse/actual4/reserved0/uncertain0. Telegram ready
age9.73s, voiceIDLE age6.61s, attention unchanged/off, briefing profile events0.
Все disposable restores удалены. Другие проекты и CRM VPS не затронуты.
Новых Telegram test/Google/paid calls0; эта версия ещё не установлена и её скорость
не измерена. Предшествующий голосовой образец46.335s относится к PR149.

## Единственный текущий install blocker: запас резервных копий

Quota512МиБ неизменна. Used496042287B, free40828625B (38.94МиБ).
Последний stock RAM-only forecast: свежий dump11593110B, предположение на архив
23317292B =2×(dump+65536B); три копии и2МиБ growth reserve требуют72049028B
(68.71МиБ). Это измеренная оценка роста, не гарантия трёх максимальных65МиБ dump.
Writer/per-dump/quota/filesystem guards не ослаблялись.

Stock предлагает только четыре старых дубликата ниже. Это **предложение**, не
разрешение на удаление. Latest, current/previous copies и newest per bundle защищены.

| Файл в /home/acc-control/f30/state/backups | Байты | SHA256 ciphertext |
| --- | ---: | --- |
| backup_78c0b8da8c14423dab91da217cfbb6e5.enc | 7934103 | 1337f8e5fe0c977e75f4f6275ddfc191a2964fbe12e0e9c4b99e36b8a424d97e |
| backup_bc235cdfd53e4544a6ed862ab874afa2.enc | 7961011 | 3ea693d98877ae60dcea02905b2ccccd56caeadf8a3d2e37615e64d42faea42e |
| backup_03d8179c63f64981af596616ff753a0f.enc | 7994291 | c5b4841e0e296cf3d8034bcc14fec3e6a6dd10f20786b893da60694303b0d032 |
| backup_8395936810a146a688f9351392e01596.enc | 8018243 | 4b14c6e4710cb826f9cb2dc740fe361844a8599a6628964eeb16ca54db0930f0 |

Предлагается освободить31907648B (30.43МиБ), projected free72736273B. Запас над
последней оценкой687245B: перед любой установкой нужен новый RAM forecast, а после
prebackup — отдельная проверка фактического остатка. Старую оценку не считать
неограниченной гарантией; при смене списка или недостатке места остановиться.
Дополнительные файлы или quota expansion автоматически не разрешены.

Все четыре original ciphertext скопированы на protected PC. Независимая decrypt
в RAM проверила AEAD, bundle/date header, dump SHA и PGDMP. Затем каждый exact
файл прошёл полный stock isolated restore/audit anchor/interlock в новом rootless
PostgreSQL: networknone/no ports, tmpfs512МиБ/memory1ГиБ, final TCP127.0.0.1 readiness.
Primary_modifiedFalse, disposable_targets_removedTrue. Удалено0. Исторический
copy-time proof с full_restoreFalse не переписан; последующие четыре restore PASS
сохранены отдельным доказательством.

Для восстановления снятой серверной копии после будущего разрешения требуется
вернуть с protected PC тот же ciphertext под исходным именем, без перезаписи
существующего файла, с проверкой SHA. Это не restore-over-primary. PC originals
сохранять и после установки. RPO/RTO и потеря всего VPS этим не доказаны.

## Защищённый review package

`release-review.enc`:3116290B, SHA256
`41d2f5ace8a5649a791daed6112244316cacaffbbb6ec8657e311ac52389e3fb`.
Сохранён на VPS и private PC:
`C:/Users/Zver/.codex/private-backups/jarvis-2/atomic-voice-release-20261207-052606`.

Независимая PC decrypt в RAM проверила source bundle, все preparation file pins,
previous/candidate digests, exact images/ten module hashes, migration/DB/Redis/login
invariants, тот же Telegram owner/bot/voice connection binding, voice/Calendar profiles
и keys против действующих. ACL только владелец и SYSTEM. Секреты внутри cipher,
plaintext keys/dump не записывались. DB dump/model/image payloads не включены:
отдельные DB ciphertexts, server images и модель остаются нужны для восстановления.
Пакет честно STAGED_CAPACITY_BLOCKED_NOT_INSTALL_READY/installedFalse/install_readyFalse.
Исторические пакеты PR149 не переписаны.

## Конкретный условный план следующей установки

1. Получить **новое точное часовое разрешение**: только четыре файла выше,
   затем установка PR150/source18f8380/candidate49359aea/preparation6a949d8d,
   fresh backup/restore/custody и Telegram acceptance. Без merge, paid AI,
   Google writes, брифингов, quota changes, иных удалений и автоматического rollback.
2. Заново сверить PR/CI, source/image/preparation/package pins, actual predecessor
   PR149 и его journals/runtime/control/audit/ledger. Все guards обязательны.
3. До четырёх exact unlinks повторно проверить stock proposal/protected set,
   names/sizes/SHA, PC AEAD proof не старше5минут и совпадение четырёх full-restore
   proofs. Использовать существующие capacity/verify_backup/deployment.lock и
   fsynced retention operation interlocks; не редактировать journals вручную.
   Сверить все остальные37архивов/latest/runtime. Если уже есть operation journal,
   сначала reconciliation его результата, а не повтор удаления.
4. Fresh capacity должен быть READY_WITHOUT_ROTATION. Создать новый encrypted
   prebackup, полный isolated restore и независимую PC decrypt; отдельно проверить
   остаток для automatic apply и postbackup. Нынешние архивы не заменяют свежий dump.
5. Сформировать exact install approval и использовать stock prepare/inspect/install/
   postcheck. Не применять обычный compose up и не менять label старого образа.
   При timeout/exit error сначала сверить результат; если exact target уже работает,
   не повторять apply. Stock reconcile допустим только при всех штатных preconditions;
   strict heartbeat/lease/source/audit/epoch checks не ослаблять.
6. Проверить обе VERIFIED, пять runtime images/revisions/policies, primaryDB,
   свежие heartbeats; сделать postbackup/full isolated restore/PC custody и новый
   installed recovery package. При трёх новых DB archives ожидается40файлов
   (41−4+3), но проверять фактический inventory, не подгонять его к числу.
7. Normal admission при необходимости открывать только реальной owner Telegram
   confirmation. Старые отменённые задачи не возобновлять. Зафиксировать baseline
   личных записей/настроек/старых UNCERTAIN до теста.
8. Один текстовый и один **новый прямой** owner voice вопрос «Какие задачи на
   завтрашний день?»: правильная дата Europe/Moscow на момент intake, совпадение
   с текущими записями, один queued/completed/SENT/intakeDONE, без save/picker/new
   record/paid/Google. Старые audio/intake не переотправлять и не распознавать заново.
9. Сопоставить intake→ack/full SENT и queue→SENT с bounded fixed-schema latency
   JSON; ASR/download/propose/audit/admission измерять отдельно. Подготовленный
   privacy-filter helper требует будущий свежий grant и exact VERIFIED target,
   читает лишь200строк на сервис, raw logs/text/credentials не возвращает.
   Intervals nested/inclusive, их не складывать; один sample не является SLA.
   Завершить независимым read-only DONE replay без HTTP и live restart.

Новая установка этим handoff не разрешена. Это завершённая подготовка и конкретный
reviewable план, а не заявление о работающем ускорении. Общий этап3 остаётся частичным.
Private checkpoint `.runtime/atomic-voice-release`.
[Точные metadata/proofs](../operations/PR150_PREPARATION_2026-12-07.json).
