# PR151: выпуск подготовлен, установка ожидает отдельного разрешения

7 декабря 2026, 17:43 МСК. Ответ владельца «Давай» относится к предложенной
подготовке выпуска PR151. Новое окно подготовки: 14:33:07–15:33:07 UTC
(17:33:07–18:33:07 МСК). Это новое ограничение текущей операции, прежние окна
не продлевались. Разрешены reconciliation, сборка точных образов, штатные
prepare/inspect, необходимые изолированные восстановления и защищённая копия
пакета на ПК. Установка, удаление архивов, изменение квоты, merge, платные AI,
запись в Google и включение брифингов не выполнялись и не разрешены этим этапом.

Ветка `codex/pr151-preparation` от проверенного `1ab3765`, без нового worktree.
Приложение не изменялось; итоговый CI повторно проверен на том же source/merge-ref.

## Точный кандидат

- [Draft PR151](https://github.com/v71369322-lang/ai-command-center/pull/151), open/unmerged.
  База — unmerged PR150, `codex/telegram-audit-latency`, не main.
- Source `6c5853d666fabb6a1f28480ae6ae90fef012fb6b`.
- Merge-ref `921e6e15f3679c9c8880763c68ec488960fa6019`, одинаковое дерево
  `625d0e6152cbdc53d25dae3af94a9f922f9080b4`.
- [Итоговый CI271](https://github.com/v71369322-lang/ai-command-center/actions/runs/47837206599)
  SUCCESS: 3696 passed, 1 skipped, 1 warning; infra1014 и speech44 отдельно.
  Контейнерные/restore/migration/watchdog/Ubuntu gates PASS. Наборы не складывать.
- App `sha256:a91cb41698df80075e5cd50f8ee3d2fd300c731429d72964f4a61e8b27206637`.
- Speech `sha256:89592a6a7ab54eaa1dddf55d06655fe1444531d2152b9bd242d7dc5ed0b9af1b`.
- Candidate `b556deb7064104b517694aeb1c80b36af2251ee22860bf168884f56caba571fa`.
- Preparation `7b12b4b909e62f4e4d95a6f44dc193f959fc73ce2a583ff2e3fd4aac3ecfdfc9`.
- Каталог `/home/acc-control/jarvis-local-read-6c5853d-release/candidate`.
- Source bundle SHA256 `736ab74418da0197ae40f27269168a75b81525cdc8f58859518454104fdd1f48`.

Оба новых образа собраны из точного SHA. В disposable rootless networkless,
read-only, cap-drop ALL/no-new-privileges контейнерах без credentials совпали
11 module hashes с Git blobs. ASR-модель, её параметры и filelock4.3.3 сохранены.
Stock prepare/inspect PASS, STAGED_NOT_ACTIVATED. Нет activation/install grant
и candidate/activation.json; временный app tag восстановлен. Старым immutable
образам revision labels не подменялись. Source binding обновлён штатно; migration,
DB/Redis images, owner login, Telegram owner/bot, voice/Calendar права и ключи
сохранены. Google API не вызывался.

## Рабочее состояние и место

Перед подготовкой и при итоговой проверке 2026-12-07T14:43:44.796860+00:00 работает PR150/18f8380,
bundle49359aea; оба журнала VERIFIED. Те же пять IDs/images/start, restart0,
noOOM, primary PostgreSQL без рестарта. Runtime policy PASS; developer worker,
broker и watchdog остаются остановленными. Исторические failed apply units
не запускались, их журналы не переписывались. Другие проекты и CRM VPS не затронуты.

Одно чтение статуса восстановления не установило SSH-соединение (SSHException,
до выполнения команды). Следующее чтение подтвердило все5 завершённых результатов;
восстановления или apply из-за этой ошибки не перезапускались.

Audit/ledger PASS, OPEN153, recoveryFalse, actual4/reserved0/uncertain0. Telegram
ready, voice IDLE; свежие heartbeats проверены. Attention остаётся выключенным,
briefing profile events0. Все 40 архивов/latest сохранены byte/SHA. Новых
Telegram тестов в этой подготовке нет; новая скорость ещё не измерена.

Лимит резервных копий 512 МиБ сохранён. Used499121495B, free37749417B (36.0 МиБ).
Последний RAM-only forecast: dump 11806112B, допущение 23743296B на архив
(2×(dump+65536B)); три свежие копии и 2 МиБ growth reserve требуют 73327040B.
Это измеренная оценка роста, не гарантия трёх максимальных dump. Stock quota,
writer/per-dump/filesystem guards не ослаблялись.

Штатно предложены только следующие пять старых дубликатов; это не разрешение
на удаление. Latest, current/previous bundle и newest per bundle защищены.

| Файл в /home/acc-control/f30/state/backups | Байты | SHA256 ciphertext |
| --- | ---: | --- |
| backup_8653bb20033440f49201f2c9fbe34244.enc | 8065333 | 567a9d24c2a8905ac7a049ecc5f3772473edcba1a16664f09698344c41c78b99 |
| backup_846315073aec4ca885788e17fde8fca7.enc | 8089443 | 56d0636d9c2a3fc4e0b27815cd144b40a20ff0fbe46a11b46a30374314c26aca |
| backup_f36bfdbdd56d4281a5457348ee6c18f2.enc | 8927310 | 8cb7060fc2451babf61f19677a9e694c10e5e1de6b456b260010704840068d13 |
| backup_e93e8a38157145b2b93a0476b618aea2.enc | 9325361 | b29bb718b7f2b7ba0f850767da4dd6f7f809119f71e3befb3c39cd1cc627656c |
| backup_be202eac70ef4e478d5e284335f77b6e.enc | 9347682 | 9805d68d4924bf1857350036d8ff31b3b416b049856bdd5a72bae8a8e7054bb2 |

Итого 43755129B (41.73 МиБ), projected free 81504546B; запас над текущим
forecast 8177506B. Перед установкой необходим новый forecast и проверка
остатка после prebackup. При изменении списка/недостатке места остановиться;
другие файлы и расширение квоты этим планом не разрешены.

Все пять original ciphertext сохранены на защищённом ПК (ACL владелец+SYSTEM).
Независимая decrypt в RAM проверила AEAD, bundle/date header, dump SHA и PGDMP.
Каждый exact файл затем прошёл полный stock isolated restore/audit anchor/interlock
в отдельном rootless PostgreSQL: network none/no ports, tmpfs512МиБ/memory1ГиБ,
TCP127.0.0.1 readiness. Primary_modifiedFalse, disposable_targets_removedTrue.
Первоначальный copy proof с full_restoreFalse сохранён; результаты полного
восстановления записаны отдельно. Удалено0. Это не доказательство RPO/RTO.

Снятую в будущем копию можно вернуть с ПК под тем же именем без перезаписи
существующего файла, проверив SHA; primary DB для этого не восстанавливается.
Оригиналы на ПК сохранять после установки.

## Защищённый пакет

`release-review.enc`: 3161981B, SHA256 `92b1709d47ac0affc583b50476f620cb85b1eeffaa3f0503888cc6b40b0d36fb`.
Сохранён на VPS и в private PC каталоге
`C:/Users/Zver/.codex/private-backups/jarvis-2/local-read-release-20261207-143307`.
Независимая PC decrypt в RAM проверила source bundle, все preparation file pins,
candidate/previous digests, образы/11 module hashes, migration/DB/Redis/login
инварианты, Telegram/voice binding и сохранность Calendar profiles/keys.
Plaintext ключи и dump не записывались. DB dump/model/image payloads в пакет
не включены: для восстановления отдельно нужны ciphertext DB archives,
серверные образы и модель. Статус STAGED_CAPACITY_BLOCKED_NOT_INSTALL_READY,
installedFalse/install_readyFalse; исторические пакеты не перезаписывались.

## Следующая установка и проверка

1. Получить новое точное часовое разрешение: только пять файлов из таблицы,
   затем PR151/source6c5853d/candidateb556deb7/preparation7b12b4b9,
   fresh backup/restore/custody и живой замер Telegram. Без иных удалений,
   quota changes, merge, платных AI, Google writes и включения брифингов.
2. Заново проверить actual PR/CI/source/images/preparation/package pins и
   предшественник PR150: journals/runtime/control/audit/ledger/heartbeats.
   Старое наблюдение не заменяет новое; при незавершённой операции сначала
   reconciliation фактического результата, без повторного apply вслепую.
3. До exact unlinks проверить прежний stock proposal/protected set, names/sizes/SHA,
   PC AEAD proof не старше5минут и все5 full-restore proofs. Использовать текущие
   capacity/verify_backup/deployment.lock и fsynced retention operation interlocks.
   Сверить остальные35 архивов/latest/runtime. Журналы вручную не подменять.
4. Fresh capacity READY_WITHOUT_ROTATION; новый encrypted prebackup, полный
   isolated restore и независимая PC decrypt. После prebackup проверить запас
   для automatic apply и postbackup, не полагаться на нынешнюю оценку.
5. Создать exact install approval; использовать штатные prepare/inspect/install/
   postcheck/update interlocks. Одна попытка apply. После timeout/exit error
   проверить, работает ли exact target; если все штатные preconditions совпали,
   закрывать журналы только существующим reconcile. Не делать compose up вручную.
6. Проверить обе VERIFIED, five runtime images/revisions/policies, primary DB,
   source/lease/heartbeats; postbackup/full isolated restore/PC custody и новый
   installed recovery package. Ожидается38 архивов (40−5+3), но проверять
   фактический inventory, не подгонять его к числу.
7. Normal admission при необходимости открывать настоящим owner Telegram
   confirmation, без возобновления старых отменённых задач. Зафиксировать baseline
   личных записей/preferences/old UNCERTAIN. Один текстовый и один новый прямой
   voice вопрос «Какие задачи на завтрашний день?»: правильная дата Europe/Moscow
   на момент intake, один завершённый ответ, без save/picker/new record.
8. Сопоставить Telegram send→reply и server intake→ack/full SENT/queue→SENT;
   ASR/download/propose/audit/admission измерять отдельно. Только ограниченный
   privacy-filter вывод, без raw текста/секретов. Не складывать nested durations.
   Старые31s text/45s voice PR150 — сравнение образцов, не SLA. Завершить
   независимым read-only DONE replay с отключённым HTTP, без live restart.

Если выпуск не проходит проверки, сохранять данные/логи и остановить дальнейшие
действия. Migration hash и DB image совместимы с PR150, но это не автоматическое
разрешение rollback. Возврат требует отдельного exact разрешения, проверки новых
данных/bindings и штатного механизма; restore-over-primary не выполнять.

Общий этап3 остаётся частичным. Подготовка выпуска не закрывает память,
Decision Log, нагрузку и проактивность. После замера вернуться к общему маршруту,
не считать CI/idle probes доказательством быстрого живого ответа.

Private checkpoint `.runtime/pr151-release`.
[Точные metadata и proofs](../operations/PR151_PREPARATION_2026-12-07.json).
