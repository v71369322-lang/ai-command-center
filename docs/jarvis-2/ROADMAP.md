# Jarvis 2.0 — единый маршрут к ежедневному использованию

9 декабря — **План отменён владельцем: проект закрывается полностью.**
Jarvis и его автозапуск остановлены. Backups/isolated restore/PC custody проверены.
Окончательное удаление оригиналов и архивирование GitHub ещё ожидают подтверждения.
Ни PR153, ни дальнейшие этапы не выполнять без нового явного решения о возвращении
к проекту. История ниже сохраняется как архив решений, а не активный маршрут.
[Состояние закрытия и точный план очистки](../handoff/PROJECT_CLOSURE_2026-12-09.md).

8 декабря — **PR153: выпуск подготовлен; установка ожидает отдельного решения**.
Source62b3dc2/candidateb11b07f5/preparation71c913ed, CI274 SUCCESS; exact images/
14 module pins/prepare/inspect/encrypted PC package PASS. На сервере PR152,
оба VERIFIED/те же5 runtime, audit/ledger/личные записи и37 архивов сохранены.
Для места stock предлагает3 старые copies/32264087B; originals/AEAD/3 full isolated
restores проверены. Удалено0/apply0/paid/Google/Telegram tests/briefings0.
Общий этап3 частичный. Далее отдельное решение о precise retention/установке
и live owner resume при работающем voice worker; ускорение не доказано.
[Пакет, границы и следующий шаг](../handoff/JARVIS_PR153_PREPARATION_2026-12-08.md).

8 декабря — **PR153/source62b3dc2: CI274 SUCCESS, НЕ УСТАНОВЛЕН**.
Исправлен конфликт owner resume после admission timeout голосового worker.
Настоящая занятость, полномочия и audit остаются барьерами. Основной CI3742
passed/1 skipped/2 warnings; отдельно infra1014/speech44. Существующий длинный
voice→задачи/идеи/напоминания путь проверяется synthetic регрессиями с реальным PG,
без повторной реализации Inbox. Local PG/container NOT RUN: Docker daemon OFF.
Общий этап3 частичный; live PR153 ещё не проверен. Далее отдельная подготовка
точного выпуска с новым ограниченным разрешением, затем решение об установке.
Сервер/paid/Google/брифинги этим локальным этапом не активируются.
[Результат и границы](../handoff/JARVIS_RESUME_CONTENTION_2026-12-08.md).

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

7 декабря — **Draft PR152/d9901b9, не установлен; этап 3 остаётся частичным**.
Ближайший blocker — надёжная доставка полного голосового ответа: на PR151
два вопроса распознаны правильно, но ответы UNCERTAIN. Добавлена безопасная
диагностика причины в существующий audit без новых сервисов, прав и повторов.
Local regression 153 passed / 1 warning; итоговый CI273 SUCCESS:
3739 passed / 1 skipped / 1 warning, infra1014/speech44 отдельно. Сервер,
Google, платный AI и брифинги в этом этапе не затрагивались. Следующее —
проверяемый пакет выпуска по новому конкретному разрешению, затем отдельное
решение об установке и живой проверке. После надёжной доставки возвращаемся
к памяти/Decision Log, нагрузке и управляемой проактивности, не к AI-разработчику.
[Handoff и реальные ограничения](../handoff/JARVIS_TELEGRAM_SEND_FAILURE_DIAGNOSTICS_2026-12-07.md).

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

7декабря — **PR151: локальные вопросы и polling, CI SUCCESS, не установлен**.
Меньше повторных Control admissions/full audit scans для local list/deadline
text и пустых recovery очередей, без cache/ослабления истории или новых прав.
Meeting/mixed/mutations/recovery сохраняют прежние handlers. New17pure/16PG
cases PASS; CI2713696passed/1skip/1warning, container/restore/watchdog/Ubuntu PASS.
Local2executor failures безDocker сохранены отдельно; полный CI с prerequisites
прошёл. Реальная новая скорость ещё не измерена. Общий этап3 остаётся частичным;
это ограниченная доработка надёжности/скорости, не закрытие памяти, нагрузок и
проактивности. Далее exact release preparation и свежий замер по новому scope.
VPS/install/merge/paid/Google/briefings0.
[Код, проверки, границы и продолжение](../handoff/JARVIS_LOCAL_READ_ADMISSION_2026-12-07.md).

7декабря — **PR150 normalresume/text/свежийvoice/replay проверены**.
Встроенный Telegram работает, ownerconfirmation далаOPEN153 без платных прав.
Голосовой вопрос о задачах на завтра получает ответ без сохранения/picker;
данные и настройки сохранены. User-visiblevoice45s/обычныйtext31s, server32.684s/
20.439s соответственно. Recovery/backlogtext62s; ошибочное раннее6s исправлено.
ASR0.184s, далее приоритет pre-intake polling/audit/admission без ослабления
Control/истории/полномочий. Реальные ответы/replay PASS, это не обещание быстрогоSLA
и не закрытие всего этапа3. Paid/Google/briefings0, новых deployment/cleanup0.
[Живые сценарии, ограничения и точное продолжение](../handoff/JARVIS_PR150_VOICE_ACCEPTED_2026-12-07.md).

7декабря — **PR150 установлен, приёмка скорости ещё ожидается**.
Exact18f8380/обаVERIFIED, pre/post restore/PCcustody PASS, только4согласованные
копии сняты/остальные37сохранены+3новых. После stock install normalhalt152:
Telegramready/voicePAUSED. Ownerresume/fresh confirmation и новый text+directvoice
запрошены; после userEsc ComputerUse0. Нельзя считать голос готовым или объявлять
ускорение по старым46.335s PR149. Личные данные неизменны, paid/Google/briefings0.
Этап3 остаётся частичным. Ближайшее — живой вопрос/replay без новой установки,
затем ограниченная доработка по фактическим timings; дальнейшие память/нагрузка/
проактивность не заменяются очередным deployment.
[Установка, текущий blocker и сохранённый маршрут](../handoff/JARVIS_PR150_INSTALLED_2026-12-07.md).

