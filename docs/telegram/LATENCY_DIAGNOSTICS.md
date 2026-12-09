# Измерение задержек Telegram и offline voice

9 декабря — **Владелец закрыл проект. Проверки задержек и разработка прекращены.**
Jarvis Telegram/voice и его user Docker остановлены, автозапуск отключён.
Данные сохранены в проверенном recovery package; удаление оригиналов требует
отдельного подтверждения. Не устанавливать PR153 и не возобновлять Telegram tests
на основании старых разрешений.
[Закрытие проекта](../handoff/PROJECT_CLOSURE_2026-12-09.md).

8 декабря — **PR153: exact выпуск/защищённый PC package проверены; НЕ УСТАНОВЛЕН**.
Source62b3dc2/candidateb11b07f5/preparation71c913ed, CI274 SUCCESS; app/speech/
14 module pins/stock inspect PASS. Runtime PR152/оба VERIFIED/те же5 контейнеров,
ready/IDLE/OPEN159; личные записи и37 архивов сохранены. Capacity blocked:
3 exact старые copies/32264087B предложены stock; PC/AEAD/3 restores PASS.
Удалено0/apply0/paid/Google/Telegram tests/briefings0. Новых live замеров нет.
Далее отдельное решение об установке и проверка fresh owner resume без operator
pause; candidate не доказывает ускорение. Общий этап3 частичный.
[Пакет и проверяемый план](../handoff/JARVIS_PR153_PREPARATION_2026-12-08.md).

8 декабря — **PR153/source62b3dc2: CI274 SUCCESS, НЕ УСТАНОВЛЕН**.
Exact admission timeout возвращает внутренний CONTENDED без heartbeat write;
после освобождения lock прежний BUSY больше не создаёт ложную активность.
Advisory BUSY, transport projection, полномочия и полный audit сохранены.
Реальные PG lock/callback регрессии в CI; основной3742 passed/1 skipped/2 warnings,
отдельно infra1014/speech44. Local PG/container NOT RUN: Docker daemon OFF.
Новых live замеров нет; уменьшение задержки не заявляется. VPS/Telegram/paid/
Google/briefings/deployment0. Следующий шаг — подготовка exact выпуска после
нового ограниченного разрешения, установка согласуется по готовому пакету.
[Причина, проверки и продолжение](../handoff/JARVIS_RESUME_CONTENTION_2026-12-08.md).

8 декабря — **PR152: fresh owner voice/text/read-only replay PASS**.
Новый voice131179669: точная расшифровка/9декабря/один completion/DONE/полный SENT,
ответ виден в Telegram Web. Intake→SENT51.997s, queue→SENT16.045s; скорость ещё
недостаточна. ASR0.410s; существенны ожидание/audit/admission, inclusive не складывать.
Strict audit/ledger/personal/старые UNCERTAIN baseline PASS/counts_delta0, независимый
replay1/0provider/update/delivery/audit. Те же5 runtime/primaryDB, все37 архивов
unchanged, OPEN159/ready/IDLE. Новый encrypted accepted checkpoint PC verified,
старый PENDING сохранён. Paid/Google/briefings0, новых deployment/restarts/deletions0.
Общий этап3 частичный; следующий bounded local priority — resume BUSY и latency.
[Живой результат, времена и продолжение](../handoff/JARVIS_PR152_VOICE_ACCEPTED_2026-12-08.md).

8 декабря — **PR152/source d9901b9 УСТАНОВЛЕН, оба VERIFIED**.
Новое окно04:07:17–05:07:17UTC; ровно4 copies/38985819B удалены, PC originals
и остальные34 сохранены+3 fresh backups, итог37/quota512МиБ unchanged.
Pre/post full isolated restore/PC custody и encrypted installed checkpoint PASS.
Один apply exit1, exacttarget уже работал; один stock reconcile, без ручных journal
правок. Два resume отказа из-за BUSY heartbeat доказаны; временная120s voice pause
и настоящая owner confirmation дали OPEN159, тот же worker автоматически восстановлен.
Постоянного кодового fix этого конфликта ещё нет. Text SENT21.198s/9.548s послеintake,
voice PENDING — нового sample нет. Личные данные/старые UNCERTAIN сохранены.
Paid/Google/briefings/merge0; общий этап3 частичный.
[Установка, диагностика, проверки и продолжение](../handoff/JARVIS_PR152_INSTALLED_2026-12-08.md).

