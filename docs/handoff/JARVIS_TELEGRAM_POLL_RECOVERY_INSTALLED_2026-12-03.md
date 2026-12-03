# PR145: восстановление чтения Telegram установлено

Финальная сверка 2026-12-03T05:54:08.920813+00:00. **УСТАНОВЛЕН, оба журнала VERIFIED**.
Новое точное согласие владельца «Разрешаю» на подготовку+установку PR145:
3 декабря05:18:36–06:18:36UTC (08:18:36–09:18:36МСК). Исторические окна не
продлевались. Один exact-source выпуск, stock prepare/inspect/approval/install/
postcheck, pre/post backups/restores и owner Telegram /help+одна публичная заметка.
Merge/Google/paid/брифинги/retention/quota/access changes не разрешены и не выполнялись.

## Версия, подготовка и установка

Source `8210f7ecd96d832aa018ccb79065f58ba93e1e35`, candidate `c33fde27c5e5848b53112cd74bf8f7069c5bbdb9c1e852a7c9d73b52a996160f`,
preparation `f3a737ec14666b0aab7033c8c5e6c049b5c716ebf57e062e6abd38b66f1167c3`. Directory `/home/acc-control/jarvis-poll-recovery-8210f7e-release/candidate`.
App `sha256:48fa507c3b7bfa9ca0f0f21b062ff6be0e132ae4ed6e633b588c85e22a6d7aba`, speech `sha256:6154c17f64f1f0157498f68c9fd55c10cdb780146945e4fa24cd32fcbdc56e4e`.
Draft PR145 остаётся open/unmerged, база unmerged PR144/codex/memory-pagination.
Финальный CI47036170026/run261 SUCCESS:3528passed/1skipped/2warnings за570.72с;
все64new cases (47pure+17real-PG/mock) включены. Head8210f7e/merge63196082 имеют
одно tree5ea214ab; повторно проверены перед работой. Overlap47/1014/44 не сложен,
local PG NOT RUN (Docker unavailable). Advisories0, Bandit0MED-HIGH/125reviewedLOW.
Starlette/Pydantic/Actions Node20→24/punycode/Docker flag/pip warnings сохранены.
Rootful/Ubuntu CI не заменяет rootless/live/phone acceptance.

Fresh read-only reconciliation подтвердила здоровый PR144/d4445ac/VERIFIED,
все37архивов byte/SHA совпали, OPEN135/audit+ledgerPASS/4/0/0, voiceIDLE.
Пять сервисов/primary DB сохранены. Одна exact image-build pair и один stock
prepare/inspect PASS, без relabel старых images. Защищённый PC package
2925644B/SHA256 `b06f3f83c66dfdcc5b814915dec72bc73af79345f2a3f9fa186c4507ac59aa5f` независимо расшифрован:
source/all-file pins, прежняя модель и Calendar profiles/keys/capabilities совпали;
изменено только требуемое source binding. Подготовка не меняла live runtime.

Свежий RAM dump9399714B, stock measured assumption
18930500B/copy (2×(dump+65536B)), три копии+2MiBreserve
требовали58888652B при свободных117241659B:
READY_WITHOUT_ROTATION. Это оценка роста, не гарантия трёх максимальных65MiB dumps.
Реальный остаток отдельно проверен после prebackup перед runtime mutation.
Quota512MiB/per-dump64MiB/disk reserve1GiB не менялись.

Выполнен **один apply, exit0/reconcile0**, оба журнала VERIFIED без ручной
подмены и без compose up. Пять pinned services running/noOOM/restart0,
primary DB container тот же. Developer worker/broker/watchdog выключены,
temporary restore targets удалены. Новых сервисов/потоков/supervisor нет.
Промежуточный read-only health был запущен до завершения postbackup restore и
строго отклонился из-за существующей disposable цели. После подтверждённых
restore PASS/штатного удаления цели повторено только read-only чтение;
guards не ослаблялись, false PASS не создавался, apply/backup не повторялись.

