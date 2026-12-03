# PR144: Telegram восстановлен, пакет страниц памяти подготовлен

Исторический checkpoint подготовки2декабря. По новому отдельному согласию
PR144 установлен3декабря: [актуальный результат](JARVIS_MEMORY_PAGES_INSTALLED_2026-12-03.md).
Исходная подготовка и её границы ниже сохранены.

Сверка 2 декабря 2026, 10:35:20 UTC (13:35:20 МСК).
**PR143 восстановлен; PR144 ПОДГОТОВЛЕН, НЕ УСТАНОВЛЕН.**
Предыдущая диагностика остановленного Telegram сохранена отдельно и не является
текущим состоянием. Исходный preparation-only grant 09:59:51–10:59:51 UTC не
продлевался. На конкретный вопрос о backup, одном старте существующего PR143,
проверке /help и продолжении подготовки PR144 владелец ответил «hfphtif.»
(«разрешаю» в английской раскладке). Новый отдельный grant:
**2026-12-02T10:14:34+00:00 — 2026-12-02T11:14:34+00:00**.
Он не разрешает установку PR144, merge, Google, платные вызовы, включение
брифингов, удаление архивов, смену quota/доступов/RestartPolicy. По истечении
окна не продолжать серверные действия по этому разрешению.

## Восстановление существующего приёма

Свежая read-only проверка подтвердила PR143/89ec856 и оба VERIFIED-журнала,
точные container/image IDs, rootless runtime bindings и отсутствие другого
poller. До старта выполнены штатные preflight, encrypted backup и полный
изолированный rootless restore с audit anchor; primary DB не изменялся.
Ciphertext сохранён на защищённом компьютере, независимо расшифрован и проверен
через существующий DPAPI key chain. Ключи и plaintext dump на диск не писались.
Disposable restore использовал network=none, tmpfs512MiB/memory1GiB и TCP probe
127.0.0.1; временная цель удалена. Это не доказательство полного offsite RPO/RTO.

До getUpdates найдена одна UNCERTAIN Telegram delivery от 26 ноября. Audit anchor,
body digest и owner recipient совпали; RECEIVED/SENDING и другой leader отсутствовали.
Это неопределённость доставки Telegram, не финансового ExternalAction ledger.
Штатный sender выбирает только NEW и не переотправляет UNCERTAIN. Строка оставлена
неизменной; fingerprint до/после совпал. Никаких ручных исправлений журналов,
повторов сообщения или перехода UNCERTAIN→NEW не было. Дополнительный диагностический
gate разрешил только эту проверенную неизменную старую delivery; штатные guards
приложения не менялись. GetMe/getWebhookInfo прошли; getUpdates(offset=0,limit20,
timeout0) вернул пустую очередь без подтверждения положительного offset.

Выполнен **один start того же PR143 Telegram container**, без recreate/image/config/
source/credentials/политики перезапуска. Другие четыре сервиса не перезапускались.
Через owner Telegram Web отправлен один /help; справка реально видна в чате,
доставка SENT подтверждена audit. Queue→SENT: 10:30:53.978053–10:30:56.659278 UTC
(2.681225с); это не полная задержка от нажатия кнопки или SLA.
На финальной сверке Telegram heartbeat свежий, voice IDLE, пять сервисов running,
noOOM/restart_count0. Source PR143 и оба VERIFIED-журнала сохранены, primary DB тот же,
audit/ledger PASS, OPEN132, actual4/reserved0/uncertain0. Это состояние ExternalAction;
старая UNCERTAIN Telegram delivery отдельно сохранена, не объявлена разрешённой.

Причина старых network/response-uncertain polls не доказана. RestartPolicy=no и
fail-closed после трёх ошибок не менялись: один успешный repair не гарантирует uptime.
При повторной остановке не повторять start по израсходованному одноразовому grant.
Надёжность сетевого восстановления — отдельная ограниченная доработка.

## Проверенный кандидат PR144

- Source `d4445ac263df5da5d53d35ed32e2c075ef859d6e`.
- Candidate `b74c54f5d5a7db39271dccc7fa1e7d5874cd065fbbaed95b0845a3ac30df723e`.
- Preparation `d7d3cc9adadc85f1cbbf02506b5f3bd424cd39f6ff244a37648eb063945cf44c`.
- App `sha256:be4800551bef687e2c0127819efd123a64a9020dc0861ebe75784383c33a9380`.
- Speech `sha256:49479c83e778aa3ef961d429a25d07a59b8f93ec6cbc9c0661267d72ccb6c926`.
- Directory `/home/acc-control/jarvis-memory-pages-d4445ac-release/candidate`.

