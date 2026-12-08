# PR152 установлен: текст проверен, свежий голос ожидается

8 декабря 2026. Новое точное разрешение владельца на четыре файла из
[согласованного списка](JARVIS_PR152_INSTALL_BLOCKED_2026-12-08.md), PR152 и
Telegram-проверку: **04:07:17–05:07:17 UTC / 07:07:17–08:07:17 МСК**.
Старое окно не продлевалось. Без других удалений, изменения квоты, merge,
платных AI-вызовов, записи в Google и включения брифингов.

AGENTS/STATUS/handoff прочитаны, origin/fetch/main/HEAD и actual PR/CI проверены.
Main f5ff8b2, application HEAD d9901b9, ветка `codex/pr152-four-file-install`
от49f5697, без нового worktree и без изменения application source.

## Установка и восстановление

[Draft PR152](https://github.com/v71369322-lang/ai-command-center/pull/152)
остаётся open/unmerged, база unmerged PR151. Source
`d9901b93943b362ac3f4a3c1e353407c1a56de83`, candidate `e554a0252f746f34ab7050509a763db42f0824461386fde62e47d0fec1527bd2`,
preparation `a351daf53cc95d9b1015eb2263bbbb93383bf7a7aff3191e41592434dccc3085`. CI273 повторно SUCCESS на финальном
HEAD/фактическом merge-ref f26dc2e, одинаковое tree2e813ea4: 3739 passed /
1 skipped / 1 warning; infra1014/speech44 отдельно. Наборы не складывать;
synthetic CI не заменяет живую приёмку.

Удалены ровно четыре согласованные server copies: **38985819 B**. Перед
удалением свежие stock proposal/protected set, names/sizes/SHA, PC AEAD/header/
dump и реальные full isolated restore proofs3+1 совпали. Retention journal
VERIFIED. Остальные34 архива сохранены; PC originals не удалялись.
Свежие prebackup, automatic apply backup и postbackup добавили3: итог37 архивов,
used488163539 B / free48707373 B, quota512МиБ unchanged.
Pre/post копии прошли full rootless networkless isolated restore/audit/interlock
и независимую PC decrypt; plaintext ключи/dump не писались. Disposable targets
удалены. Это не RPO/RTO и не восстановление поверх primary.

Точный prepared package3183111 B/SHA c9b42feda2b08cb657a9e013026fdbe239f18a78562c4e953bf77a79f57a7a93
проверен на ПК до apply. Первый и единственный apply вернул1, exact target уже
работал. Повторного apply не было. Один stock reconcile после настоящего PAUSED
heartbeat и всех strict проверок завершил **оба VERIFIED**: runtime_changedFalse,
binding_changedFalse, task_admission_resumedFalse. Причина initial apply failure
не доказана; исходный private log сохранён, код1 не переименован в success.
Журналы вручную не менялись.

Все пять контейнеров running/nonprivileged/noOOM/restartCount0, rootless/runtime
policy и 13 module SHA проверены. API/Telegram/voice используют exact images
e3a58446/b3d91a94. Основная PostgreSQL имеет прежние ID/image/start от27октября.
Developer worker/broker/watchdog выключены; другие проекты и CRM VPS не трогали.

## Подтверждение обычного приёма: доказанный конфликт и bounded repair

В настоящем Telegram Web два новых owner confirmations отвергнуты **до TTL**.
Read-only диагностика установила по одному барьеру у каждой карточки:
`telegram_voice_worker_heartbeat`, state BUSY, текущий revision. `process_or_pause`
выдаёт BUSY при timeout захвата admission lock; `telegram_control.transport_only`
допускает только IDLE/PAUSED. Это реальная причина отказов карточек, а не
доказанная причина прежних недоставленных voice replies.

На120s остановлен только существующий exact-source voice контейнер, с гарантированным
автоматическим start того же ID/image. Новая настоящая owner card подтверждена
через Telegram, **OPEN159**, старые задачи не возобновлялись, paid rights не выдавались.
Worker автоматически вернулся в04:26:05UTC, StartedAt изменился, ID/image/config
сохранились. Это один явный stop/start, не «без дополнительных запусков».
Повторные runtime/module checks прошли; свежий heartbeat IDLE и Telegram ready.
Ни guard, ни audit projection, ни TTL/epoch/source checks не отключались;
прямого DB resume и подмены журнала не было.

**Постоянного исправления BUSY-конфликта в коде пока нет.** Нужна следующая
ограниченная локальная доработка с тестами: отличать admission contention от
реального выполнения, сохраняя запрет подтверждения при настоящих изменениях.
Новую версию на сервер этот exact PR152 grant не разрешает.

## Telegram: фактическая приёмка

Два новых текстовых вопроса «Какие задачи на завтрашний день?» доставлены SENT.
Оба ответа независимо совпали с текущими записями: 9декабря2026/Europe Moscow,
0 подходящих датированных задач, без save/picker и новых records. Наличие59
личных записей не означает, что у них назначен срок на завтра.
Server intake→SENT: **21.198s и9.548s**. Второй ответ уже виден при UI-проверке
через26.769s после отправки: это верхняя граница наблюдения, не точное время
доставки и не SLA. Первый UI sample наблюдался через49.577s, тоже верхняя граница.

Финальная полная audit/ledger проверка прошла. Records/projects/priorities/
deadlines/effort и старые3 SENDING/UNCERTAIN совпали с исходным PR151 snapshot,
который независимо сверялся до установки. Baseline после установки не сбрасывался.
Counts_delta0, event_counts новых personal records/Google/reminders/briefings0,
actual4/reserved0/uncertain0 unchanged; это финансовые counters, не Telegram deliveries.
Новых delivery failures в bounded read-only hints нет; hints не заменяют HMAC proof.

**Свежая прямая voice-проверка PENDING**: новый owner voice sample запрошен,
на момент полного snapshot04:28:49UTC voice_queries0. Старые две недоставленные
записи не повторялись и не очищались. Текст, IDLE и успешное ASR старой версии
не доказывают полный voice SENT сейчас. PR152 добавляет безопасную диагностику;
устранение первоначальной причины недоставки пока не доказано.

## Защищённый installed checkpoint

`installed-checkpoint-recovery.enc`: **3191915 B**, SHA-256
`09fdb63384fe587f77b117c1ab16168b07aafb056a2650ad5378973f0b633b53`. Независимая PC decrypt PASS: source/preparation/file pins,
оба VERIFIED, текущий Telegram binding, voice/Calendar profiles и ключи совпали
с проверенным prepared package. ACL только владелец и SYSTEM. Внутри честный
статус `INSTALLED_VERIFIED_TEXT_PASS_VOICE_PENDING`, voice_acceptance_completeFalse.
Private PC directory:
`C:/Users/Zver/.codex/private-backups/jarvis-2/send-diagnostics-release-20261208-024155`.
DB dump/model/image payloads и backup encryption key в capsule не включены;
они, отдельные ciphertext archives и предыдущие profiles нужны для восстановления.
Откат только после проверки data/binding compatibility и нового exact разрешения,
без автоматического restore поверх primary.

Сохранённые неудачные попытки: ошибочная константа quota в операторном helper
остановлена assert до retention INTENT, затем исправлена без снятия проверки;
недостающие локальные forecast/capsule metadata добавлены до соответствующих
операций; ранний DB probe во время объявленной voice-паузы failed, после возврата
тот же probe PASS. Это не скрытые PASS и не ошибки кода, исправленные на сервере.

## Продолжение

До05:07:17UTC разрешён текущий exact scope. После окна нужен новый grant;
не продлевать его автоматически. Для завершения voice acceptance нужен один
новый прямой owner voice вопрос, один completion, фактический SENT и правильный
полный ответ. При UNCERTAIN читать новые безопасные diagnostic поля, не повторять
отправку вслепую. ASR/ack/replay отдельно не закрывают доставку. Если пользователь
ещё не отправил sample, сохранять PENDING, не придумывать результат.

Общий этап3 Jarvis 2.0 остаётся частичным. После надёжной доставки — память/
Decision Log, нагрузка и управляемая проактивность по отдельному заданию;
автономный AI-разработчик не включается. Paid/Google/briefings/merge0.

Private checkpoint `.runtime/pr152-release`.
[Точные metadata](../operations/PR152_INSTALLED_2026-12-08.json).
