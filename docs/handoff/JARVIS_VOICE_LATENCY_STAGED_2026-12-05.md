# PR148: кандидат подготовлен, установка заблокирована квотой резервных копий

Позднее владелец отдельно разрешил четыре exact удаления: они завершены,
финальная подготовка PASS. [Текущее состояние](JARVIS_VOICE_LATENCY_PREPARED_2026-12-05.md).
Ниже сохранён исторический capacity-blocked checkpoint и его прежние границы.

5 декабря 2026, 19:06–19:18 МСК. Владелец «Делай» подтвердил предложенный этап:
подготовка выпуска PR148 и проверка VPS/места для резервных копий перед установкой.
Новое ограниченное окно подготовки: 16:06:14–17:06:14 UTC. Это не продление прежнего
install/retention разрешения. Удаление архивов, изменение квоты, установка, merge,
платные вызовы, операции Google и тестовые сообщения Telegram не разрешались.

## Точный кандидат

- [Draft PR148](https://github.com/v71369322-lang/ai-command-center/pull/148), open/unmerged.
- Source `ad91ec0dd792fa2541029fa1b0d97cf036addd9e`.
- База и действующий source `60f6d442d1bfc6a103e07040695f9b7a95ab31c9` — PR147.
- Merge-ref `96ff8d732bd81880c60d766e5636f877bfab0cce`, дерево source/merge
  `8f63a96cd9d32ede67a94a562525fd08303c44c4`.
- Повторно подтверждён CI47534015439 SUCCESS: 3634passed/1skipped/2warnings.
  Это тот же полный прогон; infra/speech/local наборы к нему не прибавляются.
- App `sha256:73aaf0bff98382a66152cbb1b9d409fe15f12da7320bc997b85bc2f11a6012c8`.
- Speech `sha256:6fe49fe1bc41ec522cc07cbe61d4efda11302b9d74b8b45cbe1abcd3b7c6032c`.
- Candidate `6fa407261e958732d50c5aad7ff3aeab6e994f129f18c21d00e9ce6fc2700b77`.
- Preparation `a65ad6e725d223a25fc993f9b8a66113b3d9bd3c474dcf75663df2cb79f61495`.
- Каталог `/home/acc-control/jarvis-voice-latency-ad91ec0-release/candidate`.

Образы действительно собраны из точного source с соответствующими revision labels.
Штатные assistant prepare/inspect завершены: ASSISTANT_CANDIDATE_INSPECTED,
STAGED_NOT_ACTIVATED. Нет activation journal или install authorization кандидата.
Migration hash, DB/Redis images, owner login, модель и голосовой профиль сохранены.
Calendar read/write profiles и сами ключи совпадают с текущими, кроме source binding.
Новых моделей, прав, сервисов и сетевых подключений интеграций нет.

## Защищённый пакет для проверки

`release-review.enc`: 3015778 байт, SHA256
`7d77665dbedf34b05b065f26f35bef226648c242c6bc7cb09e4426b04c883cf4`.

Сохранён на VPS и в отдельном защищённом каталоге ПК:
`C:/Users/Zver/.codex/private-backups/jarvis-2/voice-reply-latency-release-20261205-160614`.
ACL разрешает доступ только владельцу и SYSTEM. Независимая локальная расшифровка
в RAM проверила source bundle, candidate/preparation digest, каждый подготовленный
файл, прежний голосовой профиль и Calendar profiles/keys. Ключи и plaintext dump
не записывались в файлы и не выводились. Пакет не содержит DB dump, образов или
payload модели; образы находятся на VPS. Это не доказательство offsite RPO/RTO.

Статус пакета намеренно **STAGED_CAPACITY_BLOCKED_NOT_INSTALL_READY**. Он содержит
точный кандидат и доказательства, но не разрешение установки. Ограничения stock
backup writer/prepare/inspect/approval/install/postcheck не ослаблялись.

## Реальный блокер и точное предложение

Квота 512 МиБ сохранена: занято496559467B, свободно40311445B (38.44 МиБ).
Последний RAM-only pg_dump10767178B. Штатный forecast с двукратной оценкой роста,
65536B допуска на копию и общим запасом2МиБ требует67093436B (63.99 МиБ) на3копии.
Это измеренная оценка, не гарантия трёх максимальных дампов. Файловая система
имеет около10ГиБ свободного места; ограничение относится к квоте backup storage.

Stock inspect предложил только следующие четыре старые, не защищённые копии:

| Файл в `/home/acc-control/f30/state/backups/` | Байты | SHA256 |
| --- | ---: | --- |
| backup_3f20391c56be4d10a3ab3159fb7393c1.enc | 6866459 | 1ceb9a3c8fc63b785c19da0a99368cfff176054aee512e581319567908669da6 |
| backup_176f41f97c574a77be6df256c038016a.enc | 6910964 | b2317b577eb91f4b3ac379d64a46e218ca5f3c9c82e34e845e00ab599f9bd9c8 |
| backup_663995995a404ea1bc8f700c4e774d6a.enc | 6924440 | 685b3b3f86532ce290a6276ffc176773a67c3bcd3b691d0f0932378d6ad689da |
| backup_57f41c096a2f4e02b45363d130416918.enc | 7492259 | 857101e07b57fb65ece8a0ab7a087dc2da85babadf02c9b2915553393ff01b1c |

Всего28194122B (26.89МиБ); расчётный свободный остаток после отдельно разрешённого
удаления —68505567B (65.33МиБ), сохранится40серверных архивов. Latest, current,
previous и newest-per-bundle исключены штатным алгоритмом. Ничего не удалено.

Все4оригинальных ciphertext скопированы в указанный каталог ПК. На ПК отдельно
проверены size/SHA/AEAD/header/bundle/date/dumpSHA/PGDMP. Для каждого выполнен полный
штатный restore_check с audit anchor и блокировкой admission в новом rootless
PostgreSQL: networknone, без портов, tmpfs512МиБ, memory1ГиБ, TCP127.0.0.1 readiness.
Все4 VERIFIED_DISPOSABLE, primary_modifiedFalse; временные контейнеры удалены.
Ресурсный wrapper повторяет ранее проверенные параметры disposable restore;
проверка содержимого, audit и изоляции не заменена mock или отключёнными guards.

Восстановление файлов после возможного снятия дубликатов: сверить текущую quota
и SHA/size на ПК, вернуть те же ciphertext под теми же именами отacc-control/0600,
не перезаписывая отличающиеся файлы и не меняя latest.json. Это возврат архивных
файлов, не восстановление поверх основной БД. После новых backup сначала
пересчитать доступное место.

## Финальная сверка

16:16UTC: PR147 остаётся действующим, deployment/activation VERIFIED. Те же5ID,
images/start, running/restart0/noOOM, та же primary DB. Audit и ledger PASS,
OPEN144/recoveryFalse/actual4/reserved0/uncertain0. Telegram ready и voice IDLE
со свежими heartbeat. Attention без изменений/off, briefing profile events0.
Rootless runtime policy проверена; developer worker/broker/watchdog остановлены.
Все44архива byte/SHA неизменны, latest тот же; временных restore targets нет.
Исторические failed systemd units не очищались и не перезапускались; в их
журналах за прочитанное окно новых записей нет. Живой Telegram round-trip здесь
не выполнялся; реальная скорость PR148 пока не измерена.

Два локальных операторских guard требовали поправки: projection activation
использовал неверные имена полей (нужен target), lookup TAR — Windows separators
и корневые относительные пути. Остановки произошли при чтении/проверке; source,
контейнеры, файлы архивов и журналы deployment не исправлялись ради PASS.
Исходная проекция сохранена, тот же ciphertext затем успешно проверен.

## Следующее конкретное разрешение

Нужно новое часовое разрешение удалить **только четыре серверных дубликата из
таблицы** и завершить подготовку этого exact кандидата, без установки/платных AI.
До удаления заново сверить CI/live/control/inventory/capacity, custody ПК и proofs.
Если stock предлагает иной список или изменились pins — не расширять действие.
Удаление выполняется под deployment.lock с отдельным fsynced INTENT/прогрессом/
VERIFIED journal и точным сроком. Deployment/activation journals не подменять.
Остальные40архивов/latest/квоту сохранить. Нынешнее окно подготовки не даёт прав
на это действие и не продлевается автоматически.

Образы и кандидат повторно не собирать и prepare не перезапускать. После разрешённого
действия выполнить stock fresh capacity/inspect и экспорт пакета READY, сохранив
нынешний capacity-blocked checkpoint. Только затем отдельное разрешение exact
установки, свежие backup/isolated restore/PC custody и штатные install/postcheck.
При ошибке apply сначала читать фактическое состояние, не повторять установку.

Apply/deletions/quota changes/Google/Telegram tests/paid/briefing activation0.
Общий этап3 остаётся частичным. Другие проекты и VPS206.223.246.79 не затронуты.
[Машиночитаемые pins, список и proofs](../operations/PR148_PREPARATION_2026-12-05.json).
Private checkpoint: `.runtime/voice-reply-latency-release`.