PR144 Draft/open/unmerged, база unmerged PR143/codex/task-effort. HEAD/base/merge и
итоговый workflow повторно проверены: CI46848562828 SUCCESS, 3464passed/1skipped/
1warning за759.42с, включая24new cases (18pure+6real-PG/mock). Merge109fa9f имеет
тот же treec3a167c7, что source. Local40/1014infra/44speech пересекаются и не
складываются. Local PG NOT RUN, Docker engine недоступен. Advisories0, Bandit0MED-HIGH/
125reviewedLOW; Starlette/Actions Node20+forced24/punycode warnings сохранены.
Rootful CI не заменяет live rootless/phone/ASR acceptance. Origin/main после fetch
f5ff8b2757b1b759b08a173fdac9d3e51f84d227; новых application edits здесь нет.

Одна пара точных image builds и один штатный prepare/inspect PASS.
Заключительный metadata helper первоначально проверил старую image tag и остановился
на source-label assertion после успешных сборок. До prepare отдельная read-only
проверка новых tags подтвердила exact source labels и IDs; только images.json создан
с правильными IDs. Образы повторно не собирались, прежние не relabelled, guard не
ослаблялся. Ранее bootstrap helper имел SyntaxError до исполнения; исправлены только
локальные placeholders после проверки отсутствия результата. Backup/start не дублировались.

Encrypted package 2870813B, SHA256
`244ebdf6a9dc953b2970f04d819bba68c2147fcbcdb55f103f3500291fe5b21a`
сохранён на PC с owner+SYSTEM ACL и независимо расшифрован. Проверены source bundle,
candidate/preparation/all-file pins; модель и Calendar keys/capabilities совпадают
с проверенной installed PR143 recovery capsule, изменено только source binding.
Package не содержит DB dump/model/image payloads и не разрешает deployment.
Production во время подготовки сравнивался с новым здоровым baseline после repair;
не с исходным остановленным состоянием. Прежняя диагностика сохранена отдельно.

## Резервные копии и ограничения

Все33прежних архива сохранены byte/SHA-идентично, добавлен один repair backup:
8927310B/SHA256 `8cb7060fc2451babf61f19677a9e694c10e5e1de6b456b260010704840068d13`.
Во время подготовки все34архива и latest оставались неизменными. Использовано
391632373B, свободно145238539B при неизменной quota512MiB. Удалений/rotation0.
Свежий pg_dump только в RAM8932316B; штатный capacity inspect с measured assumption
17995704B/copy (2×(dump+65536B)), три копии+2MiBreserve требуют56084264B:
READY_WITHOUT_ROTATION. Это прогноз, не гарантия трёх максимальных65MiB dumps.
Перед будущей установкой повторить измерение и actual remaining-budget check после
prebackup. Hard quota/per-dump64MiB/disk reserve1GiB не изменялись.

Финальная проверка: те же пять IDs/start/images относительно post-repair baseline,
noOOM, Docker journal46records/всеpriority6/0OOM mentions; временных restore targets
нет. Старые failed oneshot units не очищались и не перезапускались. Сырые журналы
не публикуются. Attention profile неизменён, автобрифинги off. Google/paid calls0,
новая версия не применялась, SSH/firewall/users/units/другие проекты не менялись.

## Следующий отдельно разрешаемый шаг

Одна установка **точных source/candidate/preparation выше** в новом часовом окне:
fresh reconciliation и capacity; штатные pre/post encrypted backups и isolated
audit restores, независимая PC проверка; штатные exact approval/install/postcheck.
В Telegram — максимум4публичные длинные тестовые заметки, минимум две страницы;
полный текст/ссылки/ранжирование, проект, актуальный archive state и выход за границы.
Архивировать только эти4test IDs, реальные записи сверить с приватным baseline.
Не создавать реальные события, не вызывать Google/paid AI и не включать брифинги.
Нет разрешения merge, удаления архивов или изменения quota. При timeout сначала
reconciliation результата, без слепого повторного apply. Это предложение, не grant.

Рабочим ядром Jarvis уже можно пользоваться. Общий этап3 остаётся частичным;
страницы лексической памяти не завершают semantic recall, календарную доступность,
управляемую проактивность и гарантированное сетевое восстановление.

[Проверяемая готовность](../operations/PR144_RELEASE_PREPARED_2026-12-02.json) ·
[CI](../operations/PR144_CI_2026-12-02.json) ·
[Сохранённая исходная диагностика](JARVIS_MEMORY_PAGES_PREPARATION_BLOCKED_2026-12-02.md).
