# PR149 подготовлен; установка заблокирована запасом резервных копий

6 декабря2026. По заданию владельца подготовлен выпуск PR149 к установке и живому
измерению задержки. Новое ограниченное окно подготовки12:15:11–13:15:11UTC;
вчерашние окна не продлевались. Разрешены reconciliation, новые точные образы,
штатные prepare/inspect и необходимые проверки восстановления/custody. Установка,
удаление архивов, изменение квоты, merge, paid AI, Google writes и брифинги
не разрешены и не выполнялись. Новая ветка `codex/latency-profiling-release`
от проверенного evidence checkpointccad857, без дополнительного worktree.

## Точный кандидат

- [Draft PR149](https://github.com/v71369322-lang/ai-command-center/pull/149), open/unmerged.
- Source `3fb1d699065dae01c84f20a5db4a2dd8aae8b27f`.
- Merge-ref `45c774a0caf8a5a747b5c194d5bb55daaf13ef63`; оба tree
  `fd0b7d137d0b2c66c8e79bcf6fe984cd462c6aba` совпадают.
- CI47642563404/run268 SUCCESS повторно сверён с actual PR head/merge.
  3652passed/1skipped/1warning;18new cases included. Infra1014/speech44/local96
  пересекаются и не прибавляются. Application source в подготовке не менялся.
- App `sha256:b632fd591ab56956515dcb9471fab4aa546901018f11545ff109c72cd7cd493d`.
- Speech `sha256:37178581851d22886c5d3e396a0e61b71124df125fd954529903c64186a34581`.
- Candidate `b7c9aa8037ee26dc283ab3714862c9ca3cec7263bb9889a351357ea9ca9f0be3`.
- Preparation `25476b793e5717876ec694c9f6b73c19e1e1b81399c1893cb3caaef1ef7610b7`.
- Каталог `/home/acc-control/jarvis-latency-profile-3fb1d69-release/candidate`.
- Source bundle SHA256 `31a7e429d14a7597fd0eaabe455a39e21d73712a02c77b953076344f829b6f75`.

Новые образы собраны штатно из exact source и отдельно проверены в disposable
networkless/read-only/cap-dropALL контейнерах без credentials: module hashes
latency/store/telegram_bridge/voice_worker совпадают с Git blobs; speech filelock4.3.3.
Ни ASR модель, ни параметры распознавания не менялись. Migration hash, DB/Redis
images, owner login, voice profile и Calendar profiles/keys сохранены; изменён
только предусмотренный source binding. Stock prepare/inspect PASS, candidate
STAGED_NOT_ACTIVATED. Нет activation/install grant или прав на новую операцию.

## Проверенное рабочее состояние

До и после подготовки PR148/ad91ec0 работает с прежними5container IDs/images/start,
включая primary DB; noOOM/restart0. Deployment и activation VERIFIED. Rootless
runtime policy PASS, developer worker/broker/watchdog остановлены. Системные
старые failed apply units не запускались/не сбрасывались; за24часа у них нет
новых journal entries. Это не заявление об исправлении их исторических ошибок.

Финальная read-only сверка12:24:47UTC: все43архива byte/SHA/latest unchanged,
audit+ledgerPASS, OPEN147/recoveryFalse/actual4/reserved0/uncertain0. Telegram ready
age21.14s, voice worker IDLE age17.64s; attention unchanged/off, personal briefing
profile events0. Другие проекты и CRM VPS не затрагивались. Paid/Google/Telegram
test calls0. Текст/voice нового выпуска ещё не проверялись: он НЕ УСТАНОВЛЕН.

## Конкретный capacity blocker и пять файлов

Квота512МиБ неизменна. Used500849828B, free36021084B (34.35МиБ).
Последний stock RAM-only forecast: свежий dump11206928B, предположение на архив
22544928B =2×(dump+65536B), три копии+2МиБ growth reserve требуют
69731936B (66.50МиБ). Это измеренная оценка роста, не гарантия трёх
максимальных65МиБ dump; штатные per-dump/quota/filesystem guards остаются.

Stock выбрал только следующие пять старых дубликатов. Это **предложение**, не
разрешение на удаление. Latest, все current/previous copies и newest per bundle
защищены; набор не подменялся вручную.

| Файл в /home/acc-control/f30/state/backups | Байты | SHA256 ciphertext |
| --- | ---: | --- |
| backup_8c03170097314c4fa83418a4fe398693.enc | 7509762 | 0f6c4b3a7ea54cc807ff96b72b17682d056c506f70e38d6e6ca2f503da4e641f |
| backup_41f8d4acf91c4876ae5f5cd9df8a12f7.enc | 7743425 | f71217a08322a4a1f1be133ba30f6c932a84e20b045754ab107eaf7a1b83cd83 |
| backup_e93432ff587a438094df1b278d7f26a0.enc | 7754575 | bf51c572502b85220fef3a91cc8d4ac2cb27764cd91a80aae66ac5cb125b2f57 |
| backup_f147d58a03d54e8f9ed4e973b7598bcb.enc | 7792718 | eb3e40c232dfed8fc17412c9e8709527b2f87a7ce38bc201bd3bd5d2bbaccac5 |
| backup_3515b1fdbcb64e66ac2f82491f81a7ab.enc | 7817581 | 4c7d500ac8151cd7e68732fd4d8bde5aa193c8bd55aad76dafd13969da5d9f2d |

Предлагается освободить38618061B (36.83МиБ); projected free74639145B (71.18МиБ).
Все пять original ciphertext уже на защищённом ПК. Независимая PC decrypt в RAM
проверила AEAD, bundle/date header, dump SHA и PGDMP. Затем каждый из этих exact
байтов прошёл полный stock isolated restore/audit anchor/interlock в новом
rootless PostgreSQL: networknone/no ports, tmpfs512МиБ, memory1ГиБ, final TCP
127.0.0.1 readiness. Primary_modifiedFalse, temporary targets removed.
Удалено0. Произвольные prune, дополнительная retention и quota changes запрещены.

Если удаление будет отдельно разрешено: сначала свежие stock inventory/proposal,
совпадение всех5names/sizes/SHA/protected set и PC/full-restore proofs; затем
существующий штатный fsynced retention journal/interlocks, только5exact unlinks.
После — сверка остальных38архивов/latest/runtime, fresh capacity перед backup.
Если список изменился или места всё ещё мало — остановиться, не расширять cleanup.
Для восстановления снятого архива требуется вернуть с private PC тот же ciphertext
под исходным именем, без перезаписи существующего файла, с проверкой SHA. Это не
restore-over-primary. PC originals сохраняются и после установки.

## Защищённый пакет выпуска

`release-review.enc`: 3073618B; SHA256
`b5cac06f14c57758cbf2e8435329b856f6d431429fd06cf167f136b14ab8bf2c`. Сохранён на VPS и private PC:
`C:/Users/Zver/.codex/private-backups/jarvis-2/latency-profiling-release-20261206-121511`.

Независимая PC decrypt проверила exact source bundle, все preparation file pins,
previous/candidate digests, migration/DB/Redis/login invariants, voice profile и
Calendar profiles/keys против действующих. Пакет сохраняет явный capacity_blocked,
installedFalse/install_readyFalse; исторические checkpoints не переписаны.
ACL только владелец и SYSTEM. Секреты остаются внутри cipher; plaintext keys/dump
не записывались. DB dump и model/image payloads не включены; отдельные backup
ciphertexts/серверные образы/модель нужны для восстановления. RPO/RTO не доказаны.

Локальный image-probe helper один раз не скомпилировался из-за замены substring
PINS внутри фиксированной строки; проверка остановилась до SSH/remote execution.
Исправлена только подстановка полных имён. Повторный probe PASS, application
source и guards не менялись, никакая production мутация не повторялась.

## Проверяемый план установки и живого измерения

1. Получить отдельный **новый часовой exact scope**: только5файлов выше, затем
   установка PR149/3fb1d69/candidateb7c9aa80/preparation25476b79 и Telegram acceptance.
   Без paid AI/Google writes/briefing activation/merge/quota changes/дополнительных удалений.
2. Заново проверить actual PR/CI, source/image/preparation pins, рабочий predecessor
   PR148 и его runtime/journals/control/audit/ledger. Все guards обязательны.
3. Провести только согласованную retention по штатному инструменту, повторно
   проверить capacity. Создать свежий encrypted prebackup, полный isolated restore
   и независимую PC custody. Исторический dump17часовой давности не заменяет свежий.
4. Сформировать exact install approval; использовать штатные prepare/inspect/
   install/postcheck interlocks. Никаких compose up вручную. При timeout/exit error
   сначала сверить результат. Если exact target уже работает — не повторять apply;
   stock reconcile только при полном совпадении preconditions. Rollback не разрешать
   автоматически, даже при неизменном migration hash.
5. Проверить обе VERIFIED journals, source/image pins, runtime policy и heartbeats.
   Старые отменённые задачи не возобновлять; normal resume только через настоящую
   owner Telegram confirmation в рамках будущего grant. Сделать postbackup/isolated
   restore/PC custody и installed recovery package.
6. После открытия приёма зафиксировать неизменяемый baseline личных данных/настроек
   и старых UNCERTAIN. Обычный текстовый вопрос проверяет дату/маршрут. Затем
   получить **новую прямую voice владельца** «Какие задачи на завтрашний день?»;
   не пересылать и не переобрабатывать старые audio/intake.
7. Ответ должен совпасть с текущими записями и завтрашней датой Europe/Moscow на
   момент теста (не заранее захардкоженной датой). Один queued/completed/SENT,
   original intake DONE, нет save/project picker/новой записи/платных вызовов.
8. Сверить intake→ack/full SENT и queue→SENT с fixed-schema slow-cycle JSON из
   Telegram и voice. Подготовленный `latency_log_probe.py` не запущен сейчас:
   требует будущий свежий grant, exact installed source/candidate и VERIFIED state;
   читает лишь200последних строк каждого из двух pinned контейнеров, фильтрует
   stdout+stderr в RAM, возвращает только даты/фиксированные stage names/числа.
   Raw logs/транскрипты/exception text не выходят. Local privacy/bounds checks PASS.
9. Интервалы nested/inclusive, их нельзя суммировать. Намеренный long poll не
   считать задержкой ответа; queue wait отличается от ASR. Один образец — не SLA
   и не доказательство общей точности или ускорения. Описать реальную доминирующую
   стоимость и только затем выбирать отдельное исправление/CI.
10. Выполнить read-only DONE replay в независимом процессе без restart live служб:
   0new updates/deliveries/audits/provider calls, intake/fingerprint unchanged.
   Сверить baseline, audit/ledger/финансовые counters, disabled briefings и Google0.

Нынешний scope — только подготовка. Даже готовый cipher и PASS всех подготовительных
проверок не разрешают ни unlink, ни install. Private operator checkpoint
`.runtime/latency-profiling-release`.
[Filtered pins, exact5files, capacity и custody proofs](../operations/PR149_PREPARATION_2026-12-06.json).