## Проверка установленного поведения

Внутри Telegram container read-only проверены assistant-only mode, SHA256 файла
telegram_service.py `b9ee19721dc02ae1463ef78092f4b875ceb8a5f9b385afe324568124db441a9c` против exact Git source
и привязка main к recover_reads=assistant_only(). Это проверка фактически
установленного кода/CLI, не только label. Owner health=polling/live_connected=true,
heartbeat poll_state=ready. Во время реального сетевого сбоя новый код должен
показывать recovering/degraded, сохранять guard и ждать2/4/8/16/30секунд между
read probes; startup/poll recovery, auth/lock/revocation/stop barriers и uncertain
send-once доказаны fault injection в **CI**, не отключением production сети.

В рабочем owner Telegram Web выполнены /resume и настоящее подтверждение для
новых поручений, /help, сохранение ровно1публичной заметки PR145 и её архивирование.
Ответы реально видны; выбранные replies SENT. Captured snapshot подтвердил note
с исходным текстом без task/расходов, final snapshot — ARCHIVED. Реальные records/
projects/priorities/deadlines/effort fingerprints и отдельная старая UNCERTAIN
Telegram delivery совпали с baseline; открытые дельты0. Hard delete0.
Приём OPEN138/actual4/reserved0/uncertain0, audit/ledgerPASS;
voiceIDLE и свежие beats. Старые cancelled задачи не возобновлялись.

Intake→SENT: 5samples, min6.526с/
median9.56с/max17.062с. Это не время до intake,
не phone/batch SLA или строгий A/B. Voice/model bindings сохранены; нового
акустического теста не было. Legacy voice_enabled default из health не используется
как доказательство отсутствия/качества речи; проверены отдельные voice runtime/beats.

В production сеть намеренно не нарушалась, повторный потерянный send receipt не
создавался. Непрерывный uptime и исправление неизвестной внешней причины старого
сбоя не доказаны. RestartPolicy=no, постоянные auth/config/DB/leadership failures
и неразрешённые методы сохраняют fail-closed. Ретраи записи не расширены.

## Восстановление и границы

Все37прежних архивов byte/SHA сохранены, добавлены3(pre/operator apply/post).
Сейчас40архивов, used447844615B/free89026297B; quota512MiB
не менялась, rotation/deletions0. Pre/post полные isolated rootless audit restores
PASS (networknone/tmpfs512MiB/memory1GiB/TCP127.0.0.1), primary не изменялся.
Ciphertexts независимо расшифрованы на PC через DPAPI, plaintext keys/dumps не
писались. Это не доказательство offsite RPO/RTO.

Installed recovery capsule 2929302B/SHA256 `ac7ea3da8d985fc31f32bd07f160ec357bbdb0cf01611df41537ed838e21e026` сохранена на
защищённом PC(owner+SYSTEM ACL), независимо проверены source/preparation/file pins,
VERIFIED journals/acceptance/read-recovery wiring и прежние voice/Calendar keys.
Capsule без DBdump/model/image payloads; защищённые credentials не публикуются.
Для восстановления нужны соответствующие encrypted DB backup, образы/модель и ключи;
не делать слепой rollback без data/source compatibility. Backup/stop независимы.

Google read/write0, paid0, attention profile unchanged/автобрифинги off. SSH,
firewall/users/daemons/units/access и инфраструктура других проектов не менялись.
Общий этап3 остаётся частичным: календарная доступность, релевантная память и
управляемая проактивность — отдельные последующие задачи. Чтение при сетевом сбое
улучшено, полноценное интеллектуальное наставничество этим выпуском не завершено.
Истёкшее часовое окно не использовать для дальнейших серверных действий.

[Проверяемый результат](../operations/PR145_INSTALLED_2026-12-03.json) ·
[Scope и CI](JARVIS_TELEGRAM_POLL_RECOVERY_2026-12-03.md) ·
[Поведение](../telegram/POLL_NETWORK_RECOVERY.md).
