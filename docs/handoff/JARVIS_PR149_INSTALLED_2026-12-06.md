# PR149 установлен: текст проверен, голосовой замер ожидается

Исторический pending checkpoint6декабря сохранён. Свежая голосовая проверка
[закрыта7декабря](JARVIS_PR149_VOICE_ACCEPTED_2026-12-07.md); исходные cipher,
grant и значения этого документа не выдаются за новую приёмку.

6 декабря 2026, checkpoint 18:28МСК. Новое точное разрешение владельца покрывает
15:04:20–16:04:20UTC: только пять перечисленных серверных дубликатов, установку
подготовленного PR149/3fb1d69 и живую проверку задержки Telegram. Старые окна не
продлевались. Платные AI, Google writes, брифинги, merge, изменение квоты и другие
удаления не разрешены и не выполнялись.

## Версия и проверки

- [Draft PR149](https://github.com/v71369322-lang/ai-command-center/pull/149) open/unmerged,
  зависит от PR148 и по-прежнему направлен в `codex/voice-reply-latency`.
- Source `3fb1d699065dae01c84f20a5db4a2dd8aae8b27f`;
  merge-ref `45c774a0caf8a5a747b5c194d5bb55daaf13ef63`.
- Оба дерева `fd0b7d137d0b2c66c8e79bcf6fe984cd462c6aba`.
- Candidate `b7c9aa8037ee26dc283ab3714862c9ca3cec7263bb9889a351357ea9ca9f0be3`;
  preparation `25476b793e5717876ec694c9f6b73c19e1e1b81399c1893cb3caaef1ef7610b7`.
- App `sha256:b632fd591ab56956515dcb9471fab4aa546901018f11545ff109c72cd7cd493d`;
  speech `sha256:37178581851d22886c5d3e396a0e61b71124df125fd954529903c64186a34581`.
- Каталог `/home/acc-control/jarvis-latency-profile-3fb1d69-release/candidate`.

Итоговый [CI268](https://github.com/v71369322-lang/ai-command-center/actions/runs/47642563404)
повторно сверен с фактическими PR head/merge-ref: SUCCESS, 3652passed/1skipped/
1warning, все18новых случаев включены. Отдельные infra1014/speech44/local96
пересекаются и не прибавляются. Исходный CI267 speech dependency audit failure,
точечный filelock4.3.3 и итоговые security gates описаны в
[исходном handoff](JARVIS_LATENCY_PROFILING_2026-12-06.md).
Во время установки application source, images и preparation не менялись.

Exact target запущен15:13:13UTC. Обе штатные записи deployment/activation VERIFIED;
rootless API/Telegram/voice имеют точные image/source/module hashes, running,
restarts0/noOOM/nonprivileged/read-only rootfs. Primary PostgreSQL container тот же,
без рестарта; Redis штатно пересоздан compose с прежним образом. Пять IDs/images/
start после reconcile совпадают с target, наблюдённым до него. Developer worker,
broker и watchdog остаются остановленными в assistant-only режиме; disposable
restore targets удалены. Другие проекты и CRM VPS не затрагивались.

## Одна попытка apply и штатное завершение

Apply выполнен один раз: exit1/BLOCKED_REQUIRES_INSPECTION при уже работающем
exact target и незавершённых журналах. Apply не повторялся; rollback/rebuild,
ручной подмены deployment/activation journals и ослабления guards нет.
Исходная причина apply failure **не доказана**.

Один штатный reconcile с полными preconditions/postchecks завершил оба журнала:
PLANNING_ACTIVATION_RECONCILED, runtime_changedFalse/binding_changedFalse/
task_admission_resumedFalse/paid_calls0. Wrapper дождался настоящего свежего PAUSED
heartbeat; строгий штатный предел10секунд не изменялся. Это не доказывает, что
первоначальная ошибка была вызвана heartbeat.

## Пять дубликатов и резервные копии

До удаления повторно проверены exact inventory/latest/quota, protected PC copies,
AEAD/SHA и доказательства пяти полных isolated restores. Удалены **только пять**
файлов из [точного согласованного списка](JARVIS_PR149_PREPARATION_2026-12-06.md).
Отдельный fsynced retention journal VERIFIED; освобождено38618061B (36.83МиБ).
Все остальные38архивов сохранены byte/SHA. Пять оригинальных ciphertext остаются
на защищённом ПК; автоматическая ротация не включалась.

После удаления free74639145B, свежий stock3-copy forecast70092026B — READY.
Фактический запас после prebackup проверен перед install. Созданы три новых
архива: pre, automatic apply и post; итог41архив, used496042287B,
free40828625B (38.94МиБ), quota512МиБ unchanged.

| Копия | Байты | SHA256 |
| --- | ---: | --- |
| Pre: backup_612a6130cb81446fb48f65dfe880d1d6.enc | 11268492 | 9d2e5c0669cf367a82cee10b716a41a7b67abf3f1a3b750b5a9a28d3c45fed64 |
| Post: backup_00b542d92b31404dadc395ac7e313079.enc | 11271975 | 29bde62ddbb3ef8e213fe6efd3f90b7cd11d01c080b7e15c11fa4e8e929e249d |

Обе новые копии прошли полный штатный rootless/networkless audit restore в
изолированный PostgreSQL: tmpfs512МиБ/memory1ГиБ, без портов, TCP127.0.0.1 readiness,
primary_modifiedFalse. После этого ciphertext независимо расшифрован на ПК в RAM:
AEAD/header bundle/date/dump SHA/PGDMP PASS, plaintext dump/keys не записывались.
Postbackup выполнен до Telegram tests. Это не доказательство RPO/RTO или
восстановления потерянного сервера; образы и ASR payload хранятся отдельно.

## Настоящий Telegram и задержка

Через существующий Telegram Web владельца отправлен `/resume`, подтверждена ровно
одна свежая карточка epoch149; результат OPEN150. Старые отменённые задачи не
возобновлены, paid/CRM/дополнительных прав это не выдало. DB control вручную не менялся.

Один новый текстовый вопрос «Какие задачи на завтрашний день?» получил SENT-ответ
с заголовком **«Задачи на завтра · 2026-12-07 · Europe/Moscow»**. Ответ совпал с
независимым чтением текущих записей. Нет save/project picker и новой задачи.
Intake→observed SENT **17.954секунды** — один server-side sample после приёма БД,
не полный телефонный round-trip, SLA или контролируемое сравнение с PR148.
Ускорение не доказано; текстовая задержка всё ещё велика.

Новый fixed-schema profiler реально работает. В ограниченной выборке последним
200строкам каждого сервиса соответствуют205slow cycles; сырой текст логов не
выводился и не публиковался. Цикл с этим текстовым ответом закончился15:22:14.896629UTC:

| Интервал | Вызовы | Время |
| --- | ---: | ---: |
| telegram.poll целиком | 1 | 33.395s |
| db.audit | 6 | 17.361s |
| db.admission | 11 | 6.267s |
| telegram.update | 1 | 14.263s |
| telegram.send | 1 | 0.309s |
| telegram.background | 1 | 6.736s |
| telegram.get_updates | 1 | 0.380s |
| voice.collect | 1 | 0.238s |

Это **вложенные inclusive интервалы**: их нельзя складывать. Цикл завершился после
SENT и включает фоновую работу; его33.395s нельзя выдавать за время ответа17.954s.
Данные показывают существенную стоимость повторных полных audit checks и admission,
а транспорт отправки в этом цикле занял0.309s. Они не доказывают стоимость ASR
или единственную причину голосовой задержки. Выборка включает PAUSED install/
reconcile и операторские read-only probes; escaped-exception counts не являются
частотой отказов пользовательских запросов. Полные проверки и TTL сохранены.

**Свежая прямая owner voice пока ожидается.** Владельцу предложен один новый
голосовой вопрос. Voice queue/completion/replay и ASR latency этой версии
NOT RUN/PENDING; старые сообщения не переотправлялись, прежние voice samples не
выдаются за новую проверку. Модель/параметры ASR не менялись.

Pre-install personal records/projects/priorities/deadlines/effort/preferences и
старые UNCERTAIN fingerprints неизменны, counts_delta0. Audit/ledger PASS,
OPEN150/recoveryFalse/actual4/reserved0/uncertain0; свежие Telegramready/voiceIDLE.
Attention unchanged/off, personal briefing profile events0. Paid/Google calls/
writes/briefing activation0, новых персональных записей0.

## Защищённый installed checkpoint и продолжение

`installed-checkpoint-recovery.enc`:3083856B, SHA256
`a1524e888449b00efa59d0e67bd92f6c85ed2ad625c146c4854bb948b56057de`.
Копии на VPS и private PC:
`C:/Users/Zver/.codex/private-backups/jarvis-2/latency-profiling-release-20261206-121511`.
Независимая PC decrypt в RAM проверила source bundle/preparation/all file pins,
оба VERIFIED journals, pre/post restore proofs, byte-equal voice/Calendar profiles
и keys против prepared package, active Telegram binding. ACL только владелец и
SYSTEM. Secrets внутри cipher, не в Git; DB ciphertext отдельно. Checkpoint
честно voice_acceptance_completeFalse. Подготовленный и capacity-blocked пакеты
сохранены отдельно, не переписаны.

Первый builder остановился до создания cipher: два metadata proof файла ещё не
были скопированы в release directory. Скопированы существующие точные grant/
stock-reconcile proofs, повторный builder/независимая проверка PASS. Runtime,
journals, source и полномочия из-за этого не менялись.

Ближайший незавершённый результат — один свежий voice вопрос: правильная дата,
один queued/completed/SENT без новой записи, ASR/download/propose и durable timing,
затем DONE replay в независимом read-only процессе без HTTP/restart live служб.
Нового deployment не требуется. После16:04:20UTC нужен новый конкретный read-only
scope; текущее окно не продлевать молча. Затем выбирать ограниченное локальное
исправление стоимости audit/admission по доказательствам, сохраняя tamper detection,
permissions/lease/fencing и UNCERTAIN. Отключение аудита или простой TTL cache не
считать допустимым ускорением.

Общий этап3 частичный. Полная управляемая память, анализ нагрузки, согласованная
проактивность и интеллектуальный стиль ещё не завершены; этапы4–6 не объявляются
готовыми. Дополнительные исходные изменения/установка/merge/paid/Google/брифинги
не разрешаются этим handoff. Private checkpoint `.runtime/latency-profiling-release`.
[Проверяемые runtime, backup и timing proofs](../operations/PR149_INSTALLED_2026-12-06.json).
