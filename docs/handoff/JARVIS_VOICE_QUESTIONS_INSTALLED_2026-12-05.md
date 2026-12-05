# PR147 установлен; текст проверен, новая голосовая проверка ожидается

Обновление17:36МСК: новая голосовая владельца проверена, voice acceptance PASS.
[Текущий результат и полный recovery](JARVIS_VOICE_QUESTIONS_ACCEPTED_2026-12-05.md).
Состояние pending ниже — исторический checkpoint до новой записи.

5 декабря 2026, 16:52–17:21 МСК. Владелец ответил «Делай» после предложения
установить exact подготовленный PR147 и проверить голосовые вопросы в Telegram.
Записано новое installation window13:52:09–14:52:09UTC; старое утреннее окно
не продлевалось. Разрешены exact install, необходимые backup/restore/PC custody,
bounded repair штатной сверкой и owner Telegram acceptance. Paid AI, Google writes,
брифинги, merge, quota/access/retention changes и возобновление старых задач запрещены.

## Установленная версия

- PR147/source `60f6d442d1bfc6a103e07040695f9b7a95ab31c9`.
- Bundle `5536464469c6ee2443c1518fb7e894a0e8d945a18f59af36d2baf2e3da363cd7`.
- Preparation `12cc65863f02caf7cb0338d7e1f09a739d55c97997c77cc5809eb26794207c7e`.
- Candidate `/home/acc-control/jarvis-voice-questions-60f6d44-release/candidate`.
- App `sha256:c29845bcdf4d04fcfe3ea1b962d80e57f9995e5c0177c817a83903402cd9040b`.
- Speech `sha256:7760b7127e9ab23b36308abdf73f7c700d4c3180fa05ce08334577e7ddc0b496`.

PR остаётся Draft/open/unmerged, base PR146/ac8fc2d. CI47426231357 SUCCESS
повторно сверен с exact head и mergef348627/tree f875cf9 перед установкой и
после неё. Прежние3612passed/1skipped/1warning не объявлены новым прогоном.
Application source не изменён; проверены хеши шести затронутых модулей в живом
контейнере, CLI read-recovery wiring и source/image/runtime boundaries.

Оба журнала deployment/activation VERIFIED. Пять intended служб running,
restart0/noOOM, developer worker/broker/watchdog остановлены. Та же primary DB
`e5a5feb649c66e6ea13a03d8d059ea4c30a47da615af81ef671760fb73afc028`.
API/Telegram/voice используют exact новые images/source labels. Последняя проверка
runtime17:20МСК: disposable restore targets отсутствуют, живые ID/image/start
не менялись после первоначального apply и во время reconcile.

## Ошибка установки и ограниченное восстановление

Один apply завершился exit1/RuntimeError при уже работающем exact target,
deployment INTENT/activation DEPLOYMENT_ATTEMPTED. Apply не повторялся.
Свежие audit/ledger/control и source/image/runtime сверены; control PAUSED143,
recoveryFalse, actual4/reserved0/uncertain0. Первый stock reconcile остановился
на неизменённой strict voice-heartbeat проверке.

Отдельный запуск ровно этой strict проверки в штатном maintenance container
завершился exit0/stderr0, без изменения runtime. После этого второй ограниченный
stock reconcile использовал более свежий настоящий PAUSED heartbeat (не старше
10 секунд на входе вместо допустимых45). Сама stock проверка, её45-секундный
лимит, fencing/permissions и source pins не менялись. Оба полных postcheck прошли;
PLANNING_ACTIVATION_RECONCILED/runtime_changedFalse/binding_changedFalse/
task_admission_resumedFalse/paid_calls0. Начальная причина RuntimeError **не доказана**;
ожидание свежего heartbeat не выдаётся за доказательство причины.

Deployment/activation journals закрыты только штатным reconcile. Ручной подмены,
повторного apply, повторной замены контейнеров, отключения защит или нового build нет.

## Резервные копии и восстановление

Перед установкой fresh3-copy forecast: free72458478B vs required66753086B,
RAM dump10710453B, assumption21551978B/copy. Прогноз не является гарантией
трёх максимальных дампов; штатные quota/per-dump/disk guards сохранены.

| Копия | Файл | Байты | Cipher SHA-256 |
| --- | --- | ---: | --- |
| До установки | backup_9daace93780f4ff8829e0c68d81b9b65.enc | 10711130 | 4e15f269609a2be30730e1d210e9ad34b23250bf12b554e483686c4658ed3eb8 |
| После установки | backup_26b1dbdf5fdf4edcb0b18b0866629dda.enc | 10722055 | a0b6eb21f619b595094bd06c3007a91f9d760928093e856451d826a0b3cb1ecf |

Обе прошли полный штатный rootless/networknone disposable audit restore:
audit_anchor_verified/primary_modifiedFalse; tmpfs512MiB/memory1GiB, TCP127.0.0.1
readiness, без портов и restore-over-primary. Временные targets удалены.
PC ciphertext независимо расшифрован и проверен по schema/bundle/date/dumpSHA;
ключи и plaintext dump не записаны. Protected directory owner+SYSTEM тот же,
что у [подготовленного пакета](JARVIS_VOICE_QUESTIONS_RELEASE_PREPARED_2026-12-05.md).

