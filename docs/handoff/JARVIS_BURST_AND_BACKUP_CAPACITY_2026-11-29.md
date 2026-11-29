# PR137 подготовлен: ранние ответы и запас резервных копий

**29 ноября19:08UTC /22:08МСК. ГОТОВ К ПОДТВЕРЖДЕНИЮ. НЕ УСТАНОВЛЕН. НИЧЕГО НЕ УДАЛЕНО.**

Application PR137/source `ece89243742cf1ccd7ad6cca4178af70eb85cda8`; base PR136/bf622ca,
codex/personal-briefing-schedule. Merge-ref `0b06888d40463e2de38d783e18c370f54c266ec8`.
Одинаковое дерево HEAD/merge `846f36d62eb87c307169cfe91409a24c58b7e327`.
История unmerged chain сохранена, main отдельно; merge/worktree не было.
Финальные evidence — отдельная ветка codex/burst-replies-evidence от tested HEAD;
она не подменяет application revision и не требует нового полного прогона кода.

## Изменения и границы

В assistant-only пачке, полностью проверенной настоящим normalizer и содержащей
только capture/calendar_agenda, один прежний FIFO reply отправляется после каждого
handler. Так первый ответ не ждёт обработки остальных сообщений. Любой control,
callback, чужой sender, invalid text/order или другой intent сохраняет обработку
всех inbound controls до sends. Порядок handlers, полный audit, guard/leadership/
revocation/body/recipient/source, UNCERTAIN/no retry и общий20-delivery бюджет
сохранены. Нового poller/sender/сервиса/полномочий нет. Legacy mode не меняется.

Это исправление одного источника ожидания, не новый live SLA: recovery pending,
control batches, audit и HTTP/сеть всё ещё могут задерживать ответы. Последний
live burst на прежнем bf622ca:19ответов median20.19/max63.71s; первые четыре
7.989–15.924s. Новый live latency/acoustic benchmark ещё НЕ выполнен.
См. [механизм ранних ответов](../telegram/PERSONAL_BURST_REPLIES.md).

Новый trusted operator backup-capacity только читает verified state/custody и
штатно расшифровывает/проверяет backups; shared existing lock, stable inventory/
latest/journals. Предлагает минимальную точную ротацию с protected history.
Никаких delete API, auto-retention, quota increase или нового grant. Если места
не хватает даже со всей eligible history — BLOCKED без частичного списка.
[Операторский интерфейс и ограничения](../operations/BACKUP_CAPACITY.md).

## Итоговый CI

CI46297050815 SUCCESS: **3300passed /1skipped /2warnings**,606.10s полного набора.
Все50новых cases включены, в том числе9реальных PG/mock-HTTP и6Linux filesystem/
flock. Infra1014/speech44/Windows35 пересекаются с полным набором, не суммируются.
Windows6Linux-only skipped; локальный Docker Linux pipe отсутствует, PG/container
not run локально. Ruff/diff/current-runtime-secret guard PASS. Python/npm advisories0,
Bandit0MED/HIGH/125 прежних reviewed LOW. Web build/browser, rootful restore/
restart/persistence/permissions и Ubuntu probes PASS. Предупреждения Starlette/
httpx и Pydantic alias сохранены. Mock/rootful CI не заменяет live VPS acceptance.

## Точный пакет и действующий сервер

- Candidate `55a0025c3979f5a84a65487b26209926a2cc9ff44fe19b13ed8f89f02294ba23`.
- Preparation `aebf2c97aab1fd56188bb85bafd2aa77cae9c22e80116fc84328c23d2a85cf2a`.
- Git bundle SHA256 `cc972e7e85e3e496dca2275dd59399ae2a63aba009053238202682f95f4d5347`.
- App `sha256:fe0ca37645fb330667a4b00e2104feeecd02e7b59e2cc742d96f9f9e257a3d2c`.
- Speech `sha256:9400652a68d755a4e0ab53a705538fc407fc9ddcd96c5df3faf1eba8d1d3702a`.
- Каталог `/home/acc-control/jarvis-burst-ece8924-release/candidate`.

Оба образа собраны из точного source после итогового CI, старые не перемаркированы.
Штатные prepare/profile/inspect PASS, STAGED_NOT_ACTIVATED/deployment_authorizedfalse.
Activation/retention grant отсутствуют. Модель, Calendar read/write keys и возможности
сохранены; обновлены только release/source bindings. Provider/model calls0.

Финальная19:08UTC сверка: действующий bf622ca/eb834ebd, оба VERIFIED, те же5IDs/
starts/images, running/noOOM/restart0. Полный audit PASS, OPEN117/actual4/reserved0/
uncertain0; Telegram heartbeat8.92s, voiceIDLE4.82s. Attention неизменён/off,
briefing-profile events0. Owned Docker journal33INFO/OOM0, raw messages не опубликованы.
Только пять intended services running; disposable targets удалены. Developer
services остаются off. SSH/daemons/другие проекты не менялись. Новый stop/resume,
backup, deployment, paid AI, Telegram/Calendar provider calls не выполнялись.
При подготовке создавались только отдельные staging files/images/disposable DB.