7декабря — **PR150 подготовлен и защищённый PC package проверен; не установлен**.
Рабочий PR149 сохранён. Единственный install blocker — backup capacity:
четыре старых exact duplicate archives уже protectedPC/decrypt/full isolated
restore PASS; на сервере все41сохранены. Подготовлены source/images/candidate/
preparation pins и условный план одного нового exact install scope. Paid/Google/
briefings0. Скорость новой версии ещё не измерена, этап3 остаётся частичным.
[Пакет, четыре файла и следующее согласование](../handoff/JARVIS_PR150_PREPARATION_2026-12-07.md).

7декабря — **PR150: сокращение повторной работы voice, CI SUCCESS, не установлен**.
Worker audit scans4→3/local answer2→1 через объединение проверок и записи под
одним Control lock; полного audit cache и расширения прав нет. Реальные PG
lock/tamper/revocation cases PASS, полный CI3663passed/1skip/2warnings.
Скорость на VPS не измерена; последний подтверждённый live PR149 остаётся прежним.
Далее ограниченный выпуск exact PR150 и свежий замер по отдельному scope.
Paid/Google/briefings0, общий этап3 частичный.
[Готовый код, проверки и следующий этап](../handoff/JARVIS_ATOMIC_VOICE_PUBLICATION_2026-12-07.md).

7декабря — **PR149 свежий голос/replay PASS, скорость ещё требует исправления**.
Вопрос о задачах на завтра правильно отвечает на8декабря без новой задачи/picker.
Полный ответ46.335s, сам ASR0.369s/download0.460s; существенны повторные полные
audit checks и admission wait. Следующая ограниченная разработка — этот путь,
с сохранением tamper detection/полномочий/UNCERTAIN. Новая установка для приёмки
не понадобилась. Всё личное/41архив/runtime unchanged, paid/Google/briefings0.
Этап3 по-прежнему частичный; память/нагрузка/проактивность впереди.
[Закрытая голосовая проверка и дальнейший приоритет](../handoff/JARVIS_PR149_VOICE_ACCEPTED_2026-12-07.md).

6 декабря18:28МСК — **PR149 установлен; текст PASS, голосовой замер ожидается**.
Оба VERIFIED, pre/post restore/PC custody PASS; только5согласованных серверных
дубликатов сняты, оригиналы на ПК, прочие38сохранены+3новых. Ответ на завтра
правильно показывает7декабря, без новой задачи,17.954s после приёма сервером.
Профилирование выявило существенную стоимость полных audit checks/admission;
ускорение и стоимость ASR пока не доказаны. Ближайшее — свежая owner voice и
read-only DONE replay, без нового deployment. Paid/Google/briefings0; этап3
по-прежнему частичный, дальнейшее развитие памяти/нагрузки/проактивности впереди.
[Установленная версия, timings и оставшаяся проверка](../handoff/JARVIS_PR149_INSTALLED_2026-12-06.md).

6 декабря — **PR149 подготовлен и защищённый PC package проверен; НЕ УСТАНОВЛЕН**.
Рабочий PR148 сохранён. Единственный install blocker — backup capacity:
5старых exact duplicate archives уже скопированы/decrypt/full isolated restores
PASS; на сервере все43сохранены. Нужен отдельный grant5unlinks+exactinstall+
свежая voice acceptance. Paid/Google/briefings0. Скорость не измерена новым кодом,
этап3 по-прежнему частичный.
[Подготовленный кандидат и конкретное продолжение](../handoff/JARVIS_PR149_PREPARATION_2026-12-06.md).

6 декабря — **PR149: диагностика задержек, CI SUCCESS, НЕ УСТАНОВЛЕНО**.
3652passed/1skipped/1warning,18new cases included. Измеряются существующие этапы
без личных данных/секретов; source/authority/audit guards сохранены. Speech
filelock security pin обновлён, известные vulnerabilities0. Причина44s пока
не установлена; живого ускорения не заявляем. Следующий ограниченный этап —
новая серверная подготовка и exact approval для установки/измерения.
Общий этап3 частичный; VPS/paid/Google/briefings0.
[Итоговая проверка и продолжение](../handoff/JARVIS_LATENCY_PROFILING_2026-12-06.md).

5 декабря22:30МСК — **PR148 установлен; fresh voice question/replay PASS**.
Правильные распознавание и дата2026-12-06, нет новой записи/save/picker.
Ack13.978s/full44.180s/queue→sent22.416s: один sample, ускорение не доказано,
задержка требует отдельного профилирования. Личные данные не изменены,
paid/Google/briefings0, службы без рестартов/OOM, оба VERIFIED, encrypted recovery
PC-verified. Функциональная приёмка этого вопроса закрыта; весь этап3 частичный.
[Принятый выпуск и точный следующий шаг](../handoff/JARVIS_VOICE_LATENCY_ACCEPTED_2026-12-05.md).

5 декабря22:20МСК — **PR148 установлен, текст проверен, свежий голос ожидается**.
Дата в реальном ответе на завтра исправлена:2026-12-06; ответ13.975сек после
приёма сервером, без save/picker/новой записи. Оба журнала VERIFIED после одного
штатного reconcile, повтора apply нет. Backup/isolated restore/PC custody и
installed checkpoint PASS. Все40прежних архивов сохранены+3новых, install delete0.
Приём открыт147, paid/Google/briefings0. Voice queue/completion/replay новой версии
не выдавать за проверенные без свежей owner voice. Общий этап3 остаётся частичным.
[Установка и точное продолжение](../handoff/JARVIS_VOICE_LATENCY_INSTALLED_2026-12-05.md).

5 декабря20:30МСК — **PR148 подготовлен, НЕ УСТАНОВЛЕН**. По новому точному
разрешению сняты только4серверных дубликата26.89МиБ, их проверенные оригиналы
сохранены на ПК. Прочие40архивов/latest/квота и рабочий PR147 не изменены.
Fresh capacity READY, финальный encrypted пакет независимо проверен на ПК.
Далее — отдельное разрешение установки exact PR148/ad91ec0 и проверки Telegram.
Платные AI/Google/брифинги не включались. Общий этап3 остаётся частичным.
[Готовый выпуск и проверяемые границы](../handoff/JARVIS_VOICE_LATENCY_PREPARED_2026-12-05.md).

