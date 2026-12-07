# PR150: встроенный Telegram, свежий голос и replay проверены

7 декабря 2026. Владелец явно вызвал Browser и разрешил работу в уже открытом
Telegram. Затем выдал отдельный **read-only VPS grant09:38:53–10:38:53UTC
(12:38:53–13:38:53МСК)** и отправил новый прямой voice после resume. Старое
install окно08:29:08–09:29:08UTC не продлевалось. В этой фазе на VPS **нет**
installation/reconcile/uploads/diagnostic file writes/backups/restores/deletions/
quota changes/restarts/paid AI/Google calls/writes/briefing activation. Результаты
read-only проверок захватываются в RAM, сохраняются только локально/protectedPC.

## Рабочее состояние

- Exactsource `18f8380e688a5fa2a44786279ffc2f815a5eac07`, candidate
  `49359aea4199e5e3f4d1220490e959202b14dc3de916c8041aae7310e1bca44f`, preparation
  `6a949d8d57c33b2eb3d535f220dca297a3a5470ffe0487ab236b05fae8def46f`.
- Deployment/activation VERIFIED; прежние пять IDs/images/start, primaryDB,
  running/restart0/noOOM/nonprivileged; rootless policies и десять module SHA PASS.
  Developer worker/runtime-broker/watchdog остановлены, disposable targets removed.
- Настоящее owner-confirmation через свежую Telegram карточку сняло normal stop:
  **OPEN153/recoveryFalse/actual4/reserved0/uncertain0**. Старые отменённые задачи
  не возобновлялись, AI/code/server/project права не выдавались.
- Audit/ledger PASS, Telegram polling/ready; actual direct voice отвечен. Legacy
  `telegram_health.status.voice_enabled=False` не является доказательством отказа
  speech: функция оставляет defaultFalse. Capability проверена реальным ответом.
- Личные записи, назначения, priorities/deadlines/effort/preferences и старые
  UNCERTAIN совпали с immutable baseline08:33:39UTC; counts_delta0, новых records0.
  Attention unchanged/off, briefing profile events0, paid/Google events0.
- Все40DBarchives/latest byte/SHA прежние, used499121495B/free37749417B/
  quota512MiB unchanged. Новая backup capacity/retention этим не разрешена.
