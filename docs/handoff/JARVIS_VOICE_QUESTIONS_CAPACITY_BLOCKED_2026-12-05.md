# PR147 — подготовка остановлена до build: недостаточно backup capacity

Свежая read-only сверка **5декабря00:40:36МСК /4декабря21:40:36UTC**.
Владелец «делай» разрешил подготовку exact PR147/source60f6d44. Новый bounded
scope00:35:07–01:35:07МСК (21:35:07–22:35:07UTC), только reconciliation/capacity/
подготовительные действия при PASS. Apply/удаления/quota activation/Google/Telegram
tests/paid/briefings запрещены. Старые окна PR146 не использовались.

## Что проверено

- [Draft PR147](https://github.com/v71369322-lang/ai-command-center/pull/147), open/unmerged,
  source `60f6d442d1bfc6a103e07040695f9b7a95ab31c9`, base PR146/ac8fc2d.
- CI47426231357 SUCCESS3612passed/1skipped/1warning повторно подтверждён.
  Mergef348627/tree f875cf9 идентичны source после fetch; source не изменён.
- Live PR146/ac8fc2d, bundle039d691d, deployment и activation VERIFIED.
  Пять прежних контейнеров api/telegram/voice/db/redis running/noOOM/restart0,
  те же ID/image/start после подготовки. Та же primary DB; audit/ledgerPASS,
  OPEN141/recoveryFalse/actual4/reserved0/uncertain0. Telegramready/voiceIDLE свежие.
- Все43архива byte/SHA сохранены, latest и текущая/предыдущая версии не менялись.
  Новых DB архивов0, build0, prepare0, apply0, удалений0, quota change0.
- Пользовательские данные/настройки не изменялись оператором. Attention unchanged/off,
  personal briefing profile events0. Google0/Telegram messages0/paidAI0.
  Запрос владельца №131179625 не исправлялся/не удалялся.

## Реальный blocker

Штатный512MiB лимит: used478090585B/free58780327B (56.1MiB).
Свежий pg_dump в RAM10349248B; исходный dump на диск не писался.
Stock forecast:20829568B/copy (2×(fresh+65536)),3copies+2097152reserve требуют
**64585856B** (61.6MiB). Не хватает **5805529B** (5.54MiB).
Это измеренный запас роста, не гарантия для3максимальных64MiB дампов; фактические
per-dump/quota/disk guards остаются. Внешнего source/image build до решения нет.

`backup_capacity.inspect` вернул **EXACT_ROTATION_PROPOSED**, не READY_WITHOUT_ROTATION.
Предложен минимальный один старый дубликат; сохраняются latest, все current/
previous backups и newest backup каждого bundle. Удаление пока не разрешено.

## Конкретный ресурс для отдельного согласования

Только серверный файл:
`/home/acc-control/f30/state/backups/backup_645863509630449b8d3ccac0b9810d96.enc`.

- Размер6823670B (6.51MiB), created28ноября14:52:20UTC.
- Cipher SHA256 `a7cec4af29b24f08f62bebaca606a54da78be1d361e3dc612e96b5e4af018d84`.
- Historical bundle `788296d4d3cadff54c384ebade21c2e6d6948ebd69b0779bb111b39412038ad9`.
- Это не latest/current/previous/newest-per-bundle; stock protected list исключает его.
- После одного предлагаемого удаления:65603997Bfree vs64585856Brequired,
  margin1018141B. Перед действием нужен новый точный расчёт: небольшой запас
  не даёт разрешения удалить второй файл, если база подрастёт.

Оригинальная шифрованная копия уже на PC:
`C:/Users/Zver/.codex/private-backups/jarvis-2/voice-questions-release-20261204-213507/backup_645863509630449b8d3ccac0b9810d96.enc`.
Папка только owner+SYSTEM, ciphertext size/SHA совпали; независимый DPAPI-key
decrypt проверил schema1, bundle/date, dumpSHA и PGDMP header. Plaintext key/dump
не записаны. **Полный audit restore именно этого старого архива пока не выполнялся**;
checksum не выдаётся за successful restore. Оригинал на сервере всё ещё цел.

## Предлагаемое новое ограниченное действие — ещё не разрешено

После нового owner confirmation, в отдельном часовом окне:

1. Свежая read-only сверка live/source/CI/43archives/quota/stock protected set/
   размеров/хешей и достаточности ровно этого удаления. При отличиях — остановиться.
2. Полный штатный isolated audit restore указанного архива: новый rootless
   PostgreSQL networknone/tmpfs512MiB/memory1GiB, без restore-over-primary;
   подтвердить audit anchor, primary_modifiedFalse и удаление только disposable target.
3. До удаления перепроверить owner+SYSTEM PC custody, ciphertext/header/dump hashes
   и исходный server файл, size/hash/private owner/no-symlink/no-hardlink/path bounds.
   Записать exact owner action/version/expiry/proof journal. Не менять deployment/
   activation journals, latest.json или иные резервные файлы.
4. Только при всех PASS убрать **только названный серверный дубликат**, проверенную
   PC копию сохранить. Quota512MiB неизменна. На VPS останутся42старых архивных файла;
   история этого файла не теряется, так как его оригинальные байты сохранены на PC.
5. Проверить прочие42size/SHA/latest/runtime/control без изменений, новый capacityPASS.
   Затем продолжить exact PR147 source/image build/prepare/inspect/защищённый PC пакет.
   **Не apply**, не Google/Telegram live test, не paid/брифинги/новые права.

## Восстановление серверного архива

До дальнейших DB backups исходная схема обратима: перепроверить PC SHA/size,
владелец/режим/ключ,512MiB quota и свободный диск; вернуть те же шифрованные байты
под прежнее имя в этот же private backups directory отacc-control/0600. Не
перезаписывать существующий файл с иным содержимым и не менять latest.json.
Проверить AEAD/header/dumpSHA и весь inventory; used должен вернуться478090585B
при неизменных остальных файлах. Позднее quota/disk пересчитываются заново;
не обещать безусловную копию обратно после других выпусков. Это восстановление
архивного файла, **не откат приложения и не восстановление поверх primary DB**.

Альтернатива — увеличение quota только через отдельно рассмотренный source/CI/
release: текущая quota — release constant. Горячая подмена константы, обход
pinning или перенос файла за пределы лимита без согласования не допускаются.

[Машиночитаемые доказательства и exact proposal](../operations/PR147_CAPACITY_BLOCKED_2026-12-05.json).
Private helpers/исходные snapshots: `.runtime/voice-questions-release` (не Git).
Исходный release source bundle готов локально, но серверная candidate/preparation
ещё не созданы. Отчётная ветка `codex/voice-read-questions-release` отe7b3a75 —
documentation-only, не application source60f6d44. Этап3 остаётся частичным.