5 декабря — **PR148 staged/inspect и защищённая PC копия PASS, НЕ УСТАНОВЛЕНО**.
Установку блокирует quota:38.44МиБ свободно,63.99МиБ нужно по свежему forecast.
4предложенных старых архива скопированы на ПК, все4полных изолированных audit
restore PASS. На сервере сохранены44архива и прежний PR147, все службы проверены.
Нужно отдельное точное разрешение убрать только4серверных дубликата26.89МиБ и
завершить подготовку; установку/paid/Google/брифинги это не разрешает. Этап3 частичный.
[Готовый кандидат и единственный блокер](../handoff/JARVIS_VOICE_LATENCY_STAGED_2026-12-05.md).

5 декабря — **PR148/ad91ec0: CI SUCCESS, НЕ УСТАНОВЛЕНО**. Исправлена дата в
заголовке списка на завтра и ожидание готового голосового ответа перед фоновыми
проверками. CI47534015439: 3634passed/1skipped/2warnings, все22новых случая
включены, в том числе8PG; отдельные infra1014/speech44/local91 не складываются.
Текущий source и merge-ref сверены, деревья совпадают. Первый failed CI сохранён
в отчёте;2ошибки подготовки тестов исправлены без расширения прав. Новых внешних
действий, установки и платных вызовов нет. ASR не менялся, реальная скорость новой
версии пока не измерена. Общий этап3 остаётся частичным.
[Изменения, границы и проверки](../handoff/JARVIS_VOICE_REPLY_LATENCY_2026-12-05.md).

5 декабря17:36МСК: **PR147/60f6d44 — fresh owner VOICE acceptance PASS**.
Direct voice №131179633 correctly transcribed, one queued/completed answered/SENT,
no save/project picker/no personal record. Ack15.753s/full reply43.414s, one short
sample, not SLA/general ASR quality. All personal/preferences/old UNCERTAIN
fingerprints unchanged; readonly DONE replay in independent process0new updates/
deliveries/audits/provider calls, no live service restart. First concurrent probe
failed fingerprint guard, cause unproven; no baseline/data repair, final strict
probe PASS. Both journals VERIFIED/same5ID/images/start/primaryDB/noOOM/restart0/
OPEN144/audit+ledgerPASS/4/0/0, all44archives unchanged/free40311445B.
Full encrypted installed-recovery PC copy independently verified, voice_completeTrue;
earlier pending checkpoint preserved. No new apply/reconcile/DB backup/deletion/
Google/paid/briefings. Heading-date defect remains; next local scope date+latency
repair, new server version needs exact permission. Whole Stage3 partial.
[Закрытая голосовая проверка и оставшиеся доработки](../handoff/JARVIS_VOICE_QUESTIONS_ACCEPTED_2026-12-05.md).

5 декабря17:21МСК: **PR147/60f6d44 УСТАНОВЛЕН, voice acceptance PENDING**.
Новое install window13:52:09–14:52:09UTC, один apply exit1/RuntimeError при
работающем exact target; первый reconcile failed strict heartbeat, standalone
unchanged strict check PASS, второй stock reconcile с genuine fresh PAUSED beat
PASS/оба VERIFIED/runtime unchanged/no apply retry. Initial cause unproven.
Та же primaryDB,5pinned services/noOOM/restart0, audit+ledgerPASS/OPEN144/4/0/0,
fresh Telegramready/voiceIDLE. Pre/post full isolated restores+PC decrypt PASS;
все41old archives сохранены+3new, quota512MiB/free40311445B unchanged.
Encrypted installed runtime checkpoint independently verified, voice_completeFalse.
Real owner Web text question SENT16.071s/no save/project picker/no personal record;
все personal data/preferences/old UNCERTAIN fingerprints unchanged.2forwards
отклонены owner-message guard, свежая голосовая владельца ещё ожидается: voice
queue/completion/replay NOT RUN. Не выдавать text/CI за voice live PASS.
Known defect: tomorrow heading показывает today; фильтр today+1 проверен fixture.
Header repair не установлен. Paid/Google/briefings0, whole Stage3 partial.
[Установленное состояние, ограничения и точное продолжение](../handoff/JARVIS_VOICE_QUESTIONS_INSTALLED_2026-12-05.md).

5 декабря09:16МСК: **PR147/60f6d44 ПОДГОТОВЛЕН, НЕ УСТАНОВЛЕН**. Новое
точное часовое разрешение06:08:14–07:08:14UTC: два full stock rootless/networkless
audit restore PASS, только2согласованных серверных дубликата удалены, оригинальные
байты на private PC. Освобождено13678151B; прочие41архив/latest без изменений.
Quota512MiB unchanged/free72458478B, fresh3copy forecast65752682B READY.
Exact images+stock prepare/inspect PASS, candidate55364644/preparation12cc6586;
encrypted PC пакет независимо decrypted/pins/model/Calendar profiles+keys verified.
Live PR146 оба VERIFIED/те же5ID/images/start/noOOM/restart0/primaryDB, audit+ledger
PASS/OPEN141/4/0/0, fresh Telegramready/voiceIDLE. CI47426231357 SUCCESS
повторно сверён с exact head/merge. Apply/Google/Telegram tests/paid/briefings0.
Whole Stage3 partial; дальше только отдельно разрешённая установка/acceptance.
[Готовый пакет, retention proof и следующий ограниченный этап](../handoff/JARVIS_VOICE_QUESTIONS_RELEASE_PREPARED_2026-12-05.md).

5 декабря09:04МСК: после включения PC fresh read-only сверка PASS, live PR146/
оба VERIFIED/те же5контейнеров/noOOM/restart0, Telegramready/voiceIDLE,
audit+ledgerPASS; все43архива сохранены. База выросла: один ранее предложенный
дубликат теперь недостаточен на118205B. Stock предлагает ровно2старых файла
13678151B; обе PC копии независимо decrypted/header/dumpSHA verified, полный
restore НЕ ЗАПУСКАЛСЯ. Старое часовое окно не продлевалось; новое точное
двухфайловое действие требует подтверждения. Build/prepare/apply/delete0,
PR147 НЕ УСТАНОВЛЕН, CI47426231357 SUCCESS повторно подтверждён.
[Обновлённый объём, проверка и восстановление](../handoff/JARVIS_VOICE_QUESTIONS_RESUMED_2026-12-05.md).

