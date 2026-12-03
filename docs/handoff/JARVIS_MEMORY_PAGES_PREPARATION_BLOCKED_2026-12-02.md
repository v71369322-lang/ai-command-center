# PR144: подготовка остановлена до изменения сервера

Исторический checkpoint10:04UTC. После отдельного согласия владельца Telegram
восстановлен и PR144 подготовлен; актуальный результат —
[repair и готовый пакет](JARVIS_MEMORY_PAGES_RELEASE_PREPARED_2026-12-02.md).
Исходная диагностика ниже сохранена без подмены её тогдашнего результата.

Сверка 2026-12-02T10:04:20.821368+00:00. Новый source `d4445ac263df5da5d53d35ed32e2c075ef859d6e` прошёл CI46848562828:
3464passed/1skipped/1warning. **Новый пакет НЕ СОБРАН, НЕ ПОДГОТОВЛЕН, НЕ УСТАНОВЛЕН**.
Ранее подтверждённая версия теперь сверена заново: live PR143/89ec856,
deployment и activation VERIFIED. Preflight подготовки требует исправных пяти
сервисов; проверка остановлена до stage/build, guard не ослаблялся.

## Причина

Существующий Telegram container `6613c64c0e7ef3f3c04efe1603c9a43db23a74e0301768ed648b1e7fe79cda3c`,
image `sha256:2b3343a6f483e7792f0253332bf559663284dbd0120ed861fb643612da05bc20`, source PR143/89ec856:
exited1 с 2026-12-01T09:34:48.973485295Z (1декабря12:34:48МСК), OOMfalse,
restart_count0, restart policy=no. Последний heartbeat1декабря12:33:06МСК.
Audit показывает три подряд telegram_network_or_response_uncertain с consecutive
1/2/3, затем штатный telegram_service_stopped и stderr marker
telegram_service_failed_closed. Это не ошибка установки PR144 и не новый code137.

Сегодня проверен публичный TLS1.3 к api.telegram.org из voice container с проверкой
сертификата: PASS, без токена и HTTP/Bot API запросов. Это доказывает текущую TLS
доступность, но не валидность токена, getUpdates или точную причину старого сетевого
сбоя. Provider/network/proxy причина отдельно не доказана. Автоперезапуск no объясняет,
почему процесс не вернулся после остановки; политику перезапуска не меняли.

Другие четыре сервиса running/noOOM, их прежние IDs/start/images сохранены;
voice heartbeat свежий/IDLE. Primary DB тот же, audit+ledger PASS,
control OPEN132/actual4/reserved0/uncertain0, inbox capacity не достигнута.
Все33encrypted DB archives совпали byte/SHA с последним installed PR143 evidence;
used382705063B/free154165849B, quota512MiB unchanged.
Новые archives/images/candidates/server preparation directories не создавались,
никакие runtime/restart/credentials/SSH/units/firewall/другие проекты не изменялись.
Telegram API/send, Google и paid calls0. Брифинги off. Сырые журналы/сообщения не публикуются.

## Разрешённый scope и конкретный следующий repair

Подготовка разрешена только 2026-12-02T09:59:51+00:00 — 2026-12-02T10:59:51+00:00.
Это не grant на production restart, новый deployment или расширение прав.
Окно не продлевать; по истечении сверить scope заново. Текущий результат —
checkpoint с реальным блокером, а не READY/installed acceptance.

Для восстановления требуется отдельное точное подтверждение владельца:
один start существующего Telegram container PR143 с ID/image выше, без recreate,
смены source/config/image/прав/RestartPolicy и без compose up. До start заново
проверить phase/revision/bundle, runtime bindings/permissions, audit/ledger,
отсутствие другого poller и текущую очередь. В рамках repair разрешить bounded
getMe/getWebhookInfo и getUpdates(offset=0,timeout=0,limit20) для проверки соединения
и предварительного просмотра типов очереди без подтверждения offset/сохранения
текстов в public proof. Никаких owner-команд из очереди руками не воспроизводить.
Если durable/provider очередь содержит Google/paid действия или непроверенную
неопределённость — не обходить это, запросить конкретное решение перед start.
При повторном fail-closed не запускать бесконечный retry и не ослаблять guards.
Перед start — штатная зашифрованная backup/checksum без удаления старых файлов и
смены quota; проверить свежий запас. Если штатный backup preflight не допускает
текущее состояние — guard не обходить, зафиксировать конкретное препятствие.

После успешного одиночного start — bounded наблюдение до10минут, свежий heartbeat,
одна обычная owner /help через Telegram Web и реальная SENT/latency сверка.
UNCERTAIN deliveries не переотправлять, старые cancelled F1 tasks не возобновлять.
Google/paid/briefing activation0, новых записей/календарных событий не создавать.
После восстановления можно продолжить подготовку PR144 только в действующем
разрешённом окне и с новым фактическим baseline; установка PR144 отдельно.
Новое явное согласие может объединить этот bounded repair и продолжение exact
PR144/d4445ac preparation в новом часовом окне; записать его отдельным grant,
сохранив происхождение прежнего scope, не продлевать молча.
Это не план развёртывания нового автоперезапуска или полной гарантии uptime.

[Диагностика](../operations/PR144_PREPARATION_BLOCKED_2026-12-02.json) ·
[Scope/CI](JARVIS_MEMORY_PAGES_2026-12-02.md).
