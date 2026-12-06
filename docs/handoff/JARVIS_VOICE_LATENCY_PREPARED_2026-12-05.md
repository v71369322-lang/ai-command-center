# PR148: выпуск подготовлен, установка не выполнялась

Позднее владелец отдельно разрешил exact установку PR148: она завершена,
text acceptance PASS, fresh voice ещё ожидается.
[Текущее установленное состояние](JARVIS_VOICE_LATENCY_INSTALLED_2026-12-05.md).
Ниже сохранён исторический подготовленный пакет и границы прежнего разрешения.

5 декабря 2026. Владелец отдельно разрешил на новый час удалить только четыре
серверных дубликата из согласованного списка и завершить подготовку PR148.
Новое окно17:24:45–18:24:45UTC. Предыдущее окно16:06:14–17:06:14 не продлевалось.
Установка, merge, изменение квоты, платные AI, Google и включение брифингов
этим разрешением не покрываются.

## Точный готовый выпуск

- [Draft PR148](https://github.com/v71369322-lang/ai-command-center/pull/148), open/unmerged.
- Source `ad91ec0dd792fa2541029fa1b0d97cf036addd9e`.
- База и действующий source `60f6d442d1bfc6a103e07040695f9b7a95ab31c9` — PR147.
- Merge-ref `96ff8d732bd81880c60d766e5636f877bfab0cce`, дерево source/merge
  `8f63a96cd9d32ede67a94a562525fd08303c44c4`.
- CI47534015439 SUCCESS повторно подтверждён:3634passed/1skipped/2warnings.
  Это тот же полный прогон; пересекающиеся infra/speech/local наборы не складываются.
- App `sha256:73aaf0bff98382a66152cbb1b9d409fe15f12da7320bc997b85bc2f11a6012c8`.
- Speech `sha256:6fe49fe1bc41ec522cc07cbe61d4efda11302b9d74b8b45cbe1abcd3b7c6032c`.
- Candidate `6fa407261e958732d50c5aad7ff3aeab6e994f129f18c21d00e9ce6fc2700b77`.
- Preparation `a65ad6e725d223a25fc993f9b8a66113b3d9bd3c474dcf75663df2cb79f61495`.
- Серверный каталог `/home/acc-control/jarvis-voice-latency-ad91ec0-release/candidate`.

Повторная сборка и prepare не выполнялись: использован прежний точный кандидат.
Stock inspect/source/image checks PASS. Migration hash, DB/Redis images, owner
login, голосовая модель и профиль, Calendar profiles/keys сохранены. Изменён
только предусмотренный source binding. Новых прав или активных сервисов нет.

## Четыре разрешённых дубликата удалены

Перед действием заново проверены runtime/journals/control/audit/ledger/CI,
штатный capacity proposal, protected set и независимые PC ciphertext/AEAD/header/
dump checks. Список stock остался тем же. Полные проверки восстановления этих
же байтов ранее прошли для всех4 в rootless/networkless disposable PostgreSQL,
с audit anchor, admission interlock и удалением временных targets; они не выдаются
за четыре новых запуска в этом окне.

Удалены только следующие файлы из `/home/acc-control/f30/state/backups/`:

| Файл | Байты | SHA256 |
| --- | ---: | --- |
| backup_3f20391c56be4d10a3ab3159fb7393c1.enc | 6866459 | 1ceb9a3c8fc63b785c19da0a99368cfff176054aee512e581319567908669da6 |
| backup_176f41f97c574a77be6df256c038016a.enc | 6910964 | b2317b577eb91f4b3ac379d64a46e218ca5f3c9c82e34e845e00ab599f9bd9c8 |
| backup_663995995a404ea1bc8f700c4e774d6a.enc | 6924440 | 685b3b3f86532ce290a6276ffc176773a67c3bcd3b691d0f0932378d6ad689da |
| backup_57f41c096a2f4e02b45363d130416918.enc | 7492259 | 857101e07b57fb65ece8a0ab7a087dc2da85babadf02c9b2915553393ff01b1c |

Под deployment.lock проверены custody/path/type/nlink/size/SHA, runtime и неизменные
журналы. До первого unlink записан отдельный fsynced INTENT, после каждого файла —
прогресс с fsync directory. Retention operation VERIFIED17:26:52UTC. Deployment и
activation journals не подменялись. Остальные40архивов/latest byte/SHA неизменны.

Освобождено28194122B (26.89МиБ). Квота512МиБ не менялась: used468365345B,
free68505567B (65.33МиБ). Финальный stock fresh forecast READY_WITHOUT_ROTATION:
RAM dump10793227B, required67249730B (64.13МиБ) для3копий с коэффициентом2,
65536B допуска на копию и общим резервом2МиБ. Это оценка, не гарантия размера
будущих максимальных dump. Перед установкой нужен новый расчёт и свежий backup.

Все4снятых ciphertext сохранены в private PC каталоге, повторно локально проверены.
Для возврата: сначала сверить текущую quota/disk и size/SHA ПК, вернуть те же байты
под теми же именами отacc-control/0600, не перезаписывая отличающиеся файлы и не
меняя latest. Это возврат архивных файлов, не restore-over-primary.

## Финальный пакет и независимая копия

`prepared-package.enc`:3015931B, SHA256
`cce1d1dcefe03f1a8bdd62078c5dcaceefad1c91dbd8755361542590e4b95587`.
Статус PREPARED_NOT_INSTALLED. Пакет находится на VPS и на ПК:
`C:/Users/Zver/.codex/private-backups/jarvis-2/voice-reply-latency-release-20261205-160614`.

Локальная независимая расшифровка в RAM проверила source bundle, candidate/
preparation digest, каждый подготовленный файл, голосовой профиль и Calendar
profiles/keys. ACL каталога и файлов — только владелец и SYSTEM. Plaintext ключи
и dump не записывались и не выводились. DB dump, образы и payload модели в пакет
не входят; source/configuration/proofs включены, образы сохранены на VPS.
Это не offsite RPO/RTO и не новый свежий DB backup.

Прежний capacity-blocked `release-review.enc` сохранён отдельно без изменения.
Первый локальный verifier финального пакета остановился: старая схема внешних
metadata не содержала preparation_digest. После повторного stock inspect туда
добавлен фактический pin; candidate и ciphertext не изменились, ни одна проверка
digest не отключалась. Повторная полная PC проверка PASS.

## Сохранившееся рабочее состояние

17:29UTC: live по-прежнему PR147/60f6d44, deployment/activation VERIFIED, прежние
5ID/images/start/primaryDB, running/restart0/noOOM. Rootless runtime policy PASS,
developer worker/broker/watchdog остановлены, disposable restore targets отсутствуют.
Audit+ledger PASS, OPEN144/recoveryFalse/actual4/reserved0/uncertain0. Telegram ready,
voice IDLE, heartbeat свежие. Attention unchanged/off, briefing profile events0.
Источник приложения не менялся в этом этапе. Apply0/Google0/Telegram tests0/paid0.
Новая дата и скорость PR148 пока недоступны на сервере и не проверялись вживую.
Общий этап3 остаётся частичным; другие проекты и VPS206.223.246.79 не затронуты.

## Следующий этап — отдельное разрешение установки

Для перечисленного exact candidate/preparation нужен новый часовой grant установки
и проверки Telegram. Сначала fresh read-only live/CI/source/images/capacity, затем
свежий encrypted backup, полный isolated restore и PC custody. Далее только штатные
exact approval/install/postcheck, post-backup/restore и проверяемый recovery package.
Не удалять дополнительные архивы, не менять квоту и не включать paid AI/Google
writes/briefings. Платёжные вызовы и возможности AI-разработчика не активировать.

При потере ответа apply сначала сверить journals/runtime. Если exact target уже
работает, не повторять apply; только штатный reconcile при всех точных preconditions.
Откат — лишь при подтверждённой совместимости данных. Установка не разрешается
успешной подготовкой или истекающим окном retention.

Private checkpoint: `.runtime/voice-reply-latency-release`; новые отдельные
retention-authorization.json/completion-scope.json и prepared-final-state.json.
Исходный approved_until в release-context остаётся историческим; это не install
authority. Новая установка всегда читает свой свежий exact owner grant.
[Машиночитаемые pins, журнал, capacity и proofs](../operations/PR148_PREPARED_2026-12-05.json).