5декабря00:40МСК: PR147 не установлен, подготовка остановлена **до build**:
для3резервных копий не хватает5.54MiB. Серверный PR146 работает; все43архива
сохранены. Подготовлена проверенная PC копия одного старого6.51MiB дубликата
и точный план его снятия с VPS/восстановления. Ничего не удалено/лимит не увеличен.
Следующий шаг требует отдельного подтверждения только этого capacity repair,
затем продолжение подготовки PR147; установка остаётся отдельной операцией.
[Точный blocker и решение](../handoff/JARVIS_VOICE_QUESTIONS_CAPACITY_BLOCKED_2026-12-05.md).

5 декабря: по реальному скриншоту приоритет — голосовые вопросы о задачах,
которые ошибочно сохранялись как новые запросы. Исправление подготовлено локально:
поддерживаемые вопросы отвечаются без кнопки сохранения; изменения требуют
прежней проверки. Это маршрутизация finite reads, не общий AI/NLP или улучшениеASR.
PR147/source60f6d44, CI3612passed/1skipped/1warning, все46новых cases прошли.
НЕ УСТАНОВЛЕНО, этап3 частичный. Следующий шаг — отдельно разрешённая свежая
сверка VPS и backup capacity, не автоматический apply/cleanup/quota increase.
[Текущая доработка](../handoff/JARVIS_VOICE_READ_QUESTIONS_2026-12-05.md).

4 декабря13:49МСК: **PR146 установлен**. Предложения дня/недели в явном окне
проверены в реальном Telegram и независимым чтением основного Calendar.
Три тестовые задачи архивированы, рабочие данные сохранены. Оба журнала VERIFIED
после одного штатного reconcile без повторного apply; резервные копии и recovery
проверены, все43архива сохранены. Google writes/paid/брифинги0.
[Установленный результат и ограничения](../handoff/JARVIS_DAY_PLANNING_INSTALLED_2026-12-04.md).

**Этап3 остаётся частичным.** Ближайшая локальная доработка — задержка очереди
серии сообщений и понятная справка нового плана. Затем управляемая проактивность;
семантическая память, развитие/наставники и бизнес-интеграции не объявлены готовыми.
Новый release потребует свежей проверки backup capacity: осталось58780327B,
очистка/увеличение512MiB quota не разрешены. Статусы подготовки ниже исторические.

4 декабря13:07МСК: PR146/ac8fc2d **подготовлен, не установлен**. Точный пакет
собран и независимо проверен на PC; прежняя установка Telegram/голоса работает,
все40архивов сохранены, запас backup проверен без изменения512MiB quota.
Следующий шаг — отдельно разрешённая установка этого пакета и реальная Telegram
проверка с чтением Calendar, без новых Google events/платных AI/брифингов.
[Готовый пакет и границы](../handoff/JARVIS_DAY_PLANNING_RELEASE_PREPARED_2026-12-04.md).

4 декабря: следующий пункт этапа3 реализован локально — предложение плана
дня/недели в указанном владельцем интервале по существующему Calendar и оценкам
задач. Частичные данные не выдаются за свободное время; записи не меняются.
PR146/ac8fc2d, CI3566passed/1skipped/2warnings, all38new cases; НЕ УСТАНОВЛЕНО.
Следующий шаг — отдельно разрешённая подготовка exact пакета. Этап3 частичный.
[Текущий ограниченный результат](../handoff/JARVIS_DAY_PLANNING_2026-12-04.md).

## Текущее положение на 3 декабря

PR145/8210f7e **установлен**: восстановление чтения Telegram после точно
определённых transient ошибок с ограниченной частотой, проверкой прав/leadership
и честным degraded status; неопределённые отправки не переотправляются.
Прямо в контейнере проверены SHA кода и включённый assistant-only entrypoint.
Настоящие /help+сохранение/архив1публичной заметки PASS, реальные данные
сохранены. Пять сервисов работают,40архивов сохранены, quota512MiB без изменений,
pre/post restores и защищённый PC recovery проверены. Google/paid/брифинги0.
Сеть production намеренно не нарушалась; outage fault injection доказан в CI,
долгий uptime не обещается. [Проверенный выпуск](../handoff/JARVIS_TELEGRAM_POLL_RECOVERY_INSTALLED_2026-12-03.md).

**Рабочим ядром можно пользоваться. Этап3 остаётся частичным.** Следующий
ограниченный пункт — календарная доступность и планирование дня/недели;
управляемая проактивность далее по отдельному scope. Семантическая память,
обучение/наставники и бизнес-интеграции не объявлены готовыми. Новый этап,
платные вызовы, Google и новая установка не разрешены автоматически.

### История локальной подготовки PR145

Следующая доработка подготовлена локально: PR145/8210f7e, восстановление чтения
Telegram после transient сети/5xx/валидного429 в том же guarded процессе,
ограниченная частота, правдивый degraded status, без повторных uncertain sends.
CI3528passed/1skipped/2warnings; все64новых случая включены. На этом checkpoint
не установлено; последующее отдельное согласие и установленный результат выше.
[Границы и проверка](../handoff/JARVIS_TELEGRAM_POLL_RECOVERY_2026-12-03.md).

### История установленного PR144

PR144/d4445ac установлен и проверен в настоящем Telegram: полный текст памяти
по страницам, ссылки на оригиналы, фильтр проекта, актуальность после переноса
и архива работают. Четыре публичные тестовые заметки архивированы; реальные
данные сохранены. Пять сервисов работают, обе проверки выпуска VERIFIED,
резервные копии до/после и комплект восстановления независимо проверены.
Google/paid/брифинги0, quota512MiB без изменений, все37архивов сохранены.
[Проверенный выпуск](../handoff/JARVIS_MEMORY_PAGES_INSTALLED_2026-12-03.md).

