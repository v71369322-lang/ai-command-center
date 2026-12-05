# PR147: реальный голосовой вопрос проверен

5 декабря 2026, 17:30–17:36 МСК. Владелец сообщил «Готово» после отправки
нового голосового. Проверка продолжена в действующем installation/acceptance
окне13:52:09–14:52:09UTC; окно не продлевалось. Нового deployment, paid AI,
Google requests/writes, briefing activation, расширения прав и удаления данных нет.

## Результат

Новое прямое owner voice сообщение №131179633, без forward_origin, прошло
существующую авторизацию и локальный offline ASR. Проверенная расшифровка
совпала с фразой «Какие задачи на завтрашний день?». Один source/proposal-bound
QUEUED и один COMPLETED/answered; исходный voice intake остаётся DONE.
Reply SENT, без save keyboard и project picker. Новая личная задача или запись
в очереди планирования не создана. Сохранение самого оригинального voice intake
как источника — ожидаемое поведение, не новая задача.

Первичное подтверждение получения:15.753s, полный ответ:43.414s от server intake
до observed SENT. Это одна реальная короткая голосовая, не phone/batch SLA,
не оценка точности длинной речи или пунктуации. Задержка остаётся доработкой.
Платная planning/coding модель не вызывалась; offline ASR действительно работал.

Ответ увиден в реальном owner Telegram Web и совпал с отдельным read-only render
текущих записей. Все personal records/projects/priorities/deadlines/efforts и
старые UNCERTAIN deliveries имеют исходные fingerprints, counts_delta0,
personal_inbox_record_created0. Audit+ledger PASS, OPEN144/recoveryFalse/4/0/0.

Первый одновременный с приёмом голоса probe остановился на проверке совпадения
fingerprints. Diff того снимка не сохранён, причина не доказана. Данные и baseline
не исправлялись; добавлена только диагностическая запись при повторном отказе.
Следующий полный final probe прошёл с fingerprint_changes[] и прежними строгими
проверками. Первый отказ не считается успешной проверкой.

Независимый новый процесс выполнил существующий DONE query путь в настоящей
REPEATABLE READ/READ ONLY транзакции. Повторный ответ не появился: new updates/
deliveries/audit events/provider calls0, original DONE intake unchanged.
Работающие службы не перезапускались ради этого теста; process-level replay
не выдаётся за отдельный live service restart. CI restart evidence остаётся отдельным.

## Состояние выпуска и восстановление

По состоянию17:34МСК exact source60f6d442d1bfc6a103e07040695f9b7a95ab31c9,
bundle5536464469c6ee2443c1518fb7e894a0e8d945a18f59af36d2baf2e3da363cd7,
preparation12cc65863f02caf7cb0338d7e1f09a739d55c97997c77cc5809eb26794207c7e.
Deployment/activation VERIFIED; прежние пять ID/image/start после apply, noOOM/
restart0, та же primary DB, Telegramready/voiceIDLE свежие. Все41 старых архива
сохранены+3 установочных, quota512MiB unchanged/free40311445B. Новых архивов,
удалений, apply или reconcile на этом продолжении0. Pre/post полные isolated
restore и независимые PC decrypt proofs предыдущего шага остаются действительными.

PR147 open/unmerged, exact head/base/merge и CI47426231357 SUCCESS повторно
сверены в17:30МСК. Source/merge tree f875cf9 идентичны; application source не менялся.
3612passed/1skipped/1warning — прежний CI, не новый прогон и не сумма наборов.

Создан отдельный полный installed-recovery.enc, не перезаписывающий предыдущий
checkpoint с pending voice. Размер2973352B, SHA256
`243ed57a335e9c567396b9b43c78638a0cded6326c8e0d52acbc3a433822663f`.
Meta voice_acceptance_completeTrue. Защищённая owner+SYSTEM PC копия независимо
расшифрована: source/all prepared pins, оба VERIFIED journals, полная voice
acceptance и DONE replay, прежние voice/Calendar profiles/keys проверены.
Plaintext ключи/SQL dump не записаны. DB backups хранятся отдельно, image/model
payloads не включены. Это не заявление о доказанных RPO/RTO или автоматический rollback.

## Что остаётся

Известная неточность даты в заголовке «на завтра» сохраняется: сегодня05.12
показывается в шапке вместо06.12. Фильтр today+1 проверен отдельно; данные/Google
не изменялись. Совпадение render не является подтверждением правильности шапки.
Далее нужен локальный ограниченный repair даты и задержки очереди, затем exact CI/
release approval для новой версии. Здесь установленный60f6d44 не подменялся.
Whole Stage3 остаётся частичным; general NLP и остальные этапы не объявлены готовыми.

[Установка, разрешение, backup/reconcile и ограничения](JARVIS_VOICE_QUESTIONS_INSTALLED_2026-12-05.md).
[Текущие проверяемые результаты](../operations/PR147_VOICE_ACCEPTANCE_2026-12-05.json).
Private operator checkpoint: `.runtime/voice-questions-release`; protected PC
directory указан в предыдущем installation handoff.
