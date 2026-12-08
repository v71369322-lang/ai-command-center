# PR152: новый голосовой вопрос получил полный ответ

8 декабря 2026. Владелец ответил «Отправил» на запрос новой прямой голосовой
проверки. Работа продолжена в действующем exact окне04:07:17–05:07:17UTC
(07:07:17–08:07:17МСК); окно не продлевалось. Новых apply, удалений, restart,
платных AI-вызовов, Google calls/writes, брифингов или merge в этой проверке нет.

## Результат живой проверки

Source `d9901b93943b362ac3f4a3c1e353407c1a56de83`, оба deployment/activation VERIFIED,
candidate e554a025/preparation a351daf5. Новый прямой owner voice update131179669,
proposal dfe5bee6-48d5-506e-a8d9-ac4846f65b5f. Контрольный вопрос
«Какие задачи на завтрашний день?» распознан правильно по словам; большие
диктовки, пунктуация и шум дороги этим коротким sample не проверяются.

**PASS:** один completion, status answered, исходный DONE, полный ответ SENT.
Telegram Web показывает новую voice запись07:35МСК и полный ответ07:36МСК,
9декабря2026/Europe Moscow/0 подходящих датированных задач. Ответ независимо
совпал с текущими записями. Save/picker/new task/project/model/Google отсутствуют.
Ack не использовался как доказательство полного ответа. ASR локальный; флаг
model_calledFalse в query означает отсутствие отдельного AI planner вызова.

- Server intake: 2026-12-08T04:35:48.446207+00:00.
- Durable query queued: 2026-12-08T04:36:24.398690+00:00.
- Observed SENT: 2026-12-08T04:36:40.443204+00:00.
- Intake→полный SENT: **51.997s**.
- Queue→SENT: **16.045s**.
- Ack после intake18.579s; точное UI send→reply время не измерялось,
  минутные метки Telegram не превращаются в точный секундный замер.

Доставка подтверждена, **цель быстрого диалога ещё не достигнута**. Один sample
не SLA и не доказательство устранения первоначальной причины двух сбоев PR151.
Sample снят при диагностике с отдельными read-only probes, а не в изолированном
нагрузочном benchmark; эти условия могут влиять на наблюдаемую задержку.
PR152 лишь добавил диагностику; новых UNCERTAIN в этой проверке нет, прежние
строки не повторялись и не очищались.

## Где потрачено время

Whitelist-фильтр прочитал только ограниченные поля slow-cycle telemetry,
сырые логи/URL/token/сообщения не возвращались. ASR **0.410s**, download0.461s.
Voice worker cycle16.693s: audit3calls7.235s, admission3calls6.749s,
propose5.072s. Reply-cycle28.051s: audit9.728s, admission6.926s,
collect10.059s, send0.479s. Это вложенные/inclusive durations: **не складывать**.
Cycle включает фоновую работу после SENT. По сопоставлению intake и конца
worker cycle существенна также задержка до начала обработки.

303 отфильтрованных cycles/69failed flags — набор из окна, а не303 запросов или
69 недоставленных ответов; failed flags отдельно не диагностированы. Это данные
для следующей ограниченной оптимизации ожидания/audit/admission, без ослабления
полной истории, pinning, F1 checks и at-most-once. Менять ASR ради этого sample
оснований нет: сам decode занял меньше полсекунды.

## Целостность и восстановление

Полный strict final probe PASS: HMAC audit/ledger, исходный baseline личных
records/projects/priorities/deadlines/effort и старых3 SENDING/UNCERTAIN unchanged,
counts_delta0. Финансовые counters actual4/reserved0/uncertain0 unchanged,
OPEN159/recoveryFalse, брифинги off. Новых бизнес-действий не выполнено.
Независимый новый read-only процесс повторно прочитал завершённый query:
1 replay /0provider/update/delivery/audit, исходный DONE и fingerprint unchanged.
Это проверка отсутствия повторов, а не повторная отправка voice.

Последняя свежая сверка: те же5 контейнеров/ID/images/start после предыдущего
документированного bounded voice pause, running/restartCount0/noOOM; primary DB
прежняя. Все37 архивов/latest и quota512МиБ unchanged/used488163539B.
Telegram ready/voice IDLE, fresh heartbeats; runtime/bindings/13pins из
[установки](JARVIS_PR152_INSTALLED_2026-12-08.md) сохранены.

Новый отдельный encrypted checkpoint `installed-voice-accepted-recovery.enc`:
**3201463B**, SHA256 `681b8267f96c0616c682241674140a5ab3b3f6ddeb7c7a85ca9c829f1e8ba1a0`.
Независимая PC decrypt PASS: source/preparation/file pins, оба VERIFIED, Telegram
binding, те же voice/Calendar profiles/keys. Статус
`INSTALLED_VERIFIED_VOICE_ACCEPTANCE_PASS`, voice_acceptance_completeTrue.
Прежний checkpoint с PENDING сохранён, не перезаписывался. Private PC directory:
`C:/Users/Zver/.codex/private-backups/jarvis-2/send-diagnostics-release-20261208-024155`.
DB dump/model/image payloads и backup encryption key отдельно; RPO/RTO и
restore поверх primary этим не доказываются.

## Продолжение

Эта конкретная voice-приёмка завершена. Пользоваться проверенным сценарием
голосовых вопросов можно; задержку52s нельзя называть быстрой. Следующие
ограниченные локальные приоритеты: BUSY heartbeat/normal-resume конфликт,
ожидание и повторные audit/admission проверки voice. Никаких blanket exemptions
для реального processing, изменений полномочий, платных вызовов или новых
deployment без отдельного exact разрешения. Общий этап3 остаётся частичным;
после надёжного быстрого канала — память/Decision Log, нагрузка и управляемая
проактивность по маршруту Jarvis2.0. Автономный AI-разработчик не включается.

[Точные metadata](../operations/PR152_VOICE_ACCEPTANCE_2026-12-08.json).