- [CI47750659962/run269](https://github.com/v71369322-lang/ai-command-center/actions/runs/47750659962)
  повторноSUCCESS/3663passed/1skip/2warnings; head18f8380/merge-refb939aa9/tree632bd824
  прежние. PR150 остаётся draft/open/unmerged, base unmergedPR149. Application
  source не менялся; новые пересекающиеся тестовые наборы не прибавлялись.

## Встроенный браузер работает

Управление нативным отдельным Chrome прежде обрывалось Esc. Это не доказывало
недоступность встроенной вкладки. После явного Browser-вызова найден штатный public
entry `scripts/browser-client.mjs`; `setupBrowserRuntime(...)` **возвращает agent**,
а не создаёт global binding. С выбранным `iab` этой сессии прочитана полная
`browser.documentation()`, использована уже открытая Telegram вкладка; cookies,
credentials и пользовательский профиль не копировались. Пустая локальная skills
папка пакета не означала отсутствия работающего browser runtime. Прежнее объяснение
оператора о невозможности пользоваться этой вкладкой было неточным.

В текущем browser binding сначала AX/state, затем только известный элемент или
наблюдаемая координата, после действия freshstate. Первый клик свежей карточки
не сразу показал результат; после проверки видимой страницы повторный клик той же
идемпотентной карточки дал success, позднее получено «уже использовано». Это не
двойное resume и не новые полномочия. Старую карточку повторно не использовали.
Причина первоначальных отказов старого подтверждения отдельно не доказана.

## Проверенные ответы и честные задержки

| Сценарий | По Telegram send→reply, секунды | Server intake→observed SENT, секунды |
| --- | ---: | ---: |
| Текст сразу после resume/накопленного voice | 62 | 22.672 |
| Текст после очистки очереди, без тяжёлых operator probes | 31 | 20.439 |
| Новый прямой voice после resume | 45 | 32.684 |

Telegram timestamps из видимых message time titles, точность1секунда. Server
latency начинается **после** получения сообщения ботом; этот показатель не
подменяет user-visible send→reply. Для нового voice до intake прошло~12.3s,
intake→ack16.357s, queue→SENT16.332s. В первом text-case перед server intake
прошло~40s. Предварительное заявление «текст6секунд» было неверным сопоставлением:
ответ09:35:59 принадлежал старому ожидавшему voice, не тексту. Ошибка исправлена
по source/intake/delivery audit; правильный ответ тексту —09:36:55.

Новый voice: intake09:38:24.339041, queue09:38:40.691367,
observed SENT09:38:57.022915UTC. Правильно распознан вопрос «Какие задачи на
завтрашний день?», ответ на2026-12-08 Europe/Moscow совпал с независимым чтением
актуальных записей; один queued/completed/answered/SENT, intakeDONE, без save/
project picker/new task/model/Calendar action. Первый text-case прошёл полную строгую приёмку09:45UTC. Дополнительный
text-case отдельно подтвердил один DONE/SENT и тот же answer hash без клавиатуры;
актуальные readiness/audit/ledger проверены короткой read-only транзакцией09:50UTC
(age7.774s/ready), с исходными контрольными границами.

Старый voice с intake09:21:58 дождался открытия admission: queue09:35:40,
SENT09:35:59.955809, intake→SENT841.401s. Он не переотправлялся и не воспроизводился
оператором; runtime обработал ожидавший capture. Его задержку **не** считать скоростью
нового нормального запроса. Для каждого из двух voice ровно по одному completion.

В новом worker cycle09:38:40.693653: root12.204s, ASR0.184s/download0.527s,
3full audits6.869s/admission3.355s/propose4.976s. В связанном pollcycle09:39:01.068181
root43.565s,8full audits19.378s/admission13.364s/collect9.537s,2sends0.638s;
цикл включает intake/ack и фон послеSENT. **Intervals nested/inclusive, не складывать**
и не считать root временем ответа. ASR model/параметры не менялись. В чистом textcycle09:46:39.905213
root32.529s,6full audits16.736s/admission6.913s/update16.648s/send0.445s;
root также включает фон после observedSENT09:46:35.137136 и не равен UI31s.
Observed SENT фиксируется после send/transport guards; UI timestamp ответа
09:46:32 может предшествовать этой durable отметке.

Для сравнения прошлый PR149 server voice46.335s, новый32.684s (разница13.651s,
около29% в этих двух образцах). Одного сравнения недостаточно для SLA или общего
обещания ускорения. User-visible45s voice/31s обычный text всё ещё требуют доработки.
Первый text62s зависит от recovery/backlog; это не единственный steady-state sample.

## Повтор без побочных эффектов и границы доказательства

Два завершённых durable voice query проверены в новом read-only процессе, HTTP и
Calendar providers отключены. Query.pendingFalse, replay возвращается без новых
updates/deliveries/audit/provider calls; DONE fingerprints неизменны. Live service
restart0. Проверка не переигрывает audio и не запускает ASR повторно.

Первый strict final probe остановился на readiness assertion. Точная причина
не доказана; snapshot freshness/дорогие проверки могли повлиять. Read-only check
затем показал ready, строгая финальная проверка целиком PASS без ослабления
assertions или сброса baseline. После нового контрольного text ещё один full probe завершился на том же
readiness assertion; его не помечали PASS. Дополнительный text и свежий ready
проверены отдельной короткой read-only транзакцией, без изменения production
или обхода контрольных guards. Итого два strict readiness failures, один
полный strict PASS, один дополнительный targeted PASS; разные проверки не складывать. В промежуточном heartbeat voiceBUSY при конкурирующих
read probes; это не следует скрывать или заменять вымышленным IDLE.

Privacy-filter первой выборки дал102slowcycles/28failed flags, включая paused/
admission paths; flags означают исключение цикла, не28неотвеченных запросов.
Типы этих исключений отдельно не классифицированы. Оба точно сопоставленных
voice work/reply cycles successful. Raw logs/text/credentials не опубликованы;
не более200строк на сервис. Дополнительная выборка для второго text208cycles/46failed flags сохранена
отдельно, исходная102/28не переписана; пересекающиеся выборки не складывать. Диагностические RPC не меняют authority.

## Сохранение и следующий ограниченный шаг

[Фильтрованные metadata и proofs](../operations/PR150_VOICE_ACCEPTED_2026-12-07.json)
сохранены на ветке `codex/pr150-telegram-accepted` от5c244694, без worktree/merge.
Private checkpoint `.runtime/atomic-voice-release`, metadata также на protectedPC
в прежнем каталоге atomic-voice-release-20261207-052606 (owner+SYSTEM). Исторический
`installed-checkpoint-recovery.enc` с pending acceptance сохранён без перезаписи;
новый recoverycipher не создавался, secret backup key в этом scope не читался.
Это диагностическое дополнение к прежним pre/post restore/recovery proofs,
не новая копия БД и не доказательство RPO/RTO/полной потери VPS.

Для следующей разработки приоритет — pre-intake polling delay и дорогие повторные
full audit/admission проверки при сохранении полного historical audit, Control/
stop/epoch/source/lease/fencing/controls-first/общего20/UNCERTAIN. Оценивать полную
send→reply и server intake→SENT отдельно. Не менять ASR по этому образцу и не
ослаблять проверку истории ради скорости; не добавлять автономного AI-разработчика,
новые сервисы или независимые grants. Общий этап3 остаётся частичным.

Новая разработка/установка/merge/cleanup/paid/Google/briefings этим read-only grant
не разрешены. По завершении измерений прекратить тяжёлые probes. Последующий
server scope сверять с конкретной задачей и новым сроком, не продлевать10:38:53UTC.