8 декабря — **Установка PR152 остановлена: stock proposal изменился с3 на4 файла**.
Свежий расчёт резерва больше на4685B, разрешение на три не расширялось.
Удалено0/apply0; PR151/обаVERIFIED/те же5контейнеров/все38архивов сохранены.
Все4 PC originals/AEAD/full isolated restores проверены (сохранённые3+новый1).
Candidate/source/CI прежние, capacity snapshot пакета на3 устарел.
[Четыре exact файла, доказательства и продолжение](../handoff/JARVIS_PR152_INSTALL_BLOCKED_2026-12-08.md).

8 декабря — **PR152: exact выпуск и защищённый PC package проверены; не установлен**.
Source d9901b9 / candidate e554a025 / preparation a351daf5; CI273 повторно SUCCESS.
Новые app/speech образы и 13 module pins, штатные prepare/inspect PASS.
На сервере прежний PR151, оба VERIFIED, те же пять контейнеров/primary DB,
noOOM/restart0, audit/ledger PASS, OPEN156, ready/IDLE. Все38 архивов/latest и
квота512МиБ сохранены. Условие установки — отдельное разрешение на три exact
старые server copies (28891695B); PC originals/AEAD/3 full isolated restores PASS.
Encrypted review package независимо PC verified, install_readyFalse; удалено0,
apply0, paid/Google/Telegram tests/briefings0. Личные записи и старые UNCERTAIN
не менялись, новая причина/устранение недоставки не доказаны. Этап3 частичный.
[Пакет, три exact файла и проверяемый план установки](../handoff/JARVIS_PR152_PREPARATION_2026-12-08.md).

7 декабря — **Draft PR152/d9901b9: категории ошибок отправки, не установлен**.
Безопасные метаданные включены в существующий HMAC audit, с различением
HTTP/receipt/guard/database и этапов до/после HTTP. Тексты исключений/SQL/
параметры/URL/секреты не сохраняются; UNCERTAIN не повторяется. Final local
regression: 153 passed / 1 warning; host pure 32 passed отдельно. CI273 SUCCESS:
3739 passed / 1 skipped / 1 warning, infra1014/speech44 и все gates PASS.
Новых live samples/замеров нет: PR151 text PASS, две доставки voice UNCERTAIN
остаются неуспешной приёмкой. Причина не доказана. Новая серверная подготовка
требует нового конкретного разрешения; старое окно не продлевалось.
[Код, проверки и критерии дальнейшей приёмки](../handoff/JARVIS_TELEGRAM_SEND_FAILURE_DIAGNOSTICS_2026-12-07.md).

7 декабря — **PR151/source6c5853d УСТАНОВЛЕН, обе VERIFIED**.
Новое exact окно15:55:55–16:55:55UTC; только5 согласованных копий сняты43755129B,
PC originals сохранены/fresh decrypt+5 full restores PASS. Прочие35 сохранены+3новых,
всего38/quota512МиБ unchanged; fresh pre/post restore+PC custody PASS.
Apply1/exit1, exacttarget уже работал; один stock reconcile, runtime/binding unchanged,
initial cause UNPROVEN. Primary DB прежняя, все5running/noOOM/restart0,11pins PASS.
Ранний health failure из-за ещё работающего disposable restore сохранён;
после его завершения тот же guard PASS. Text PASS, fresh voice FAILED: 2 UNCERTAIN deliveries.
Paid/Google/briefings0; этап3 частичный.
[Установка, копии, реальные проверки и продолжение](../handoff/JARVIS_PR151_INSTALLED_2026-12-07.md).

7 декабря — PR151 подготовлен к установке: exact images/pins/stock candidate и
защищённый пакет на ПК проверены. Установка ожидает отдельного разрешения на
5 конкретных старых дубликатов и exact выпуск; все5 full isolated restores PASS,
на сервере по-прежнему рабочий PR150. Новый live speedup не измерен, этап3 частичный.
[Готовый пакет и конкретный план](../handoff/JARVIS_PR151_PREPARATION_2026-12-07.md).

7декабря PR151/source6c5853d: для нового local list/deadline text intake/render/
outbox теперь один fully audited Control transaction (3full scans→1). Свежие
scoped EXISTS hints убирают2пустых recovery admissions; каждый poll snapshot
всё равно проверяет всю историю. Positive hint не authority; negative-hint race
не теряет intake и не уходит в long poll. Meeting history, mutations, старый
RECEIVED recovery и остальные reads сохраняют обычный путь. Store.check_audit,
sender/UNCERTAIN/source/epoch/lease/fencing unchanged. New17pure/16PG cases PASS,
CI2713696passed/1skip/1warning плюс отдельные infra/speech/container gates PASS.
**Не установлен; новый live speedup не измерен.** Paid/Google/briefings/VPS0.
[Точный scope, pins, проверки и дальнейшая подготовка](../handoff/JARVIS_LOCAL_READ_ADMISSION_2026-12-07.md).