Исторический приоритет перед PR145 — надёжность приёма Telegram при сетевых сбоях;
его установленный результат указан выше. Затем календарная доступность и
управляемая проактивность по отдельному согласованному
scope. Семантическая память, обучение/наставники и бизнес-интеграции не объявлены
готовыми и не запускаются одновременно. Платные вызовы не разрешены этим выпуском.

### История подготовки 2 декабря

2 декабря13:35МСК: Telegram PR143 восстановлен одним согласованным стартом
прежнего процесса после backup/полного изолированного restore/PC проверки.
/help реально ответил, пять сервисов работают; одна старая неопределённая доставка
оставлена без повторной отправки. Сетевая причина не доказана, policy=no сохранена;
долговременное сетевое восстановление остаётся отдельной задачей.
На том checkpoint PR144 был подготовлен и независимо проверен на PC, не установлен.
Последующее отдельное согласие и установленный результат3декабря указаны выше.
Google/paid/брифинги0, quota512MiB неизменна, все34архива сохранены.
[Результат и конкретный следующий шаг](../handoff/JARVIS_MEMORY_PAGES_RELEASE_PREPARED_2026-12-02.md).

Локальная доработка памяти: страницы поиска с полным текстом и ссылками на
исходные записи. Все найденные записи достижимы, длинные не пропускаются;
короткое продолжение привязано к исходному owner search, включая принятую
расшифровку голоса. Draft PR144/d4445ac, CI3464passed/1skipped/1warning;
установлено3декабря после отдельного согласия. [Scope](../handoff/JARVIS_MEMORY_PAGES_2026-12-02.md).
Ниже — установленное ядро30ноября; свежий repair и подготовка указаны выше.

Последняя проверенная установка — **PR143/89ec856**, оба журнала VERIFIED,
приём OPEN132. Явные оценки длительности и сравнение сегодняшних active-задач
с бюджетом времени владельца доступны;20%резерв, неизвестные оценки отмечены.
Сроки и списки сегодня/завтра/просроченные/без срока PR142 сохранены.
Длительность и дата сами не включают напоминания и не меняют Google.
Четыре тестовые задачи архивированы, реальные данные сохранены.
[Проверенный выпуск](../handoff/JARVIS_TASK_EFFORT_INSTALLED_2026-11-30.md).
Этап3 остаётся частичным: календарная доступность, релевантная память,
проактивность и пакетная задержка ещё не завершены.

Направления по явным меткам и все открытые задачи проекта по страницам доступны;
реальные записи сохранены, тестовые архивированы. Автоматической классификации,
структурированных направлений и учёта фактически занятых часов пока нет.
Рабочее ядро этапа2 доступно; базовые функции этапа3 установлены: журнал решений,
приоритеты, обзор дня, вечерняя/недельная сверка, поиск по словам и теперь обзор
нагрузки по проектам/пяти состояниям. Автобрифинги off; просмотр по запросу не
включает расписания. PR139 входит в этот выпуск. Это частичный этап3: количество
дел не является оценкой занятых часов/перегрузки. Явные сроки доступны в PR142,
длительность доступна в PR143, автоматическая доступность ещё не реализована.
Semantic memory/интеллектуальное наставничество и все6этапов
не объявляются завершёнными. Свободное
разбиение речи и подтверждение неоднозначного времени
остаются явными доработками ядра. Библиотека/обучение/наставники и бизнес-чтение
относятся к последующим этапам; не начинать все сразу.

Датированные записи ниже сохраняют историю подготовки; их «НЕ УСТАНОВЛЕН»
не заменяет текущие подтверждённые результаты. При новом выпуске сначала STATUS
и фактическая сверка. Количество PR и исправлений скорости не считается закрытием
нового большого этапа.

## Обзор нагрузки: установлен и проверен в Telegram

Просмотр CRM/маркетинга/финансов/общих по явным меткам и всех открытых задач
по страницам **установлен в PR141 и проверен в Telegram**. Новые33cases входят
в CI3365passed/1skipped/1warning; весь этап3 остаётся частичным.
[Текущий результат и ограничения](../handoff/JARVIS_DEPARTMENTS_INSTALLED_2026-11-30.md).

Ближайший продуктовый результат этапа3 — обзор нагрузки:

- Обычный запрос «Какая у меня нагрузка?» показывает незавершённые дела по
  проектам, активные/отложенные/делегированные/ожидающие/заблокированные отдельно.
- Завершённые и архив исключаются, одна запись учитывается один раз. Приоритеты
  берутся из сохранённых отметок владельца; отсутствие данных явно указано.
- Без оценки длительности и рабочего времени не вычислять занятые часы и не
  объявлять перегрузку доказанной. Срок без даты/времени не придумывать.
- Только просмотр существующих данных через прежнюю авторизацию и audit.
  Без переноса/завершения задач, записи в Calendar, новых расписаний и расходов.
- Завершение этого ограниченного этапа: protocol tests по каждому состоянию,
  отсутствие побочных действий, затем отдельно согласованная live проверка.

Эти критерии реализованы в PR140, прошли exact-source CI и отдельно согласованную
live Telegram acceptance. Тестовые записи архивированы, реальные данные сохранены. [Текущий scope и ограничения](../handoff/JARVIS_WORKLOAD_2026-11-30.md).
Общий этап3 не закрыт: анализ времени/баланса, более полная память и согласованная
проактивность остаются отдельными доработками.

## История подготовки и выпусков

29 November: персональные брифинги подготовлены на существующем расписании и
очереди. НЕ УСТАНОВЛЕНЫ/НЕ ВКЛЮЧЕНЫ; выбор часов ожидается, итоговый CI впереди.
Критические технические оповещения сохранены. Новый таймер/сервис и платный AI
не добавлены. [Текущий этап и ограничения](../handoff/JARVIS_PERSONAL_BRIEFINGS_2026-11-29.md).

29 November15:57UTC: поиск по сохранённой памяти по словам с исходными записями,
фильтром проекта и временем напоминания готов в Draft PR135/source3fe634f.
CI46279644651 SUCCESS:3214passed/1skipped/1warning. НЕ УСТАНОВЛЕН.
Это лексический поиск без платного AI, новых сервисов и выдуманных ответов.
[Текущий результат и ограничения](../handoff/JARVIS_MEMORY_SEARCH_2026-11-29.md).

