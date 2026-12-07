# PR151 установлен: проверенное состояние и живой замер

7 декабря 2026. Новое точное разрешение владельца «разрешаю»: 15:55:55–16:55:55 UTC
(18:55:55–19:55:55 МСК). Только пять ранее перечисленных старых server copies,
exact PR151, свежие backup/restore/PC custody и Telegram acceptance. Старое окно
подготовки не продлевалось. Без других удалений, изменения квоты, merge, paid AI,
Google writes и включения брифингов. Ветка `codex/pr151-installation` от8926a69,
без нового worktree и без изменения application source.

## Выпуск и установка

[PR151](https://github.com/v71369322-lang/ai-command-center/pull/151) остаётся
Draft/open/unmerged, база unmergedPR150 `codex/telegram-audit-latency`.
Source `6c5853d666fabb6a1f28480ae6ae90fef012fb6b`, merge-ref921e6e15, общий tree625d0e61.
[CI271](https://github.com/v71369322-lang/ai-command-center/actions/runs/47837206599)
повторно SUCCESS:3696passed/1skip/1warning, infra1014/speech44 отдельно. Наборы
не складывать; synthetic CI не заменяет live acceptance.

Candidate `b556deb7064104b517694aeb1c80b36af2251ee22860bf168884f56caba571fa`,
preparation `7b12b4b909e62f4e4d95a6f44dc193f959fc73ce2a583ff2e3fd4aac3ecfdfc9`.
App a91cb416 / speech89592a6a — те же immutable образы из exact SHA, без смены labels.
11 module pins, model/profile/binding и runtime policy проверены.

Первый и единственный apply вернул1. Exact target уже работал; повторного apply
не было. Stock reconcile после genuine PAUSED heartbeat и всех прежних strict
checks завершил обе VERIFIED. Runtime_changedFalse/binding_changedFalse/
task_admission_resumedFalse. Причина initial apply failure не доказана; raw log
сохранён приватно, код1 не переименован в success. Журналы вручную не менялись.

Текущие пять контейнеров running/restart0/noOOM/nonprivileged; PostgreSQL имеет
прежние ID/image/start. После первого наблюдения целевой версии IDs/images/start
не менялись. Developer worker/broker/watchdog выключены. CRM/другие проекты не
затронуты. Audit/ledger PASS, actual4/reserved0/uncertain0; recoveryFalse.
Финальные control и свежие heartbeats находятся в metadata.

## Копии и восстановление

Удалены ровно пять разрешённых файлов из
[списка подготовки](JARVIS_PR151_PREPARATION_2026-12-07.md), всего43755129B.
До удаления fresh PC AEAD/header/dump proof и все5 full isolated restore proofs
совпали с names/sizes/SHA и stock protected set/proposal. Retention operation
VERIFIED; остальные35 архивов/latest/runtime сохранены, оригиналы на ПК остались.

Fresh prebackup, automatic apply backup и postbackup добавили3 архива: всего38.
Квота512МиБ unchanged; used490874096B/free45996816B.
Pre/post копии прошли full rootless networkless isolated restore/audit anchor/
interlock и независимую PC decrypt; plaintext dump/key не записывались.
Tmpfs512МиБ/memory1ГиБ/TCP127.0.0.1 readiness; disposable targets удалены.
Это не RPO/RTO и не восстановление поверх primary.

Один health probe запущен раньше окончания postbackup restore и упал на
утверждении об отсутствии disposable targets (line21). После завершения restore
та же проверка прошла без ослабления guard; ранний failure сохранён отдельно.

Encrypted installed checkpoint: 3179707B,
SHA256 `911548edb396234243c8c197907cb7566ea3d8db65a12bf57c5036ad6b379b23`. Независимая PC decrypt PASS: source/preparation/file pins,
обе VERIFIED, те же voice/Calendar profiles/keys и активный Telegram binding.
ACL владелец+SYSTEM. Private PC каталог:
`C:/Users/Zver/.codex/private-backups/jarvis-2/local-read-release-20261207-143307`.
DB dump/model/image payloads в capsule не включены; отдельные DB ciphertexts,
серверные образы и модель нужны для восстановления.

## Telegram и скорость

Текст: **PASS**; новый прямой голос: **FAILED: 2 UNCERTAIN deliveries**.
Telegram send→reply:18s и21s (два независимых text requests); прежний sample PR150
был31s. Server intake→observed SENT: [13.539, 13.574] секунд. Дата8декабря
Europe/Moscow и ответ сравнены с текущими записями; нет save/picker/new record.
Fresh owner confirmation открыла обычный приём: OPEN156; старые отменённые задачи
не возобновлялись, paid rights не выдавались. Samples не являются SLA.

Два новых прямых owner voice сообщения:19:13:33 и19:21:36МСК; ack через30s/20s.
Оба правильно распознаны, intent deadline_view, правильная дата8декабря,
по одному completion/исходному DONE, без новых записей/проектов/model/Google.
Но оба final answer delivery стали UNCERTAIN, message_id не известен, в Telegram
полного ответа нет. **Голосовая end-to-end приёмка НЕ ПРОШЛА.** Успешное ASR/
построение ответа и подтверждение получения не являются доставкой полного ответа.

Offline sendMessage validation и request anchors PASS. Полные тела обоих
неподтверждённых запросов равны по JSON уже подтверждённому текстовому ответу;
credentials/binding unchanged. Причина исключения send/receipt не доказана:
существующий catch не сохраняет безопасный код ошибки. Первый send занял243ms;
это не доказывает конкретный HTTP/network/guard/receipt failure. Неподтверждённые
sends не повторялись и не переводились вручную в SENT/CANCELLED. Новый отдельный
текстовый read после первого failure доставлен за21s.

Первый ASR0.459s/download0.520s; worker root17.081s, audit3calls8.032s,
admission3calls6.519s, propose6.035s. Это inclusive/nested durations, не складывать.
Оба DONE queries независимо проиграны read-only в новом процессе:2replays,
0provider/update/delivery/audit и без live restart. Этот PASS подтверждает
отсутствие повторов, а не исправление недоставленных ответов.

Исходный строгий probe упал на baseline fingerprint UNCERTAIN deliveries;
baseline и assert не сбрасывались. Отдельный diagnostic snapshot сохранил failure:
изменился только delivery fingerprint, личные records/projects/priorities/deadlines/
effort и counts_delta0. Независимая полная audit-проверка, исключив ровно два
подтверждённых новых test delivery IDs, доказала неизменность старых UNCERTAIN.
Это диагностическое объяснение, не ослабление или успешный прогон исходной приёмки.
Один snapshot был stale; позднейший отдельный fresh readiness check дал
Telegramready16.92s/voiceIDLE0.78s. Stale observation сохранено.

Платные вызовы0, Google calls/writes0, брифинги off. Неудачный голосовой тест
не заменять старым audio/replay, CI mock или текстовым sample. Статус:
`INSTALLED_VERIFIED_TEXT_PASS_VOICE_DELIVERY_FAILED_UNCERTAIN`. Общий этап3 остаётся частичным.

## Продолжение и ограничения

Первый приоритет — безопасная диагностика причины UNCERTAIN на границе
ConfiguredTelegramHTTP.call/sendMessage/result validation: сохранять только
фиксированный код/категорию ошибки без URL/token/response body/private text.
Нужны осмысленные tests нераскрытия секретов, сохранения at-most-once и guards,
затем actual CI и конкретный новый release package. Два voice образца уже получены;
не просить дополнительные до исправления диагностики/причины.
Не включать слепые write retries и не очищать две UNCERTAIN строки ради PASS.

Дальнейшие серверные действия только в текущем exact scope до16:55:55UTC;
после нужен новый grant. Не повторять установку/retention и не сбрасывать baseline.
Новая версия/rollback не разрешены этим exact PR151 grant. Последующий voice
тест должен подтвердить полный SENT и фактическую доставку; ASR или replay
по отдельности не закрывают этот blocker.

После закрытия замера вернуться к общему этапу3: память/Decision Log, нагрузка
и проактивность по отдельному ограниченному заданию. Ускорение не является
завершением общего маршрута Jarvis. Новые deployment/merge/paid AI/Google changes/
брифинги этим handoff не разрешены. Rollback только по новому exact разрешению
и после проверки совместимости данных/bindings, без restore-over-primary.

Private checkpoint `.runtime/pr151-release`.
[Точные metadata и proofs](../operations/PR151_INSTALLED_2026-12-07.json).
