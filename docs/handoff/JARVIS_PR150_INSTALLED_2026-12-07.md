# PR150 установлен; живой замер ожидает владельца Telegram

7 декабря 2026. Новое точное разрешение владельца: **08:29:08–09:29:08UTC
(11:29:08–12:29:08МСК)**, только четыре согласованные серверные копии,
проверка места, PR150/source18f8380, backup/restore/custody и живой замер Telegram.
Paid AI, Google writes, briefing activation, merge, quota expansion и rollback
не разрешены. Старые окна подготовки не продлевались. Работа в отдельной ветке
`codex/pr150-installed` от7e4e200, без нового worktree и изменения application source.

## Установленный выпуск и CI

- [Draft PR150](https://github.com/v71369322-lang/ai-command-center/pull/150)
  остаётся open/unmerged, base `codex/voice-latency-profiling` (PR149).
- Source `18f8380e688a5fa2a44786279ffc2f815a5eac07`; merge-ref
  `b939aa9aea2a2d0b08f02da4a8e3f6ea6fe58936`; tree обоих
  `632bd8248a5020f67ab245bca5402845ca55af70`.
- [CI47750659962/run269](https://github.com/v71369322-lang/ai-command-center/actions/runs/47750659962)
  повторно проверен: SUCCESS,3663passed/1skipped/2warnings, все11new cases включены.
  Infra1014/speech44/local55 пересекаются и не прибавляются. Warnings Starlette
  TestClient/Pydantic alias сохранены; Python/npm advisories0, BanditMH0.
- App `sha256:db8d1572048dcb7ed880ea60189f0beef234342dbd9b32e7c621514071b6298a`.
- Speech `sha256:84413b1f297b0b3e0a407598d0f7b500abd6ec15f8a0e6f5c59de8bc2a76da3e`.
- Candidate `49359aea4199e5e3f4d1220490e959202b14dc3de916c8041aae7310e1bca44f`.
- Preparation `6a949d8d57c33b2eb3d535f220dca297a3a5470ffe0487ab236b05fae8def46f`.
- Source bundle SHA256 `121b3c8c04cd2905a5c8b2a15fa6a9670d5f2626ba87b381539e1c8848df3c59`.
- Candidate directory `/home/acc-control/jarvis-atomic-voice-18f8380-release/candidate`.

Stock prepare/inspect/exact approval/install/postcheck использованы; обычный
compose up и изменение revision label старого образа не применялись. Полные
historical audit, Control lock/epoch/lease/source/UNCERTAIN, controls-first и
shared20 сохранены. Повторно проверены десять module SHA и assistant-only CLI
read recovery. ASR model/параметры, миграции, DB/Redis images и права не менялись.

## Только четыре согласованных удаления

Удаление выполнено08:31:23UTC через проверенные retention/deployment.lock и
fsynced operation interlocks; retention journal VERIFIED. Перед unlink снова
сверены exact proposal/protected set, имена/размеры/SHA, PC AEAD proof менее5минут
и четыре full isolated restore proofs. Прочие37архивов/latest/runtime сохранены.

| Файл в /home/acc-control/f30/state/backups | Байты | SHA256 ciphertext |
| --- | ---: | --- |
| backup_78c0b8da8c14423dab91da217cfbb6e5.enc | 7934103 | 1337f8e5fe0c977e75f4f6275ddfc191a2964fbe12e0e9c4b99e36b8a424d97e |
| backup_bc235cdfd53e4544a6ed862ab874afa2.enc | 7961011 | 3ea693d98877ae60dcea02905b2ccccd56caeadf8a3d2e37615e64d42faea42e |
| backup_03d8179c63f64981af596616ff753a0f.enc | 7994291 | c5b4841e0e296cf3d8034bcc14fec3e6a6dd10f20786b893da60694303b0d032 |
| backup_8395936810a146a688f9351392e01596.enc | 8018243 | 4b14c6e4710cb826f9cb2dc740fe361844a8599a6628964eeb16ca54db0930f0 |

Освобождено31,907,648B (30.43МиБ). Все четыре originalciphertexts сохранены на
protected PC. Copy-time proof с full_restoreFalse не переписан; отдельно сохранены
четыре full rootless networkless audit restore PASS из подготовки с теми же SHA.
Primary_modifiedFalse, disposable_targets_removedTrue. Для возврата серверной
копии нужен exactciphertext с PC, исходное имя, no-overwrite/SHA/ownership guard;
это не restore-over-primary и не разрешение новых удалений.

До retention41архив/used496042287B/free40828625B. После37/used464134639B/
free72736273B. Свежий stock forecast required72446060B, READY_WITHOUT_ROTATION;
после prebackup отдельно проверен фактический запас. Quota512MiB unchanged.
Новый `prepared-package.enc` 3114876B/SHA256`c90c90fca0a7036377e814ccc9a5b235c1a81972e992af2324d08bfe5d45b4fb` независимо
PC decrypted/pin-verified; прежний capacity-blocked reviewcipher сохранён.

## Один apply, затем штатная сверка

До apply08:33:39UTC зафиксирован immutable acceptance baseline личных данных,
настроек и старых UNCERTAIN. Exact target запущен08:36:53–54UTC. **Один apply
завершился exit1/BLOCKED_REQUIRES_INSPECTION; его не повторяли. Причина первоначальной
ошибки остаётся UNPROVEN**, raw logs/credentials публично не копировались.

Read-only reconciliation подтвердил exacttarget/images/runtime, audit/ledger,
normal halt и штатные preconditions. Затем один stock reconcile дождался настоящего
свежего PAUSED heartbeat; исходный strict10s guard не ослаблялся. Результат
PLANNING_ACTIVATION_RECONCILED, runtime_changedFalse/binding_changedFalse/
task_admission_resumedFalse/paid0. Deployment и candidate activation **VERIFIED**.
Ручной подмены журналов и повторного запуска failed systemd apply units не было.

После reconcile те же пять IDs/images/start относительно первого target snapshot,
running/restarts0/noOOM/nonprivileged; rootfsRO кроме PostgreSQL. PrimaryDB
`e5a5feb649c66e6ea13a03d8d059ea4c30a47da615af81ef671760fb73afc028` не перезапускалась.
Redis пересоздан stock installer с прежним exactimage. Rootless policies PASS;
developer worker/runtime-broker/watchdog остановлены, disposable restores удалены.
Старые failed units не сбрасывались и не выдаются за новые успешные операции.
CRM VPS и другие проекты не затронуты.

## Свежие копии и восстановление

Созданы ровно три DB ciphertext: pre, automatic apply и post. Pre/post полный
stock isolated restore/audit anchor/interlock PASS: rootless, networknone/no ports,
tmpfs512MiB/memory1GiB, final TCP readiness; primary_modifiedFalse. Оба ciphertext
независимо проверены decrypt/header/bundle/dumpSHA/PGDMP в RAM на protectedPC,
plaintext keys/dump не записывались.

| Файл | Байты | SHA256 ciphertext |
| --- | ---: | --- |
| backup_14fb75c0281a4807bdb493fdecdb16ab.enc | 11661745 | fbbb78ddba1cb5c938f6240265af737b1319e0dadfda58bdf80736b1d3cda999 |
| backup_ccb9cd3f23ce43f0b867a610cbead5be.enc | 11664534 | 1fbcae3c628338eb98a79674bac00a92a22f28ef33ba3843879abff0e030f766 |
| backup_2e2bc5c302654623b56cacd72b9f6c98.enc | 11660577 | fc5f641d4fd808dfd7856cfac4f4b95aac5a2b8073bba33707dc56503272fbeb |

Итог40архивов (41−4+3), все37исходных byte/SHA сохранены. Used499121495B,
free37749417B (36.00МиБ), quota536870912B unchanged. На диске08:46:56UTC свободно
8691843072B (~8.09ГиБ); MemAvailable5366480kB/total8025552kB, noOOM/restart0.
Это не гарантирует запас следующего выпуска: нужна новая capacity проверка,
автоматическое удаление или расширение квоты не разрешено.

`installed-checkpoint-recovery.enc`:3122420B/SHA256`6ee14d6d396fa977602b828af1aded4b767a35b04ac382b0be7c92a4791c9b45`.
Независимая PC decrypt проверила source/preparation/file pins, оба VERIFIED,
active Telegram binding, те же voice/Calendar profiles/keys и pre/post restore proofs.
Protected PC directory:
`C:/Users/Zver/.codex/private-backups/jarvis-2/atomic-voice-release-20261207-052606`.
ACL owner+SYSTEM; credentials только внутри ciphertext. Пакет сохраняет честный
acceptance pending, прежние review/prepared ciphers не переписаны. DB dump/model/
image payloads не включены; отдельные DB archives, образы/модель и ключ восстановления
остаются нужны. Полная потеря VPS/RPO/RTO этой проверкой не доказаны.

При сборке checkpoint до seal были обнаружены отсутствующие копии четырёх
несекретных evidence/grant файлов в release directory. Исходные operation proofs
сохранены; добавлены только их копии, preflight PASS. Первый ciphertext не был
создан до устранения ошибки; installation/runtime/journals не изменялись.

## Живой замер пока не состоялся

На08:47UTC audit+ledger PASS, normalhaltTrue/recoveryFalse/epoch152/actual4/
reserved0/uncertain0. Telegram получает updates/polling ready, свежий voice heartbeat
PAUSED. Это **не голосовая готовность**: stock install оставил ordinary stop,
его снимает настоящее owner confirmation. Личные записи, preferences, старые
UNCERTAIN и counts_delta0 сверены с неизменным baseline; новых вопросов/voice
queue/completion/SENT после установки пока нет. Google calls/writes, paid calls,
briefing profile events/activation, новых personal records0; attention unchanged/off.

Управление браузером остановлено пользователем клавишей Esc при попытке открыть
новую Telegram вкладку; после этого Computer Use0, никаких сообщений/кнопок от
оператора не отправлено. Это не отменило отдельное SSH разрешение установки.
Владельцу отправлен один запрос: `/resume` → свежая кнопка подтверждения → текст
«Какие задачи на завтрашний день?» и **новый прямой** voice той же фразы. Ответ
владельца и образцы ожидаются. Нельзя подменять owner update, DB-edit normalstop,
повторно проигрывать старый audio или выдавать idle timing/CI mock за liveacceptance.

Текущий status **INSTALLED_VERIFIED_ADMISSION_PAUSED_ACCEPTANCE_PENDING**.
Новый intake→ack/full SENT/queue→SENT, ASR/download/propose/audit/admission и DONE
replay **NOT RUN/PENDING**. Предыдущие17.954s text/46.335s voice относятся кPR149,
не кPR150. Ускорение не доказано. Общий этап3 остаётся частичным.

## Точное продолжение

В пределах указанного текущего окна после реального ownerresume сверить actualepoch,
готовность, source/lease/heartbeats. После свежих text+directvoice снять baseline-based
read-only acceptance: завтра2026-12-08 Europe/Moscow (проверять по дате intake),
совпадение ответа с текущими записями, один queued/completed/answered/SENT/DONE,
без save/picker/new record. Не переинициализировать baseline. Убедиться в неизменности
личных записей/preferences/oldUNCERTAIN и нулевых запрещённых действиях.

Сопоставить existing durable intake/ack/queue/SENT с privacy-filter slowcycle JSON,
не более200строк на сервис; rawlogs/text/credentials не возвращать. Интервалы
inclusive/nested, их не складывать; один sample неSLA. Завершить readonly DONE
replay в новом процессе с отключённым HTTP:0provider/update/delivery/audit и без
live restart. Сохранить новый encrypted accepted companion; pendingcipher не
переписывать. При отсутствии ownerconfirmation/по истечении09:29:08UTC остановить
серверные действия и сохранить blocker, не продлевать grant самостоятельно.
Новых deploy/delete/quota/merge/paid/Google/briefings этот handoff не разрешает.

Private checkpoint `.runtime/atomic-voice-release`; stock operator helpers
`install_operator.py`, `voice_acceptance_probe.py check/final`, `text_acceptance_check.py`,
`verify_voice_replay.py`, `latency_log_probe.py`. Последний требует exact VERIFIED
source и действующий новый/текущий grant. Серверный baseline08:33:39 неизменен.
[Фильтрованные точные metadata и proofs](../operations/PR150_INSTALLED_2026-12-07.json).