29 November15:24UTC: вечерняя сверка и недельный обзор по проверенным изменениям
личных задач готовы в Draft PR134/source0b9f619. CI46276247908 SUCCESS:
3184passed/1skipped/1warning. НЕ УСТАНОВЛЕН. Это ограниченный результат этапа3.
Только по запросу, без новых расписаний, расходов и автоматического переноса.
[Изменение и дальнейший маршрут](../handoff/JARVIS_PERIOD_REVIEW_2026-11-29.md).

29 November14:57UTC: следующий ограниченный результат этапа3 — личные приоритеты
и обзор дня поверх существующих задач/Google Calendar — проверен в Draft PR133/
source7497329: CI46274180646 SUCCESS,3164passed/1skipped/1warning. НЕ УСТАНОВЛЕН.
Нет новых сервисов, расходов, расписаний уведомлений или угаданных сроков.
[Текущее изменение и ограничения](../handoff/JARVIS_DAILY_FOCUS_2026-11-29.md).

29November00:08Moscow (28November21:08UTC): по новой установке приоритетов владельца
начат первый ограниченный пункт этапа3 — журнал решений с причинами. Draft PR132/
sourcec94c852 проверен: CI46188242456 SUCCESS,3137passed/1skipped/1warning; НЕ УСТАНОВЛЕН.
Пять поручений из настоящего голоса сохранены Codex через обычный Telegram и
проверены; это помощь оператора, не автоматический свободный разбор установленного
бота. Доработки автоматического разбиения и структурированных сроков остаются
явными ограничениями базы этапа2. Качество ASR больше не единственный блокирующий
пункт для продвижения. [Результат, ограничения и дальнейшая работа](../handoff/JARVIS_DECISION_LOG_2026-11-28.md).

28 November18:24UTC: PR131/source2a86557 INSTALLED and real reminder rescheduling
verified. One original apply exited1 on genuine BUSY vs strict PAUSED heartbeat;
one stock reconcile with bounded actual-PAUSED wait completed both journals
VERIFIED, no apply retry/source patch/heartbeat weakening/runtime restart.
All five intended services running/noOOM/restart_count0; actual owner resume
OPENepoch113, actual4/reserved0/uncertain0. Same source/project preserved, same-time
noop, old-time zero sends, new-time exactly one notification, test completed/
soft-archived. Move8.214s, actual Google agenda14.883s intake-to-SENT/no writes.
Exact four-file rotation22,715,336B complete; protected pre/post PC backups and
full isolated audit restores PASS. Free quota6,572,039B: capacity reconciliation
required before further backups/releases. Paid calls0; no fresh phone ASR claim.
[Exact evidence, timing workaround and recovery](../handoff/JARVIS_REMINDER_INSTALL_2026-11-28.md).

Historical preparation/development checkpoints below retain their dates:

28 November17:56UTC: PR131/source2a86557 SERVER PACKAGE PREPARED, NOT INSTALLED.
Candidateb0380e87/preparation0b483fd2 stock inspected; protected encrypted PC
package and unchanged model/Calendar bindings independently verified. Livebfdef13,
both journals VERIFIED, all five IDs/starts unchanged/running/noOOM. Read-only
DB OPENepoch109/actual4/reserved0/uncertain0; fresh Telegram/voiceIDLE heartbeats.
All19 server archives and73 protected PC copies decrypted/checksummed; four exact
older archives proposed for22,715,336B rotation, all four isolated audit restores
PASS. NONE DELETED; free quota4,601,488B. New exact installation/retention approval
required; no paid calls, stop/restart, Telegram send, Calendar action or new access.
[Exact package, four-file list and live acceptance/recovery plan](../handoff/JARVIS_REMINDER_PREPARED_2026-11-28.md).

Historical local development checkpoint below:

28 November local Stage2: personal reminder rescheduling ready in Draft PR131/
source2a86557, NOT INSTALLED. Final CI46170199998 SUCCESS:3114passed/1skipped/
2warnings; infra1014/speech44 overlap. Ten new PG cases PASS,64 local parser cases
PASS. No VPS/Google/paid calls or live acceptance. Stage2 remains incomplete.
[Scope and final verification](../handoff/JARVIS_REMINDER_RESCHEDULE_2026-11-28.md).

28 November16:18UTC: PR130/sourcebfdef13 INSTALLED, one stock apply exit0,
both journals VERIFIED, no repair/reconcile/restart needed. Actual owner resume
OPENepoch109. Real typed “первое/второе/третье” review6.357s intake→SENT, zero
records before clicks; task/idea saved only by individual owner clicks, repeat
refused, negated third point unsavable. Only public test family soft-archived.
Actual Google agenda read PASS16.336s/no writes; old real voice/raw/correction
preserved, no fresh ASR claim or paid calls. All five services running/noOOM/
restart_count0, voice IDLE. Exact three-file rotation16,486,721B complete, pre/post
protected PC backups and isolated audit restores PASS. Free quota4,601,488B:
fresh capacity reconciliation needed before any further backup/release.
[Installed pins, live acceptance and recovery](../handoff/JARVIS_ENUMERATED_INSTALL_2026-11-28.md).

Historical preparation/development checkpoints below retain their dates:

28 November14:54UTC: PR129/source8239478 INSTALLED, one stock apply exit0,
both journals VERIFIED; no new-target repair/restart or reconcile required.
Predecessor restored once under fresh exact grant before cutover. Actual owner web
resume OPENepoch105; real help6.232s and Google agenda15.270s intake→SENT, one send
each, actual provider read PASS/no writes. Voice IDLE, prior pending raw/correction
preserved, test meeting NOT scheduled, paid calls0. Exact three-file rotation
16,861,697B complete; protected pre/post PC backups and isolated audit restores PASS.
Final all five services running/noOOM/restart_count0; free backup quota8,689,002B.
No permanent-uptime or fresh ASR-quality claim. Stage2 remains incomplete.
[Installed version, live evidence and recovery](../handoff/JARVIS_TELEGRAM_ADMISSION_INSTALL_2026-11-28.md).

Earlier checkpoints below retain their original dates:

