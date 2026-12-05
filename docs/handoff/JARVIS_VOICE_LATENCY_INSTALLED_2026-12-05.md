# PR148 установлен; текст проверен, свежий голос ожидается

Исторический checkpoint22:20МСК: voice pending позднее закрыт отдельной
[свежей проверкой22:30МСК](JARVIS_VOICE_LATENCY_ACCEPTED_2026-12-05.md).
Состояние и cipher этого checkpoint не переписаны.

5 декабря 2026. Владелец отдельно подтвердил установку подготовленного PR148,
свежий backup, штатные проверки и Telegram. Новое часовое окно18:58:28–19:58:28UTC;
прежние подготовительные/retention окна не продлевались. Платные AI, Google writes,
брифинги, merge, изменение квоты и дополнительные удаления не разрешены.

## Установленная версия

- [Draft PR148](https://github.com/v71369322-lang/ai-command-center/pull/148), open/unmerged.
- Source `ad91ec0dd792fa2541029fa1b0d97cf036addd9e`.
- Предшественник PR147/source `60f6d442d1bfc6a103e07040695f9b7a95ab31c9`.
- Candidate `6fa407261e958732d50c5aad7ff3aeab6e994f129f18c21d00e9ce6fc2700b77`.
- Preparation `a65ad6e725d223a25fc993f9b8a66113b3d9bd3c474dcf75663df2cb79f61495`.
- App `sha256:73aaf0bff98382a66152cbb1b9d409fe15f12da7320bc997b85bc2f11a6012c8`.
- Speech `sha256:6fe49fe1bc41ec522cc07cbe61d4efda11302b9d74b8b45cbe1abcd3b7c6032c`.
- Каталог `/home/acc-control/jarvis-voice-latency-ad91ec0-release/candidate`.
- CI47534015439 SUCCESS повторно сверён с head/merge-ref96ff8d7 и общим tree8f63a96.
  Прежний полный прогон3634passed/1skipped/2warnings не складывается с локальными,
  infra и speech наборами. Application source в этом этапе не менялся.

Runtime target запущен19:05:06UTC. API/Telegram/voice имеют точные image/source pins,
running/restart0/noOOM; primary PostgreSQL container остался прежним, без рестарта.
Redis образ и данные сохранены, compose штатно пересоздал его контейнер.
Проверены source hashes модулей из exact Git blobs, CLI recover_reads binding,
rootless runtime policy, сохранённые voice/Calendar profiles и ключи. Developer
worker/broker/watchdog остаются остановленными, restore targets отсутствуют.

## Ошибка apply и штатное завершение

Выполнена одна попытка apply, exit1/BLOCKED_REQUIRES_INSPECTION. После неё exact
target уже работал, журналы были INTENT/DEPLOYMENT_ATTEMPTED. Apply не повторялся,
rollback/rebuild/source patch не выполнялись. Исходная причина ошибки не доказана.

Выполнен один штатный reconcile с полными preflight/postcheck. Операторский wrapper
ожидал настоящий свежий PAUSED heartbeat перед неизменённой строгой проверкой;
TTL, audit, source/epoch/lease/fencing и verifier не ослаблялись. Результат:
PLANNING_ACTIVATION_RECONCILED, runtime_changedFalse/binding_changedFalse/
task_admission_resumedFalse/paid_calls0. Оба журнала VERIFIED. Пять container IDs,
images/start после reconcile совпадают с target, наблюдённым до него.

Одна read-only SSH status connection оборвалась до banner. Следующее read-only
подключение подтвердило уже выполненный результат; никакая мутация не повторялась.
Deployment/activation journals вручную не редактировались.

## Резервные копии и восстановление

До установки свежий stock RAM-only forecast требовал67445534B при68505567B свободных.
После prebackup отдельно проверен фактический запас для automatic apply backup
и postbackup. Writer/per-dump/filesystem guards и quota512МиБ сохранены.

| Копия | Байты | SHA256 |
| --- | ---: | --- |
| Pre: backup_ed4c9f87fdd94d1c86e55a241cde2e89.enc | 10826423 | d7af9e2df771db0ca7c5374c98853eaa99c47188ee557a30a945f63590dfe783 |
| Post: backup_269809baec2b4f90847b8c610b34b424.enc | 10829876 | 53c02fd90782828d3890a75258eac9796406cf63a83489f236308a0f08d5a0d7 |

Обе копии прошли полный штатный isolated restore/audit anchor/interlock в новых
rootless PostgreSQL: networknone, без портов, tmpfs512МиБ, memory1ГиБ, финальная
TCP127.0.0.1 readiness. Primary_modifiedFalse, disposable targets удалены. Original
ciphertext через защищённый SSH скопированы на ПК; независимо проверены AEAD,
header bundle/date, dump SHA и PGDMP. Plaintext ключи/dump не записывались.

Сохранены все40исходных архивов byte/SHA, добавлены3новых (pre/automatic apply/post).
Во время установки ничего не удалялось; прежние4удаления относятся к другому
точному разрешению и отдельному VERIFIED журналу. Итог43архива, used500849828B,
free36021084B (34.35МиБ), quota512МиБ unchanged. Перед следующим выпуском снова
нужна fresh capacity проверка, без автоматического удаления или расширения квоты.

## Реальная проверка Telegram

После VERIFIED использован настоящий Telegram Web владельца. Первая карточка
normal resume была отклонена штатным guard как устаревшая/изменённая; новая
карточка отдельно подтверждена, приём открыт в epoch147. Старые отменённые задачи
не перезапускались, paid/CRM/дополнительных прав это не выдало. DB control вручную
не менялся. Повторно старые voice files не отправлялись и не обрабатывались.

Отправлен текст «Какие задачи на завтрашний день?», input131179638. Ответ SENT,
в Telegram Web виден заголовок **«Задачи на завтра · 2026-12-06 · Europe/Moscow»**.
Ответ совпал с независимым текущим чтением записей; нет save/project picker и
новой задачи. Intake→observed SENT13.975секунды — один текстовый образец после
приёма сервером, не SLA, не замер всего телефонного round-trip и не voice latency.
ASR модель/параметры этим выпуском не менялись.

Все personal records/projects/priorities/deadlines/effort/preferences и старые
UNCERTAIN fingerprints совпадают с неизменённым pre-install baseline; counts_delta0,
новых записей/Google calls/writes/paid/briefing activation0. Audit и ledger PASS,
OPEN147/recoveryFalse/actual4/reserved0/uncertain0, Telegram ready и voice worker IDLE.
Финальные read-only проверки19:19UTC подтвердили те же runtime IDs/images/start,
контейнеры без OOM/restart и сохранность архивов. Attention unchanged/off,
personal briefing profile events0. Другие проекты и VPS206.223.246.79 не затронуты.

**Свежая прямая голосовая владельца пока не поступила.** В этом окне voice queue,
completion/replay и новая голосовая задержка NOT RUN/PENDING. Владелец получил
короткую просьбу отправить новый вопрос; text/CI/прошлая проверка PR147 не подменяют
live voice acceptance PR148. Не объявлять весь этап3 или голосовое ускорение завершёнными.

Локальный read-only acceptance helper пересоздан с явным UTF-8 до текстовой проверки;
неизменённый baseline сохранён. Источник приложения и guards из-за этого не менялись.

## Защищённый installed checkpoint

`installed-checkpoint-recovery.enc`:3018624B, SHA256
`59f291156530176aa33b0dc46eb8544637973c5d368e32e9fa9612093cb6c2a2`.
На VPS и private PC:
`C:/Users/Zver/.codex/private-backups/jarvis-2/voice-reply-latency-release-20261205-160614`.

Независимая PC decrypt в RAM проверила точный source bundle, все preparation file
pins, оба VERIFIED journals, pre/post restore/custody proofs, voice/Calendar
profiles/keys против prepared-package и совпадение active Telegram binding со
staged connection. ACL — только владелец и SYSTEM. Секреты остаются внутри cipher;
plaintext ключи и dump не записывались. Пакет не включает DB dump, image/model
payloads: DB ciphertext хранятся отдельно, образы/модель — на VPS. Это не RPO/RTO.
Checkpoint честно помечен text_acceptance_passedTrue/voice_acceptance_completeFalse;
подготовленный пакет и прежний capacity-blocked checkpoint сохранены отдельно.

## Продолжение без нового deployment

Получить свежую прямую voice «Какие задачи на завтрашний день?» и read-only проверить
один queued/completed/SENT, правильную дату, отсутствие save/picker/новой записи,
полную и queue→sent задержку, затем DONE replay в независимом процессе без restart
live служб. В текущем часовом окне это покрывается Telegram acceptance scope;
после его истечения нужна новая конкретная read-only авторизация, не продление
install grant. Не повторять apply и не переобрабатывать старые owner voice/intake.

Никакие дальнейшие исходные изменения, paid AI, Google writes, briefing activation,
merge или работы других проектов автоматически не разрешены. Этап3 остаётся частичным.
Private checkpoint `.runtime/voice-reply-latency-release`.
[Точные pins, runtime, backup и PC proofs](../operations/PR148_INSTALLED_2026-12-05.json).
