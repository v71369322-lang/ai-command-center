# PR147 — сверка после включения компьютера

Проверка 5 декабря 2026, 09:00–09:04 МСК. Владелец сообщил «включил» после
отложенного на время выключения PC действия. Выполнены только свежая read-only
сверка и локальная проверка копий. Предыдущее часовое окно не продлевалось.

## Текущее состояние

Live PR146/ac8fc2d, deployment и activation VERIFIED. Пять прежних контейнеров
running, те же ID/image/start, restart0/noOOM; primary DB не заменена.
Audit и ledger PASS, OPEN141/recoveryFalse/actual4/reserved0/uncertain0.
Telegram heartbeat ready (12 секунд), voice IDLE (19 секунд). Эти heartbeat
не являются новым Telegram round-trip или проверкой распознавания речи.
В исторических одноразовых systemd units остаются failed-статусы; в просмотренном
окне journal новых записей нет. Они не выдаются за новые аварии работающих контейнеров.

Все43 архивных файла полностью совпадают по имени/размеру/SHA с прошлой сверкой;
latest backup_cc75220769e7448cb481938556fe87da.enc сохранён. Лимит512MiB,
used478090585B/free58780327B неизменны. MemAvailable5599032kB из8025552kB;
свободный диск10199609344B. Attention disabled, briefing profile events0.

PR147 open/unmerged: source60f6d442d1bfc6a103e07040695f9b7a95ab31c9,
baseac8fc2d, CI47426231357 SUCCESS повторно подтверждён. Предыдущие результаты
3612passed/1skipped/1warning не считаются повторным тестовым прогоном.
PR147 **не установлен и ещё не подготовлен на сервере**.

## Изменившееся ограничение

Свежий pg_dump в RAM10538639B; stock assumption21208350B/copy,
3copies+2097152Breserve требуют65722202B. Не хватает6941875B.
Один ранее предложенный файл освободил бы6823670B, что на118205B меньше нужного.
Поэтому прежний однофайловый план теперь нельзя выполнять даже после продления окна.
Штатный план предлагает ровно два eligible старых дубликата, не latest,
не current/previous и не newest-per-bundle:

| Файл в /home/acc-control/f30/state/backups/ | Байты | SHA-256 |
| --- | ---: | --- |
| backup_645863509630449b8d3ccac0b9810d96.enc | 6823670 | a7cec4af29b24f08f62bebaca606a54da78be1d361e3dc612e96b5e4af018d84 |
| backup_752a3a545654486cb856397bb6f5abdf.enc | 6854481 | 2590d69112a255828034fd1c4d9cfe3c509b4c5c975d1eb86a56f159c9d9aaa7 |

Итого13678151B (13.04MiB). Прогноз free72458478B, запас6736276B над текущим
расчётом. Это измеренный прогноз, не гарантия максимального размера будущих дампов.
Свежие capacity/per-file/quota/disk guards остаются обязательными.

Оба ciphertext сохранены в защищённом owner+SYSTEM каталоге PC:
`C:/Users/Zver/.codex/private-backups/jarvis-2/voice-questions-release-20261204-213507`.
Независимая расшифровка в RAM проверила schema1/bundle/date/dumpSHA/PGDMP обоих;
plaintext ключи и дампы не записывались. Полное isolated audit restore обоих
**не запускалось**. Серверные оригиналы сохранены.

## Следующее конкретное разрешение

Новое часовое окно: полный штатный isolated restore обоих перечисленных архивов
в одноразовом rootless PostgreSQL networknone (не primary), повторная проверка
PC custody/хешей, protected set/достаточности/пути/owner/mode/отсутствия ссылок;
exact action/version/expiry/proofs в журнал до удаления. Только при всех PASS
убрать ровно эти два серверных дубликата, оставить оригинальные байты на PC.
Остальные41 файл/latest/control/runtime должны остаться неизменными.
Затем продолжить build/prepare/inspect exact source60f6d44 и защищённый PC пакет.
Не устанавливать, не увеличивать лимит, не менять Google/Telegram/брифинги,
не запускать платные AI. Любое отличие или нехватка места — остановка, без третьего файла.

Восстановление архивных файлов: перед дальнейшими backup проверить PC SHA/size,
текущую quota/disk, вернуть исходные ciphertext под теми же именами отacc-control/0600,
без перезаписи отличающихся файлов и изменения latest.json. Это не восстановление
поверх primary DB. После других операций возможность копирования обратно требует
свежего расчёта. Полный протокол проверки — [предыдущий план](JARVIS_VOICE_QUESTIONS_CAPACITY_BLOCKED_2026-12-05.md);
его однофайловый объём и старое окно заменены только данным новым предложением,
которое **ещё не разрешено**.

Оператор не менял бизнес-данные. Build/prepare/apply/deletion/quota change0;
Google/Telegram test/paidAI/briefing activation0. Whole Stage3 остаётся частичным.
[Машиночитаемые результаты](../operations/PR147_RESUMED_2026-12-05.json).
