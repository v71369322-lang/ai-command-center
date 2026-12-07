# PR149: свежий голос проверен, высокая задержка измерена

7 декабря 2026, 06:57МСК. Владелец отдельно разрешил один час read-only проверки
VPS, отправленного голосового и отсутствия дублей:03:52:34–04:52:34UTC.
Прежнее install window6декабря не продлевалось и не переписывалось. Установка,
изменение приложения/служб, удаления, платные AI, Google changes и брифинги
не разрешены и не выполнялись. Записаны только диагностические доказательства.

## Фактическое состояние

[PR149](https://github.com/v71369322-lang/ai-command-center/pull/149) остаётся
draft/open/unmerged, base `codex/voice-reply-latency`, source
`3fb1d699065dae01c84f20a5db4a2dd8aae8b27f`, merge-ref
`45c774a0caf8a5a747b5c194d5bb55daaf13ef63`. Фактический CI268/47642563404
SUCCESS повторно сверен с этим HEAD. Результат исходного набора3652passed/
1skipped/1warning не складывается с отдельными пересекающимися проверками.
Приложение и CI не менялись в текущем этапе.

Read-only reconciliation03:53UTC и runtime/module checks03:54UTC подтвердили
оба VERIFIED, тот же candidateb7c9aa80/preparation25476b79, те же пять container
IDs/images/start, primaryDB без рестарта. Running/restarts0/noOOM/nonprivileged,
rootfs RO кроме DB; точные девять module hashes и assistant CLI recovery binding
PASS. Developer worker/broker/watchdog остановлены, disposable restores отсутствуют.
Все41архива byte/SHA/latest сохранены, used496042287B/free40828625B/quota512МиБ
unchanged. Audit/ledger PASS, OPEN150/recoveryFalse/actual4/reserved0/uncertain0,
свежие Telegramready/voiceIDLE, attention unchanged/off, briefing profile events0.
Systemd journal прочитан только в фильтрованной сводке, без сырого содержимого.

## Настоящий голос и однократность

Прямая owner voice поступила7декабря03:51:32.781332UTC, до начала нового
операторского окна; сама штатная обработка уже завершилась до диагностического
подключения. Окно разрешает **наблюдение** этого сообщения, не его повторную
отправку или повторный ASR. Observation interval начинается с прежней установки,
а срок нового read-only разрешения хранится отдельно.

Распознан именно вопрос «Какие задачи на завтрашний день?». Один queued, один
completed/answered/SENT, исходный intakeDONE. Ответ соответствует независимому
текущему чтению записей, заголовок **«Задачи на завтра · 2026-12-08 · Europe/Moscow»**.
Нет save/project picker, task_created/project_selected/events_changed/model_called
False. Новых персональных записей нет. Personal/project/priority/deadline/effort/
preferences и старые UNCERTAIN fingerprints совпадают с исходным pre-install
baseline6декабря; counts_delta0. Baseline не сбрасывался.

Функциональная приёмка этого голосового вопроса **PASS**. Это один короткий образец,
не проверка общего качества ASR, SLA или контролируемое сравнение версий.

| Наблюдение | Значение |
| --- | ---: |
| Intake → подтверждение получения SENT | 13.406s |
| Intake → полный ответ observed SENT | 46.335s |
| Intake → durable read queue | 25.795s |
| Queue → полный ответ observed SENT | 20.540s |
| Decoder invocation | 0.369s |
| Audio download/check | 0.460s |

Queue03:51:58.576751UTC, SENT03:52:19.116589UTC. Это серверные durable timestamps,
не весь телефонный round-trip. Ускорение относительно прежнего единичного
PR148sample44.180s не доказано; задержка короткого вопроса остаётся чрезмерной.

## Какие участки заняли время

Прочитаны только strict fixed-schema latency JSON в ограниченном интервале
03:51:10–03:52:45UTC, максимум200строк на сервис. Получено21slow cycle; сырой текст,
аудио, транскрипты, exception messages и credentials не включены в доказательства.

Voice workcycle закончился03:51:58.579662UTC — через0.003s после durable queue,
то есть наблюдение точно сопоставлено с этим коротким запросом:

| Участок | Вызовы | Время |
| --- | ---: | ---: |
| voice.process целиком | 1 | 17.187s |
| db.audit | 4 | 9.036s |
| db.admission | 4 | 5.954s |
| voice.asr | 1 | 0.369s |
| voice.download | 1 | 0.460s |
| voice.propose | 1 | 2.479s |

В соответствующем цикле полного ответа, завершившемся03:52:25.623062UTC:
telegram.poll31.408s; db.audit5calls/11.422s; db.admission10calls/11.283s;
voice.collect12.194s; telegram.send0.408s; background5.084s; getUpdates0.299s.
Этот цикл включает фоновую работу после SENT, поэтому31.408s не равны задержке
полного ответа и не целиком лежат между queue и SENT.

Все stage durations **inclusive и вложенные**: их нельзя складывать. Измерения
подтверждают существенную стоимость повторных полных audit checks и общего
admission path; decoder занял менее половины секунды в этом образце. До начала
workcycle также было ожидание. Три escaped-exception voice cycles в выборке имеют
только admission stages; фиксированная схема не раскрывает тип исключения, поэтому
не объявляем их доказанными lock timeouts или отказами пользовательских запросов.
Причина первоначального install apply failure6декабря по-прежнему UNPROVEN.

Следующий ограниченный этап разработки — уменьшить стоимость повторных проверок
и ожидания admission по воспроизводимому сценарию. Сохранять историческую tamper
detection, глобальные полномочия/controls-first/lease/fencing и UNCERTAIN. Отключение
аудита, ослабление таймаутов или непроверенный TTL cache не являются готовым решением.
Изменение ASR модели этим замером не обосновано. Реализация/новая установка
этим read-only разрешением не выполнялись.

## Независимый replay и сохранность доказательств

DONE replay выполнен в новом процессе с PostgreSQL REPEATABLE READ/READ ONLY,
HTTP/provider disabled. Query.pendingFalse, исходный intakeDONE/fingerprint
unchanged. Новых updates/deliveries/audit events/provider calls0. Live службы
не перезапускались; старое аудио не скачивалось и повторно не распознавалось.

В операторском probe исправлено только сравнение дат при переходе через полночь:
«завтра» определяется относительно даты **собственного intake**, а не даты запуска
проверки. Исторический текст6декабря с датой7декабря остаётся правильным; его
повторный render7декабря закономерно отличается. Этот исторический флаг не
подменяет независимую проверку нового voice ответа. Приложение/guards/baseline
и хранимые сообщения не менялись.

Новый diagnostic companion на защищённом ПК:
`C:/Users/Zver/.codex/private-backups/jarvis-2/latency-profiling-release-20261206-121511/acceptance-20261207-035234/voice-acceptance-proofs.zip`.
26525B, SHA256 `8e3ad84c5667583862f58ce3162ff0666859344050d28bd65818aabc41e948bf`.
Содержит grant, selected read-only snapshots, probes, timings и replay; каждый
file SHA и ZIP integrity независимо сверены с копией на ПК. Credentials/raw logs/
audio/transcripts не содержит, ACL owner+SYSTEM. Исходный encrypted installed
checkpoint3083856B/SHAa1524e88 повторно сверен и сохранён как исторический
voice_pending; новый runtime cipher/DB backup не создавался. Companion не заменяет
исходный credential-bearing recovery package, DB archives и отдельно хранимые images.

Одна локальная ошибка имени operator.py, перекрывшего стандартный Python module,
исправлена переименованием до первого SSH подключения. Разрешение не продлевалось,
серверные операции из-за этого не повторялись.

Apply/reconcile/backup/delete/quota changes/source edits/live restarts/paidAI/
Google calls/writes/briefing activation0 в текущем scope. Другие проекты и CRM VPS
не затронуты. Этап3 остаётся частичным: проверка одного вопроса не завершает память,
анализ нагрузки, согласованную проактивность и интеллектуальный стиль. Этапы4–6
не объявляются готовыми. После04:52:34UTC окно не продлевать молча.

[Проверяемые данные приёмки](../operations/PR149_VOICE_ACCEPTED_2026-12-07.json).
[Исходная установка и неизменённый recovery checkpoint](JARVIS_PR149_INSTALLED_2026-12-06.md).
Private checkpoint `.runtime/pr149-voice-acceptance-20261207`.
