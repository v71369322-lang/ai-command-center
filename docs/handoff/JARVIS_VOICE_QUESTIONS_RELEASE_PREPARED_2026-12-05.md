# PR147 подготовлен; установка не выполнялась

5 декабря 2026, 09:08–09:16 МСК. Владелец разрешил новый час: проверить
восстановление двух exact архивов, удалить только эти серверные дубликаты,
подготовить PR147; без установки и платных AI. Записано новое окно
06:08:14–07:08:14UTC, не продление старого. Retention и preparation имеют
раздельные записи полномочий; deployment/quota activation/paid не разрешены.

## Готовый выпуск

- [Draft PR147](https://github.com/v71369322-lang/ai-command-center/pull/147), open/unmerged;
  зависит от PR146, не от main.
- Source `60f6d442d1bfc6a103e07040695f9b7a95ab31c9`.
- Base/live `ac8fc2de9f12b0d71935da9c2a8cab0cb0cf80a7`.
- Merge `f3486277a8b085a2e65ca4c18ffeab218f438c6c`, source/merge tree одинаковый:
  `f875cf9204d17068b30d148dc87dc13d9f949ec5`.
- App `sha256:c29845bcdf4d04fcfe3ea1b962d80e57f9995e5c0177c817a83903402cd9040b`.
- Speech `sha256:7760b7127e9ab23b36308abdf73f7c700d4c3180fa05ce08334577e7ddc0b496`.
- Candidate `5536464469c6ee2443c1518fb7e894a0e8d945a18f59af36d2baf2e3da363cd7`.
- Preparation `12cc65863f02caf7cb0338d7e1f09a739d55c97997c77cc5809eb26794207c7e`.
- Server candidate:
  `/home/acc-control/jarvis-voice-questions-60f6d44-release/candidate`.

Штатные assistant prepare/inspect PASS: ASSISTANT_CANDIDATE_INSPECTED,
STAGED_NOT_ACTIVATED. Migration hash совпал с live. Прежние model/Calendar
profiles, ключи и возможности сохранены, только source binding изменён.
Новых сервисов/моделей/внешних прав нет. Active quota512MiB сохранена.

Encrypted prepared-package.enc:2965460B,
SHA256 `88e756082723f14d39d7650a3a1464594ff56bcd78485effb665f35d2fc8e4ba`.
Защищённая PC копия owner+SYSTEM:
`C:/Users/Zver/.codex/private-backups/jarvis-2/voice-questions-release-20261204-213507`.
Независимая расшифровка в RAM проверила source bundle, candidate/preparation
digest и каждый подготовленный файл, прежние model/Calendar profiles/keys.
Ключи и plaintext не записаны. Пакет содержит exact source/configuration/proofs;
DB dump, payload моделей и образы в него не включены. Образы сохранены на VPS.
Это подготовленный пакет, не installed recovery или новый свежий DB backup.

## Разрешённое освобождение места завершено

Перед действием проверены fresh runtime/CI/control/stock inventory/capacity.
Для обоих старых архивов полный штатный restore_check подтвердил
VERIFIED_DISPOSABLE/audit_anchor_verified/primary_modifiedFalse. Использовались
новые rootless PostgreSQL networknone, без портов, tmpfs512MiB/memory1GiB,
final TCP127.0.0.1 readiness. Оба disposable target удалены штатным finally.

Убраны только серверные дубликаты в `/home/acc-control/f30/state/backups/`:

| Файл | Байты | SHA-256 |
| --- | ---: | --- |
| backup_645863509630449b8d3ccac0b9810d96.enc | 6823670 | a7cec4af29b24f08f62bebaca606a54da78be1d361e3dc612e96b5e4af018d84 |
| backup_752a3a545654486cb856397bb6f5abdf.enc | 6854481 | 2590d69112a255828034fd1c4d9cfe3c509b4c5c975d1eb86a56f159c9d9aaa7 |

Освобождено13678151B (13.04MiB). Оригинальные ciphertext сохранены на PC,
ACL/size/SHA/AEAD/header/bundle/date/dumpSHA/PGDMP перепроверены непосредственно
перед удалением. Stock protected set исключал оба файла; latest/current/previous/
newest-per-bundle не затронуты. Под exclusive deployment.lock перед unlink
записан отдельный fsynced exact INTENT с действующим owner scope и proofs;
после каждого unlink прогресс сохранён. Итог retention-operation VERIFIED.
Это операторский журнал отдельного разрешённого действия: deployment/activation
journals не подменялись. Оставшиеся41 архив byte/SHA неизменны, latest.json тот же.

Quota512MiB/used464412434B/free72458478B (69.10MiB). Штатный fresh measured
3-copy forecast READY_WITHOUT_ROTATION; дополнительно удалять ничего не нужно.
Это запас на основе свежего RAM dump и коэффициента2 плюс2MiB, не гарантия
трёх максимальных дампов. Per-dump/quota/disk guards остаются, перед установкой
требуется новый расчёт. Новый серверный DB архив на этом этапе не создавался.

Восстановление снятых файлов: проверить private PC ciphertext SHA/size,
current quota/disk; вернуть те же байты под теми же именами отacc-control/0600,
без перезаписи отличающихся файлов и изменения latest.json. При неизменных
остальных файлах used вернётся478090585B. После новых backup сначала пересчитать
место. Это возврат архивных файлов, не restore-over-primary и не rollback приложения.

## Финальная проверка и ограничения

В09:15МСК live по-прежнему PR146/ac8fc2d, bundle039d691d, deployment и activation
VERIFIED. Пять прежних ID/image/start, running/restart0/noOOM, та же primary DB.
Audit+ledger PASS, OPEN141/recoveryFalse/actual4/reserved0/uncertain0.
Fresh Telegramready/voiceIDLE, attention unchanged/off, briefing profile events0.
Rootless Docker journal за окно:27записей priority6, OOM mentions0;
disposable targets отсутствуют, работают только пять intended acc-f23 служб.
Это проверка здоровья служб, не новый Telegram round-trip, ASR или phone acceptance.

CI47426231357 SUCCESS для exact head/merge повторно сверён в09:16МСК:
3612passed/1skipped/1warning, все46 новых случаев включены. Это прежний полный
прогон, не повторный запуск; локальные/пересекающиеся наборы не складываются.
Ранее отмеченные предупреждения и rootful-vs-rootless ограничения CI сохраняются.
Два выполненных здесь rootless restore — отдельное подтверждение восстановления,
не post-install acceptance нового приложения.

Первый операторский build wrapper остановился до clone/build из-за CRLF в shell
файле. После сверки отсутствия source/images исправлены только line endings,
исходный лог сохранён; bounded повтор сборки завершён с точными source labels.
Application source/CI и live при этом не менялись. Ошибка не скрывается как PASS.

Apply0, Google requests/writes0, Telegram tests/messages0, paidAI0, briefing
activation0. Запрос владельца №131179625 не удалялся и не исправлялся автоматически.
Whole Stage3 остаётся частичным. Документационная ветка — не application source.

## Следующий этап требует отдельного разрешения установки

Для указанного exact candidate/preparation: новая fresh reconciliation/capacity,
свежий encrypted backup и полный isolated restore/PC custody, stock exact approval/
install/postcheck. При потере ответа сначала сверить фактическое состояние;
не повторять apply, если target уже работает. Reconcile только штатный при всех
preconditions. Откат лишь при подтверждённой совместимости данных.

После разрешённой установки проверить в Telegram голосовой вопрос
«Какие задачи на завтрашний день?»: ответ без save/project picker и без новой
задачи; проверить повтор/перезапуск и сохранение подтверждения для новых записей.
Google writes/paid AI/briefing activation этим планом не разрешены.
Не объявлять голосовое исправление доступным до реальной установки и acceptance.

[Машиночитаемые pins, проверки и объём действия](../operations/PR147_PREPARED_2026-12-05.json).
Private operator checkpoint: `.runtime/voice-questions-release`, включая отдельные
retention authorization/journal/restore proof и release-context/preparation receipts.
