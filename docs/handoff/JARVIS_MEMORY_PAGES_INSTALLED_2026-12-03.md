# PR144: страницы памяти установлены и проверены в Telegram

Финальная сверка 2026-12-03T03:22:25.686867+00:00. **УСТАНОВЛЕН, оба журнала VERIFIED**.
Новое точное согласие владельца «разрешаю»: 3 декабря02:52:40–03:52:40UTC
(05:52:40–06:52:40МСК), одна установка и максимум4публичные тестовые заметки.
Предыдущие окна не продлевались. Merge/Google/paid/брифинги/удаление архивов/
изменение quota или прав не разрешались и не выполнялись.

## Выпуск и установка

Source `d4445ac263df5da5d53d35ed32e2c075ef859d6e`, candidate `b74c54f5d5a7db39271dccc7fa1e7d5874cd065fbbaed95b0845a3ac30df723e`,
preparation `d7d3cc9adadc85f1cbbf02506b5f3bd424cd39f6ff244a37648eb063945cf44c`. База unmerged PR143/codex/task-effort;
PR144 остаётся Draft/open/unmerged. Финальный CI46848562828 повторно сверён с
HEAD d4445ac и merge109fa9f: treec3a167c7 совпадает. 3464passed/1skipped/1warning
за759.42с, включая24new cases. Пересекающиеся local40/infra1014/speech44 не
складывались. Local PG NOT RUN; rootful CI не заменяет live/phone acceptance.
Advisories0/Bandit0MED-HIGH/125reviewedLOW; Starlette/Actions Node20+forced24/
punycode warnings сохранены. Origin/main после fetchf5ff8b2757b1b759b08a173fdac9d3e51f84d227.
Новых application edits или migration изменений в этой операции нет.

Перед изменениями свежая reconciliation подтвердила здоровый PR143,34прежних
архива, OPEN132/audit+ledgerPASS/4/0/0 и voiceIDLE. Свежий RAM dump9323215B;
stock capacity forecast18777502B/copy требует58429658B для3копий+2MiBreserve,
свободно145238539B: READY_WITHOUT_ROTATION. Это оценка роста, не гарантия трёх
максимальных65MiB dumps. Перед apply отдельно проверен реальный остаток после backup.

Штатные exact approval/install/postcheck выполнены: **один apply, exit0,
reconcile0**. Никаких ручных изменений deployment/activation journal, обычного
compose up или ослабления pinning. Пять intended services running/noOOM/restart0,
app/speech exact images из подготовленного пакета; primary DB container тот же.
Developer worker/broker/watchdog выключены; временные restore targets удалены.
Через реальный owner Telegram Web /resume и кнопка подтверждения открыли только
новые разрешённые поручения; старые cancelled tasks не возобновлялись.
Control OPEN135/actual4/reserved0/uncertain0, voiceIDLE и свежие beats.
Статус ledger не подменяет отдельную старую UNCERTAIN Telegram delivery: её
fingerprint до/после совпал, она не изменялась и не переотправлялась.

## Настоящая проверка Telegram

Созданы ровно4публичные заметки №131179579–131179582 с уникальным маркером,
причиной/отрицанием и полным500символьным текстом. Все4найдены по одному разу
в исходном порядке ранжирования на **четырёх**, не двух, страницах: transport
budget корректно выбрал по одной длинной записи. Полный текст каждого совпал
с сохранённым, ссылки /request сохранены, последняя страница без лишнего продолжения.

Проверены короткие переходы от исходного owner search №131179583, фильтр
автосервиса №131179588, перенос только тестовой записи в Jarvis и актуальность
прежней ссылки: в старом разделе совпадений0. После архива №131179582 поиск
показал3записи; страница1000 объяснила отсутствие страницы и предложила первую.
После архива остальных3тестовых IDs совпадений0. Все действия выполнялись
через Telegram Web, ответы действительно видны. Чужая учётная запись не использовалась.

Девять отдельных point-in-time snapshots PASS: фактический durable reply
совпадает со штатным render при соответствующем состоянии. Исторические snapshots
не пересчитывались после переноса/архива: страницы читают текущий реестр.
Одна ранняя диагностическая попытка snapshot началась до завершения доставки и
строго отклонилась; файл PASS не появился. После видимого SENT повторено только
read-only чтение. Диагностический helper затем ограничил повторный render текущим
запросом, сохранив предыдущие отдельные доказательства. Код/guards продукта не менялись.

Реальные records/projects/priorities/deadlines/effort fingerprints и отдельная
старая UNCERTAIN delivery совпали с baseline; открытые дельты0. Архивированы
только4test IDs, hard delete0. Все выбранные owner replies SENT. Замеры
intake→SENT: 17samples, min6.07с/
median13.875с/max24.336с. Это не время до intake,
не телефонная/акустическая или batch SLA и не строгий A/B. Нового ASR-теста не было.

## Восстановление и границы

Сохранены byte/SHA все34прежних архива, добавлены3(pre/operator apply/post).
Сейчас37архивов, used419629253B/free117241659B, quota512MiB
не менялась, rotation/deletions0. Pre/post backup прошли полные изолированные
rootless audit restores (networknone/tmpfs512MiB/memory1GiB/TCP127.0.0.1), primary
не изменялся, ciphertext independently decrypted на PC через DPAPI. Plaintext
keys/dumps на диск не писались. Это не полное доказательство offsite RPO/RTO.

Installed recovery capsule 2904395B/SHA256 `23ef83272b501404ef40e830e7ff206e6c0ff69d0d4def0dfac19f24c290605b` сохранена на
защищённом PC(owner+SYSTEM ACL), независимо расшифрована: source/all-file pins,
VERIFIED journals, acceptance и прежние voice/Calendar profiles/keys проверены.
Capsule без DBdump/model/image payloads; защищённые credentials не публикуются.
Для восстановления нужны соответствующие encrypted DB backup, образы/модель и ключи;
не делать слепой rollback без data compatibility. Независимые backup/stop сохраняются.

Google read/write0, paid0, attention profile unchanged/автобрифинги off. SSH,
firewall/users/units/access/другие проекты не менялись. Политика сетевого восстановления
и RestartPolicy=no не менялись; одна работающая проверка не гарантирует uptime.
Надёжность сетевого восстановления — следующий отдельный ограниченный приоритет.

Рабочим ядром Jarvis можно пользоваться; общий этап3 **частичен**, не3из6полностью.
Лексические страницы не завершают semantic recall, календарную доступность,
управляемую проактивность или интеллектуальное наставничество. Новых моделей и
сервисов не добавлено. Истёкшее install окно не использовать для последующих операций.

[Проверяемый результат](../operations/PR144_INSTALLED_2026-12-03.json) ·
[Подготовленный пакет](JARVIS_MEMORY_PAGES_RELEASE_PREPARED_2026-12-02.md) ·
[CI](../operations/PR144_CI_2026-12-02.json).