Владелец «Делай» разрешил текущую диагностику/разработку/подготовку. Новое bounded
окно ТОЛЬКО ПОДГОТОВКИ18:49:19.823189–19:49:19.823189UTC; installation/deletion
false. Старое installation window до18:34UTC истекло, не используется/не продлено.
После срока не повторять изменяющие prepare scripts без нового точного задания.

## Ровно три предложенных архива

Stock quota268435456B, used264012294B, free4423162B. Предлагается удалить только
эти файлы из `/home/acc-control/f30/state/backups` после отдельного подтверждения:

| Файл | Bytes |
| --- | ---: |
| backup_645863509630449b8d3ccac0b9810d96.enc | 6823670 |
| backup_752a3a545654486cb856397bb6f5abdf.enc | 6854481 |
| backup_3f20391c56be4d10a3ab3159fb7393c1.enc | 6866459 |

Всего20544610B; projected free24967772B. Latest8c0317, все current/prior bundle
архивы, newest каждого старого bundle, stage1 recovery/delta и каталог telegram
сохраняются. Никаких wildcard удалений или повышения quota. Полные SHA/created_at/
protected list — [reviewable release evidence](../jarvis-2/evidence/PR137_RELEASE_PREPARED_2026-11-29.json).
Точный private retention-plan SHA256 `67f8c5a07ecade9f93ddf2bfff5c88742b5a12b8639301ca5526731dadec883e`.

Новые независимые PC copies/decrypt/dump-checksum и все3полных networkless rootless
PostgreSQL restore/audit-anchor/interlock PASS; primary_modifiedfalse. Прежние
512MiB tmpfs/1GiB RAM/TCP readiness только для disposable targets, проверки не
ослаблены. Ротация НЕ ВЫПОЛНЕНА. Исходный read-only proposal по определению хранит
pc_copies_or_restores_verified=false; отдельные новые custody/restore proofs
подтверждают эти3файла и не превращают proposal в разрешение.

Свежий pg_dump измерен в памяти7535941B; estimated encrypted upper7540476B.
Три такие копии+2MiB требуют24718580B, что покрывает projected free24967772B.
Новый backup не создавался, dump/ключи не писались в plaintext. Оценка не гарантирует
будущий размер: до удаления повторить RAM estimate и все preconditions.

Защищённый owner/System-only ПК `C:/Users/Zver/.codex/private-backups/jarvis-2/burst-prepare-20261129-1849`.
Prepared encrypted package2739104B, SHA256 `8e2a934b4a155a4e2040e412f7e57fbddf3689b386f18fecca31abcdaa31fd88`.
Независимая PC decrypt проверила source/все prepared file pins, те же model/Calendar
keys/capabilities и3restore proofs. DPAPI escrow — recovery-envelope key; DB key
извлекается только в памяти из прежнего stage1 recovery. Не заменять escrow.
Пакет не содержит DB dump/images/models payload и не доказывает full offsite/RPO/RTO.

## План после нового точного подтверждения

Новое часовое окно отсчитывается от ответа владельца; это не продление подготовки.

1. Fresh reconciliation: source/candidate/preparation/итоговый CI, оба текущих
   VERIFIED, latest/used/3SHA/custody и новый RAM dump-size estimate. Если меняется
   список или места для3копий+2MiB не хватает — остановиться, не удалять лишнее.
2. Inspection и удаление только3согласованных ciphertext с журналом, PC copies
   сохранить. Свежий stock prebackup, protected PC copy/decrypt и isolated restore.
3. **Один** штатный approved apply через existing interlocks. Встроенный activation
   backup — второй слот; третий — postbackup после acceptance. Без merge/compose up.
4. Если ошибка: сначала фактический target; не повторять apply/не подменять журналы.
   Stock reconcile только при всех exact preconditions и успешных postchecks;
   прежнее bounded ожидание настоящего свежего PAUSED≤40s допустимо без ослабления
   strict checks. Автоматического rollback нет, совместимость данных обязательна.
5. Настоящий owner /resume+кнопка для новых действий; старые отменённые не запускать.
   Короткий бесплатный Telegram burst benchmark с публичными disposable PR137 notes,
   сверка source/control/delivery timestamps; архив только созданных test IDs.
6. Stock postbackup/PC copy/decrypt/isolated restore, оба VERIFIED, heartbeat/
   permissions/images/OOM/ledger checks. Платный AI, Calendar writes, включение
   брифингов, merge, SSH/daemons и чужие проекты не разрешены.

Это готовый план для рассмотрения, а не разрешение выполнить его. Установки и
удаления пока запрещены. Helper не является полной автоматической retention.

Не закрыты прежние free-form voice/date-only, semantic context, Google в автоматическом
брифинге, выбор часов и поздние этапы. Все шесть этапов не объявляются завершёнными.
Приватные helpers/proofs `.runtime/burst-replies`; source application остаётся ece8924.
PC verifier исправлен для dynamic Calendar suffix: новый ece8924 сравнивается
с прежним bf622ca. Тот же exact ciphertext проверен без пересоздания пакета.