7Dec PR150 freshvoice/text/replay PASS. Сопоставление по audit/delivery показало:
новый voice server intake→SENT32.684s/ack16.357s/queue→SENT16.332s, Telegram45s;
обычный text послеbacklog20.439s послеintake/31s поTelegram; recoverytext22.672s/
62s соответственно. Первое заявление «6s text» ошибочно относилось к старому
voice-ответу; исправлено. Старый ожидавший pausevoice841.401s не speed sample.
Worker3full audits6.869s/admission3.355s/ASR0.184s/download0.527s/propose4.976s,
root12.204s. Replycycle8audit19.378s/admission13.364s/collect9.537s/2sends0.638s,
root43.565s включает intake/ack/фон послеSENT. Nested/inclusive, не складывать.
PR149 servervoice46.335s vs32.684s теперь — два образца, неSLA/статистика. Следующий
приоритет pre-intake polling/full audit/admission; ASR model не менять по sample.
Filter102cycles/28failedflags и208/46пересекаются, не суммировать; failedcycle не
означает failedrequest, причины всехflags не классифицированы. Строгий final PASS
и2readiness failures сохранены раздельно, позднее targetedfreshready PASS. Paid/
Google/briefings0; код/guards/CI unchanged. Тяжёлые probes после проверки остановлены.
[Сопоставление UI/серверных времён и проверяемые границы](../handoff/JARVIS_PR150_VOICE_ACCEPTED_2026-12-07.md).

7Dec11:47MSK: exact PR150/18f8380 установлен/обаVERIFIED. Profiler и полные
audit guards сохранены, module pins PASS. Живых sample после установки пока нет:
normalhalt152/voicePAUSED требует настоящей owner/resume confirmation, затем
новый text+directvoice. После userEsc ComputerUse0. Ускорение PR150, full SENT/
queue→SENT/ASR и DONE replay PENDING; прошлые46.335s voice и17.954s text относятся
кPR149. Не объявлять paused/idle cycles замером ответа. Read-only helper фильтрует
не более200строк на сервис, rawlogs/личныйтекст/credentials не возвращает; intervals
nested/inclusive, их не складывать. Paid/Google/briefings0.
[Установка и точное продолжение живой проверки](../handoff/JARVIS_PR150_INSTALLED_2026-12-07.md).

PR150/source18f8380: итоговый CI269SUCCESS/3663passed/1skipped/2warnings,
включая9new real PG cases. Объединение транзакций ниже проверено с настоящими
Control locks, исторической порчей и revocation; НЕ УСТАНОВЛЕНО. Сам profiler,
Store.check_audit и транспортные guards не менялись. Новый живой замер впереди.
[Итоговый CI и границы](../handoff/JARVIS_ATOMIC_VOICE_PUBLICATION_2026-12-07.md).

Локальная доработка7декабря объединяет source/profile проверки worker с полностью
проверенной транзакцией публикации, а local voice render/finish — с полностью
проверенной транзакцией collector. Worker full scans4→3, local answer2→1;
историческая tamper detection и отдельные Calendar before/after HTTP проверки
сохранены. Это не TTL cache; реальное ускорение пока не измерено/не установлено.
[Изменение, границы и проверки](../handoff/JARVIS_ATOMIC_VOICE_PUBLICATION_2026-12-07.md).

7декабря fresh owner voice PR149 acceptance/replay PASS. Ack13.406s/full46.335s,
queue→sent20.540s; дата8декабря верна, новых записей нет. В точно сопоставленном
workcycle ASR0.369s/download0.460s,4audit checks9.036s/admission5.954s; root17.187s.
Replypollcycle:5audit checks11.422s/admission11.283s/send0.408s, root31.408s
включает фон послеSENT. Интервалы вложенные; не складывать и не объявлять root
временем ответа. Один образец показывает значимые расходы audit/admission,
не доказывает ускорение/SLA/причину каждого исключения. Модель не менялась.
[Измерения, midnight-aware probe, replay и сохранность](../handoff/JARVIS_PR149_VOICE_ACCEPTED_2026-12-07.md).