Большая SFTP-передача prebackup зависла с нулевым локальным partial. Остановлены
только точные локальные reader/launcher процессы; серверная backup операция не
повторялась. Ciphertext получен через существующий проверенный SSH, size/SHA сверены
до сохранения, затем выполнена независимая AEAD/header/dump проверка. Postbackup
передан тем же способом. Ошибка транспорта не скрывается как успешная передача.

Сохранены все41 исходных архива byte/SHA; добавлены ровно3 штатных архива
(pre/apply/post), теперь44. Удалений на этом этапе0, quota512MiB неизменна.
Used496559467B/free40311445B (38.44MiB). Следующий release требует нового capacity
плана; новые удаления и увеличение лимита не разрешены этим действием.

Encrypted installed-checkpoint-recovery.enc:2972735B,
SHA `e38024b9a49e5168c93b7e8b19e6b8471e9f1ca9720dc9012d9eccae23f6914c`.
PC копия независимо расшифрована: exact source, все prepared file pins,
deployment/activation VERIFIED, прежние voice/Calendar profiles/keys.
Пакет явно содержит voice_acceptance_completeFalse. Это installed runtime checkpoint
с текстовой проверкой, **не завершённая голосовая приёмка**. Payload образов/моделей
и DB dumps в пакет не входят; pre/post DB backups сохранены отдельно.
Rollback приложения только при подтверждённой совместимости данных и отдельном
exact разрешении. Слепого restore поверх primary или автоматического rollback нет.

## Что проверено через реальный Telegram

Через owner Web отправлен /resume и нажата штатная кнопка подтверждения.
OPEN144/recoveryFalse/actual4/reserved0/uncertain0, Telegramready/voiceIDLE свежие.
Повтор того же callback сообщил «уже использовано», новой эпохи/прав не создал.
Старые отменённые задачи не возобновлялись. Attention unchanged/off, briefing0.

Текст «Какие задачи на завтрашний день?» получил обычный ответ без save keyboard
и project picker: SENT, intake-to-observed-SENT16.071s. Ответ совпал с отдельным
read-only render текущих сохранённых записей. Это один измеренный текстовый ответ,
не phone/batch SLA и не доказательство скорости голоса.

Все личные records/projects/priorities/deadlines/efforts и старые UNCERTAIN deliveries
сохранили исходные fingerprints; counts_delta0, personal_inbox_record_created0.
Новых тестовых личных записей не создавали. Запрос №131179625 не удалялся.

Два UI-перенаправления исходного двухсекундного аудио остались forwarded messages,
включая попытку параметра Hide Sender's Name. Существующая owner-message проверка
отклоняет forward_origin до intake. Voice queries queued/completed0: это не live
speech success. Защита не ослаблялась, синтетические owner Updates не создавались,
старые DONE intake не переписывались. Запрошена одна **новая** голосовая запись
владельца. На17:19МСК её ещё нет; полная voice acceptance и durable voice replay
остаются NOT RUN. Подготовленные probes сохраняют полный критерий и не выдают
текстовую проверку за голосовую. CI replay/restart evidence остаётся отдельным.

## Обнаруженная неточность даты

В реальном ответе «Задачи на завтра» шапка выводит текущую дату05.12, хотя
завтра06.12. `personal_deadlines.overview` подставляет today в заголовок, а
`select_tasks` правильно сравнивает со today+1. Отдельная локальная fixture
с задачами05.12 и06.12 выбрала только06.12; данные не сохранялись.
Это дефект представления, не доказанная ошибка фильтрации или записи даты.
Он **не исправлен в установленном exact source60f6d44**. Нужен небольшой локальный
repair с проверками; новую версию нельзя незаметно подменить под разрешением PR147.
Совпадение read-only render не считается доказательством правильности шапки.

## Текущие границы и продолжение

Google reads/writes0, paidAI0, briefing activation0, новых прав0. Whole Stage3
по-прежнему частичен. General NLP, качество ASR/пунктуации и полноценный интеллектуальный
помощник этим ограниченным finite-routing исправлением не объявлены завершёнными.

Следующее необходимое действие — после новой голосовой владельца свежая read-only
проверка source/proposal/queue/completion/SENT, отсутствия новой личной записи и
save/project keyboard; затем независимый readonly DONE replay. До получения
этого входа не запускать full final acceptance/recovery verifier и не объявлять
voice acceptance PASS. Различать installed runtime checkpoint и full acceptance.
Затем локально устранить неправильную дату заголовка; server update новой версии
потребует отдельного точного разрешения. Дальнейшие этапы не разрешены автоматически.

[Машиночитаемые результаты](../operations/PR147_INSTALLED_2026-12-05.json).
Private checkpoints: `.runtime/voice-questions-release`; application source остаётся
60f6d44, более поздняя documentation-only ветка не является установленным кодом.