28 November12:33UTC: PR128/c837c2e INSTALLED after fresh exact owner approval.
Both journals VERIFIED; actual owner partial Reply creates correct new readback,
raw preserved; unaccepted, test meeting NOT scheduled, paid calls0.
Four approved superseded server backups removed21,679,134B; protected PC copies
retained, fresh pre/post encrypted backups and isolated audit restores PASS.
ONE apply failed, never repeated; stock reconcile succeeded after strict heartbeat
preconditions. Two bounded same-container Telegram starts restored reception.
Maintenance admission-lock timeouts remain a reliability risk requiring a narrow
follow-up fix; current heartbeat fresh/OPENepoch101, permanent stability NOT claimed.
[Installation, live evidence and remaining defect](../handoff/JARVIS_VOICE_FRAGMENT_INSTALL_2026-11-28.md).


Источник — утверждённая владельцем концепция Jarvis2.0 и приоритеты её этапов.
Текущее место: **рабочая база этапа2 установлена; начата ограниченная разработка
этапа3 по обновлённому приоритету владельца**. Полная автоматизация свободной речи
и структурированные сроки задач остаются в доработках; полный этап2 не объявлен
пройденным на основании ручного распределения.
Количество PR не является прогрессом продукта. Каждый отчёт должен называть
общий этап, проверенный пользовательский результат и оставшийся следующий результат.

| Этап | Состояние | Что считается завершением |
| --- | --- | --- |
| 1. Аудит и упрощение | Основной переход выполнен | AI-разработчик выключен, данные и backup сохранены; необратимая очистка остаётся отдельной согласуемой операцией |
| 2. Минимальная рабочая версия | Рабочее ядро установлено; ограничения зафиксированы | Голос/записи/проекты/вложения/Calendar/напоминания проверены; свободное разбиение и структурированные сроки требуют доработки |
| 3. Интеллектуальный помощник | **Частично установлен: решения, приоритеты, обзоры, поиск по словам и inventory нагрузки; автобрифинги выключены** | Остаются более полная управляемая память, анализ нагрузки, согласованная проактивность и конструктивный интеллектуальный стиль |
| 4. Развитие и наставничество | Позже | Цели/привычки, библиотека, прогресс, цитаты, наставники с источниками и образовательные сценарии |
| 5. Бизнес-интеграции | Позже | Ограниченное чтение Capital Lab и двух CRM с источником, периодом и актуальностью; финансовые записи/операции не разрешаются |
| 6. Стратегическая аналитика | После достоверной базы | Обзоры целей/ресурсов/решений и персонализированное наставничество на доступных данных |

## Текущая ближайшая последовательность внутри этапа2

Обновление приоритета29November: первая локальная функция этапа3 готова к выпуску.
Следующий ограниченный результат — личные приоритеты и полезный обзор дня с
переиспользованием расписания/Outbox. Не включать новые регулярные уведомления
автоматически. Нижележащая история этапа2 сохраняет результаты и ограничения;
не возвращаться к повторным просьбам владельцу проверить тот же голос.

1. **Первое ускорение установлено и проверено25 ноября.**
   На3bcf8e4 реальный /help UI→SENT6.02s, Calendar14.09s с работающим voice;
   новая фраза «что у меня завтра в календаре?» распознана правильно.
   Старый Calendar53.31s был с другой очередью, поэтому это не строгий A/B.
   Первая существенная оптимизация подтверждена; постоянную скорость ещё наблюдаем.
2. **Первый голос → распознавание → подтверждение → сохранённый запрос проверен25 ноября.**
   Реальное5s сообщение: расшифровка через10.08s после приёма; подтверждение
   владельца создало NEEDS_PLANNING без задачи/AI/Calendar write. Дальше —
   качество пунктуации, имён, дат, адресов и длинной речи, удобное исправление.
   Один пример не закрывает голосовую приёмку: [критерии](VOICE_QUALITY.md).
   PR116 установлен; второй настоящий voice прошёл Reply-правку, отказ старой
   карточке, однократное сохранение и просмотр правильного текста в Telegram.
   Исходный ASR ошибся — улучшение качества распознавания этим не подтверждается.
3. **Закончить календарь для повседневных поручений.**
   PR119 установлен26 ноября: реальная Telegram-кнопка создала одну встречу
   в основном Calendar; signed readback, Google UI, reminder20min, agenda и
   повтор до/после restart без дублей проверены. Изменение/удаление существующих
   событий не подключено. Широкое понимание фраз, пересечения и полная голосовая
   приёмка остаются ограничениями; точные данные карточки проверяет владелец.
4. **Закрыть задачи/Inbox/проекты/напоминания в одном понятном сценарии.**
   Переиспользовать существующие записи и инструменты; проверить сроки, исправления,
   статусы и напоминания. Отличать сохранённую идею от задачи и завершённого действия.
5. **Общая приёмка минимальной версии.**
   Короткое поручение без обязательных специальных команд, понятное подтверждение,
   сохранность после штатного перезапуска, отсутствие дублей, понятный отказ при
   сбое Google/сети, восстановление из проверенной копии. Отдельно измерить задержку.

После завершения этой последовательности этап2 закрывается пользовательской
приёмкой. До этого не переключаться параллельно на наставников, CRM и стратегические
обзоры. Ранее написанный компонент не переписывать без доказанной необходимости.

## Границы

Платные AI-вызовы по-прежнему выключены. Разработка подключения/конфигурации
сама по себе не разрешает расходы или передачу данных модели. Интеллектуальное
понимание длинных смешанных поручений не выдавать за готовое на основании
распознавания речи или нескольких правил фраз. На модель и конкретные лимиты
понадобится отдельное разрешение перед реальными вызовами.

Новый deployment — точный пакет, актуальные проверки, backup и действующее
разрешение; merge не следует автоматически из разработки. Google write scope,
необратимая очистка и внешние бизнес-доступы — отдельные действия. Исторические
разрешения на другие версии не считать бессрочными.

## 26 November personal planner live checkpoint