6декабря PR149/source3fb1d69 установлен по отдельному часовому разрешению.
Text acceptance PASS: intake→observed SENT17.954s, правильная дата7декабря,
без новой записи. В соответствующем pollcycle6полных audit checks17.361s,
11admission calls6.267s и send0.309s. Цикл33.395s включает фон после SENT;
это inclusive durations, их не складывать и не считать полной задержкой ответа.
Fresh voice/ASR измерение ещё PENDING; ускорение не доказано. Данные не дают
разрешения ослаблять audit или повторять deployment.
[Живые измерения, ограничения и точный checkpoint](../handoff/JARVIS_PR149_INSTALLED_2026-12-06.md).

После живой проверки PR148 полный ответ на короткую voice занял44.180секунды,
из них22.416секунды после durable read queue. Эти данные не разделяют ASR,
ожидание admission, проверку audit, построение ответа и сетевую отправку.
Причина задержки пока не установлена. Новый код добавляет измерение существующих
участков; он сам по себе не ускоряет ответ и не меняет модель.

## Формат и границы

В существующий logger `command_center.latency` выводится одна JSON-строка уровня
WARNING после каждого poll/voice cycle продолжительностью не менее1секунды.
Быстрые циклы и отдельные вызовы audit вне такого цикла не создают строки.
Новых сервисов, таблиц, audit events, HTTP endpoints, ключей или grants нет.

Поля: `kind=assistant_slow_cycle`, `schema_version=1`, фиксированное `operation`,
целое `elapsed_ms`, `failed` и `stages`. `failed` означает исключение, вышедшее
из цикла; штатно обработанный decoder failure с результатом FAILED остаётся
успешным возвратом функции, а не исключением. Причины ошибок не записываются.

| Участок | Что измеряется |
| --- | --- |
| telegram.poll | Весь существующий poll_once |
| voice.process | Весь существующий process_one, включая leadership |
| db.admission | Получение подключения и глобальной Control admission lock |
| db.audit | Вся исходная проверка каждого исторического звена журнала |
| telegram.get_updates | Bot API getUpdates, включая намеренное long poll |
| telegram.update | Обработка входящего update, включая его проверки БД |
| telegram.send | Существующий sendMessage/send_document, включая транспортные guards |
| voice.collect | Обработка durable voice read, включая DB/render/Calendar read при наличии |
| telegram.background | Исходный сбор результатов и напоминаний |
| voice.download | Загрузка и проверка аудио штатным downloader |
| voice.asr | Вызов существующего offline decoder |
| voice.propose | Сохранение проверенной расшифровки и маршрутизация |

`stages` агрегирует количество вызовов и длительность каждого фиксированного
названия внутри одного цикла. Это **вложенные inclusive интервалы**: db.audit
входит в telegram.update/voice.collect/voice.propose, поэтому складывать все
строки и вычитать сумму из elapsed_ms нельзя. Отдельно видны повторяемость audit
и его суммарная стоимость. Время между циклами и durable queue wait здесь не
измеряется; их надо сопоставлять с существующими intake/queue/delivery timestamps.
Намеренный long poll не является доказательством задержки готового ответа.

Названия выбираются из12констант, число строк stages ограничено этим набором;
счётчики насыщаются на1000000, stage duration на24часах. Аргументы, результаты,
exception text/traceback, сообщения, транскрипты, filenames, user/chat/request IDs,
credentials и Calendar payloads не читаются и не включаются в diagnostic report.
Нет постоянного кэша, накопления между циклами или нового файла хранения.
Существующая политика доступа и хранения service logs остаётся обязательной.

Diagnostic logger failure не меняет исходный return/exception и не повторяет
send/commit. Все полные audit проверки, source/epoch/lease/fencing/owner guards,
общий delivery budget20, UNCERTAIN и порядок controls перед sends сохранены.
Никакие полномочия не выводятся из измерений или логов.

## Проверки и применение

`tests/test_latency.py` проверяет redaction/schema, short-cycle suppression,
исключения/неисправный logger, nested aggregation/context cleanup и прежнее
обнаружение исторической порчи audit на разных позициях. Это локальные синтетические
проверки, не замер production. `tests/test_latency_pg.py` проверяет реальный
PostgreSQL с mock audio/decoder: исходный PROPOSED/FAILED, все ожидаемые измерения,
однократную загрузку и IDLE при следующем обходе.

До установки6декабря эти строки на VPS отсутствовали. Для голосовой приёмки
нужны свежая прямая owner voice и ограниченное read-only чтение только этих JSON,
сверка stage durations с существующими durable timestamps и проверка отсутствия
дублей/изменения данных. Сначала измерить, затем выбирать ограниченное исправление.
VPS, paid AI, Google writes, briefing activation и новая установка этим документом
не разрешаются; прежнее окно5декабря истекло.
