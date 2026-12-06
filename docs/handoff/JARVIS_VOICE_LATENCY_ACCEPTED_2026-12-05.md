# PR148: свежий голос проверен, задержка остаётся

5 декабря 2026, 19:30UTC. Продолжение установки в действующем exact окне
18:58:28–19:58:28UTC; ответ владельца «Готово» относится к отправленной свежей
прямой voice. Нового deployment, apply/reconcile, backup/restore, удаления,
изменения квоты, paid AI, Google calls/writes и включения брифингов в этой проверке нет.

## Точная установленная версия

[Draft PR148](https://github.com/v71369322-lang/ai-command-center/pull/148) остаётся
open/unmerged, dependent on PR147. Application source
`ad91ec0dd792fa2541029fa1b0d97cf036addd9e`, candidate
`6fa407261e958732d50c5aad7ff3aeab6e994f129f18c21d00e9ce6fc2700b77`, preparation
`a65ad6e725d223a25fc993f9b8a66113b3d9bd3c474dcf75663df2cb79f61495`.
Git origin/fetch/branch/HEAD и actual PR/CI повторно сверены перед проверкой.
CI47534015439 SUCCESS для source и merge-ref96ff8d7, tree8f63a96;
3634passed/1skipped/2warnings, включая22new cases (14pure/8PG). Пересекающиеся
infra/speech/local наборы не складываются. В этом этапе application source и CI
не менялись; новый docs HEAD не является установленной application revision.

## Реальный ответ и замеры

В настоящем Telegram Web видны fresh direct voice №131179639 (2секунды),
подтверждение приёма и готовый ответ на вопрос «Какие задачи на завтрашний день?».
Транскрипт совпал; intent deadline_view; правильный заголовок
**«Задачи на завтра · 2026-12-06 · Europe/Moscow»**.
Один queued/completed, status answered, delivery SENT, original intake DONE.
Ответ совпал с независимым чтением текущих записей. Новая задача, save/project
picker, выбор проекта и изменение данных отсутствуют. Исходная voice не
пересылалась и повторно не обрабатывалась.

| Серверный интервал | Секунды |
| --- | ---: |
| Приём voice → наблюдённый SENT подтверждения | 13.978 |
| Приём voice → наблюдённый SENT полного ответа | 44.180 |
| Durable read queue → наблюдённый SENT полного ответа | 22.416 |
| Прежний text sample PR148 | 13.975 |

Это один короткий голосовой образец; не телефонный end-to-end/SLA, не отдельное
время ASR, не доказательство общей точности распознавания или ускорения. Предыдущий
PR147 sample43.414сек не является контролируемым сравнением. **44секунды всё ещё
слишком долго для короткого вопроса; latency improvement не подтверждено.**
Модель и параметры offline ASR не менялись; paid model_calledFalse не означает,
что голос не распознавался локально.

Read-only DONE replay в независимом новом процессе: PASS, один существующий
query, provider_calls/new_updates/new_deliveries/new_audit_events0. PostgreSQL
REPEATABLE READ, READ ONLY, HTTP/provider guards запрещают внешние вызовы;
проверены исходный DONE intake/fingerprint и отсутствие новых записей.
Live службы ради проверки не перезапускались. Это не restart/crash/fault-injection
тест production и не повторное проигрывание аудио.

## Сохранность и доступность

Неизменённый pre-install baseline: personal records/projects/priorities/deadlines/
effort/preferences и старые UNCERTAIN совпадают; counts_delta0, новых personal
records/reminders/Google events/briefing changes0. Audit+ledger PASS,
OPEN147/recoveryFalse/actual4/reserved0/uncertain0. Attention unchanged/off.
Все пять target IDs/images/start неизменны, primary DB без рестарта,
running/noOOM/restart0. Developer worker/broker/watchdog остановлены, temporary
restore targets отсутствуют. Rootless guards, exact module/file pins PASS.

Один ранний read-only probe показал stale health. Следующий неизменённый строгий
final probe прошёл с polling/live_connected/ready; причина временного stale не
установлена, TTL не менялся. Финальное отдельное чтение19:30:34UTC: Telegram
heartbeat ready age1.41s, voice worker IDLE age8.8s. Legacy health.voice_enabledFalse
не является флагом отдельного voice sidecar. Непрерывная доступность не доказана.

Оба deployment/activation journals VERIFIED после ранее выполненного одного
штатного reconcile. Первоначальный apply exit1 не повторялся; его причина
по-прежнему не доказана. Подробности установки и pre/post full isolated restores
сохранены в [предыдущем handoff](JARVIS_VOICE_LATENCY_INSTALLED_2026-12-05.md).
Все40исходных архивов+3новых сохранены, quota512MiB unchanged,
used500849828B/free36021084B. Этот acceptance не создавал DB backup и ничего не удалял.

## Восстановление

Новый отдельный `installed-recovery.enc`: 3022712B, SHA256
`b3e9fd2257f9a5f3c8d8a6be4c44b727f98fda4ef94ebe0caa107079d61311ac`. Сохранён на VPS и private PC:
`C:/Users/Zver/.codex/private-backups/jarvis-2/voice-reply-latency-release-20261205-160614`.

Независимая PC decrypt в RAM проверила source bundle, все preparation file pins,
оба VERIFIED journals, pre/post restore/custody proofs, fresh voice/replay proofs,
voice/Calendar profiles/keys против prepared-package и active Telegram binding.
Voice_completeTrue; plaintext keys/dump не записывались. ACL только владелец и
SYSTEM. Пакет не включает DB dump или image/model payloads; DB ciphertext и
prepared package сохраняются отдельно. Это не новый RPO/RTO benchmark.
Прежний pending checkpoint3018624B/SHA59f29115 и подготовительные пакеты сохранены
byte-for-byte; их исторический voice_pending не переписан на PASS.

## Следующий ограниченный этап

Функциональная приёмка этого голосового вопроса закрыта. Этап3 Jarvis в целом
остаётся частичным. Следующая полезная работа — отдельное профилирование задержки:
приём, ожидание worker, ASR, создание read query, audit/DB/render, Telegram send.
Не объявлять причиной ASR или long poll без измерений и не создавать новую
оркестрацию. Новый scope/доступ к VPS после19:58:28UTC, исходные изменения,
deployment, paid AI, Google writes, briefings и retention автоматически не разрешены.
Другие проекты и CRM VPS не затрагивались. Private operator checkpoint
`.runtime/voice-reply-latency-release`.

[Filtered runtime, custody и acceptance proofs](../operations/PR148_VOICE_ACCEPTED_2026-12-05.json).