PR121 including PR120 installed with exact owner approval. Task/idea separation,
undated deferred plans, explicit project correction/recall, completion, persistence
after the same poller restart, combined existing Google agenda and one actual
11:18Moscow Telegram reminder all verified. Pre/post encrypted backups independently
verified on PC. [Evidence and limits](../handoff/JARVIS_PERSONAL_PLANNER_LIVE_2026-11-26.md).
Next acceptance is a real fresh owner phone voice -> reviewed personal task;
then close the remaining Stage2 attachment/failure/speed checks before Stage3.
No paid AI, recurring reports, new calendar scopes, merge or other projects.

26 November08:30UTC: fresh actual8s owner phone voice -> owner-confirmed personal
task in confectionery with no deadline verified in UI and joined DB evidence.
Proposal10.96s after intake; personal creation0.204s after acceptance. The next
check is remaining Stage2 attachment/failure/speed acceptance, not repeating this
successful path. Broader ASR quality and mixed-message understanding remain open.

## 26 November attachment release live checkpoint

PR123/source0259ce4 including PR122 installed after exact approval. Actual public
Telegram document/photo -> reference + own copy -> project/status -> poller/voice
restart -> trusted byte-integrity read PASS. No OCR/AI content interpretation or
file-resend UI is delivered. Google agenda after restart18s, photo status12s.
Both journals VERIFIED; paid calls0. Pre/post PC encrypted custody checked and
post backup isolated restore audit VERIFIED. Initial/intermittent poller exits
repaired; cause unestablished, uptime observation remains necessary. Authenticated
owner web Inbox live200 not run, API scope checks passed in final CI.
[Exact evidence and recovery](../handoff/JARVIS_ATTACHMENT_RELEASE_2026-11-26.md).
Next useful bounded result is convenient owner retrieval of a stored file, then
combined long phone voice / corrections / tasks / reminders / calendar acceptance.
Do not declare Stage2 complete or start Stage3 from the attachment check alone.

26 November: next attachment retrieval slice implemented in Draft PR124/sourcec25e2d3.
Final CI45815091382 PASS: main2909/1skip/1warning, infra1014, speech44.
Get-file button/plain numbered request uses existing owner delivery, checked DB
copy, exact connection and no-retry uncertainty; no new service or paid AI.
Not installed. Next step is separately approved exact release with actual two
public fixture retrievals and restart/no-duplicate checks, followed by combined
Stage2 voice/correction/task/reminder/calendar acceptance. Stage3 not started.

26 November12:36UTC: PR124 installed after fresh exact approval; one apply, journals
VERIFIED. Actual owner button + plain request returned existing document/photo;
independent actual delivered-file Telegram readback matches original DB SHA256.
Same-container restart no auto resend, no new F1 task or binary copies. Calendar
agenda16s unchanged, paid calls0, encrypted pre/post PC custody verified. No further
cleanup or quota change. Next remaining Stage2 result: combined real long voice,
correction, personal task/idea/reminder and Calendar acceptance with explicit
failure handling. No ASR quality/native phone download claim from attachment tests.

## 26 November PR125 installation checkpoint

Explicit mixed-request guard installed atbb944ff after separate exact approval.
Actual text task/idea/reminder and meeting/idea mixtures retained intact without
creating individual actions. Single task, Calendar read and cross-release record
persistence passed. This is a boundary repair, not automatic multi-item capture or
an ASR improvement. Long/noisy real-owner voice acceptance remains open and Stage2
is NOT complete. [Installation evidence](../handoff/JARVIS_MIXED_INBOX_INSTALL_2026-11-26.md).

## 26 November reviewed mixed-message candidate

PR126/source73647d0 adds owner-reviewed literal spans and existing personal records
from real callback Update IDs, plus refresh/dedup and suspect-negation readback.
Final CI45840200281 PASS; not installed. Full unconstrained multi-item NLP and real
long/noisy owner ASR acceptance remain open. Stage2 NOT complete; no model/provider
or deployment approval inferred. [Final evidence](../handoff/JARVIS_MIXED_REVIEW_2026-11-26.md).

## 26 November PR126 installed checkpoint

Fresh exact approval installed73647d0. Real text/button source -> three distinct
personal records, stale/duplicate refusal, same-container restart, parent archive
and exactly-one Telegram reminder verified. Google read preserved; no paid AI or
new event. Stage2 remains incomplete: fresh long/noisy owner voice and general
free-form mixed understanding are not proven. [Evidence](../handoff/JARVIS_MIXED_REVIEW_INSTALL_2026-11-26.md).

## 26 November spoken-minute repair candidate

PR127 fixes a confirmed reminder09:15 ->09:00 truncation for numeric spoken
hour/minute units; unsupported clock tails refuse. Evaluation counts repeated
critical words and punctuation positions. No ASR model activation: tested Small
variants still have omission/latency limitations. Stage2 remains incomplete;
real long/noisy owner voice and overall minimal-version acceptance stay open.
Production last verified73647d0; no deployment in this local development stage.
[Verification and limits](../handoff/JARVIS_ASR_LOCAL_2026-11-26.md).


## 26 November PR127 installed checkpoint

Exact approved4f51e27 installed; one failed first Telegram start repaired by
starting the same exact container, then full checks and stock reconcile VERIFIED.
Real Telegram supported spoken numeric09:15 preserved,75minutes refused, duplicate
blocked and20:14 reminder delivered once2.815s after due; test records done.
Existing Calendar read, prior records and protected backups/recovery verified.
No ASR model/punctuation improvement or new real phone voice acceptance claimed.
Stage2 remains incomplete: long/noisy owner speech and complete daily-flow acceptance.
Before next release review backup headroom; cleanup/quota changes need exact approval.
[Installation evidence](../handoff/JARVIS_SPOKEN_MINUTES_INSTALL_2026-11-26.md).


## 27 November bounded voice-fragment correction candidate

PR128 reuses owner Reply correction for one exact quoted fragment. Original ASR
stays intact; new version needs separate confirmation, no auto-save/Calendar write.
Missing/ambiguous/malformed and oversized edits refuse. No acoustic model change.
Owner explicitly classified the sample meeting as a test: do not schedule it.
Stage2 remains incomplete; this is correction usability, not ASR-quality acceptance.
Final CI and source pins: [handoff](../handoff/JARVIS_VOICE_FRAGMENT_EDIT_2026-11-27.md).
