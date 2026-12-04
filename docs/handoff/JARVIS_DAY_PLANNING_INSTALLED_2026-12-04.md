# PR146 — установлен, планы дня и недели проверены в Telegram

Финальная серверная проверка **4 декабря10:49:23UTC /13:49:23МСК**.
Новое exact разрешение владельца «делай» после конкретного подготовленного
пакета:10:22:31–11:22:31UTC, одна установка, pre/post backup+isolated restore,
owner Telegram UI, максимум3публичных теста и Google только чтение.
Платные AI, Google writes, merge, брифинги, очистка/quota/access changes не разрешены.
Все серверные действия завершены в этом окне, без продления прежнего prep grant.

## Точная версия

- [Draft PR146](https://github.com/v71369322-lang/ai-command-center/pull/146), open/unmerged.
- Source `ac8fc2de9f12b0d71935da9c2a8cab0cb0cf80a7`.
- Candidate `039d691d9c403ebab4c5c0e9d59800dd52617617d7310bd0b5153194172c5ede`.
- Preparation `33e1c73fb450cc697e2897c764eca0870ebee1f5b658d9bcac151c87615e2ac4`.
- Directory `/home/acc-control/jarvis-day-planning-ac8fc2d-release/candidate`.
- App `sha256:d96ec4efb64b1d4a2e6de5a0111279b23530a4974c411c69f6f6b1558c7e933a`.
- Speech `sha256:539dd50950209be303aad8f1c1a1b7188ff1dacf2263fd26311cabf48eec31ed`.
- CI47308167662 SUCCESS3566passed/1skipped/2warnings, all38new cases;
  source/merge36842fa/treecd25d2b повторно сверены. Documentation-only HEAD
  отчёта не является application source и не заменяет эти pins.

Физические SHA256 модулей в Telegram контейнере совпали с Git source:
personal_day_plan `13c42e66e53490ee4988c1e191bdac92ced65d6de57ba5d6cee5e5cc126dae98`,
telegram_agenda `dbc75d6b740fb34a0c676a943608f5999951a0894e997062e35df0cc73f93eae`.
Assistant-only entrypoint и read recovery PR145 также проверены в контейнере.

## Установка и штатное завершение журналов

**Один apply, exit1**, safe error_type RuntimeError. На read-only сверке точный
target уже работал:5контейнеров running/noOOM/restart0, та же primary DB,
Telegramready, настоящий voicePAUSED, audit/ledgerPASS, admission halted140.
Остались deployment INTENT и activation DEPLOYMENT_ATTEMPTED. Apply не повторялся.

Один существующий stock reconcile с теми же source/candidate/preparation/expiry,
полными preflight/postcheck под deployment lock и ожиданием настоящего PAUSED
heartbeat: PASS. Исходная строгая heartbeat проверка не заменялась/не ослаблялась.
Оба журнала **VERIFIED**. Stock result runtime_changedFalse/binding_changedFalse/
task_admission_resumedFalse; ID/image/start всех5контейнеров после reconcile
сверены с read-only снимком до него и совпали. Ручной подмены журналов нет.
Причина первоначального RuntimeError из безопасного CLI output **не доказана**;
успешная последующая сверка сама по себе не доказывает конкретную стартовую гонку.
При будущем unknown apply снова сначала read-only, не retry/install заново.

Через реальный owner Web /resume+новая кнопка открыли только новые поручения:
**OPEN141**, recoveryFalse, actual4/reserved0/uncertain0. Старые отменённые задачи
не запускались. API/Telegram/voice/db/redis работают, developer worker/broker/
watchdog остановлены, disposable restore targets удалены. Новые Telegramready и
voiceIDLE beats, audit/action ledger PASS. SSH/firewall/users/units/restart policy
и инфраструктура других проектов не менялись.

## Настоящий Telegram и Google только чтение

Owner UI /help PASS. Созданы только3публичные задачи №131179606–131179608,
всем задан срок5декабря; оценки20/30/не задана. Запросы:

- «План на завтра с 17:00 до 18:00».
- «План на неделю с 17:00 до 18:00».

Оба ответа реально видны в Telegram. Для5декабря60минут окна,12минут резерв,
3задачи/1без оценки: предложена только первая17:00–17:20. Вторая30минут не
помещается в оставшиеся28минут, неизвестная оценка не подменена нулём.
В недельном preview до1предложения в день; оригинальные тексты сохранены.

Два независимых подписанных Google readback вне DB transaction совпали
**полностью** с текстами обоих ответов. Два уже завершённых owner-intent replay
через настоящий DONE agenda handler выполнены в READ ONLY transaction:
новых Updates0/deliveries0/provider calls0. Это не подделка новых Telegram Updates;
полный raw-Update replay дополнительно покрыт CI.

Google reads всего4 (2UI+2independent), writes0; paid AI0. Calendar вернул
events0/truncatedFalse в обоих периодах. Поэтому настоящие занятые/overlapping/
all-day события, provider failure и truncated отказ проверены в CI, **не этой
live приёмкой**. Другие календари/дорога/неучтённые обязательства неизвестны,
transparency отсутствует: все возвращённые события консервативно заняты.

Все3теста архивированы только по их точным IDs, UI подтверждения видны. Counts
вернулись к baseline, fingerprints настоящих records/projects/priorities/deadlines/
effort и старой UNCERTAIN Telegram-delivery неизменны. Все16selected replies SENT.
Intake→SENT7.552–37.067с, median17.8225с; планы24.754/19.695с. В серии сообщений
была очередь до intake; это не phone/batch SLA, не строгий A/B и не доказательство
ускорения. Новая акустическая voice/ASR приёмка не проводилась.

Read-only operator probe сначала неверно узнал тест из-за Windows default encoding;
исправлен только helper с явным UTF-8. Исходный baseline не перезаписывался.
Промежуточный строгий snapshot до завершения всех отправок также не был объявлен
PASS. Окончательные settled captured/final проверки прошли, runtime guards прежние.

## Резервные копии и восстановление

Все40старых архивов byte/SHA сохранены +3новых = **43**, удалений0, quota512MiB
не менялась. Used478090585B/free58780327B. Preinstall свежий RAMdump10073927B,
forecast62933930B vs89026297Bfree PASS; фактический остаток после prebackup
проверен до apply. Это измеренный2×growth прогноз, не3максимальных дампа.
После выпуска остаток меньше прежнего трёхкопийного прогноза: перед новым выпуском
обязателен свежий capacity check. Никакая очистка/увеличение лимита не разрешены.

Pre `backup_c24a98a43fc448f4a72855e6a53e22b8.enc`,10074988B,
SHA `bc68d442021bd87a062be368f52840e06a5a4cee0fdf6d74788c7e13912aeb60`.
Post `backup_cc75220769e7448cb481938556fe87da.enc`,10094124B,
SHA `b876c0f525ae841cc33237d5b576c284648c8078cf452f755a14c84c2728a880`.
Обе: full stock audit restore в отдельном rootless networknone PostgreSQL,
tmpfs512MiB/memory1GiB/TCP127.0.0.1; primary_modifiedFalse. Независимые PC
decrypt/header/dump checksum PASS, plaintext dump/key не записаны.

Installed recovery2954982B, SHA
`8834b7df360821d2da628385424634c22236a80f6b0b11c7a65177f2210595de`,
защищённая PC папка `C:/Users/Zver/.codex/private-backups/jarvis-2/day-planning-release-20261204-100413`.
ACL owner+SYSTEM; независимые decrypt/source/preparation/file pins/оба журнала/
acceptance/reconcile/replay и одинаковые voice/Calendar profiles/keys PASS.
Пакет исключает DB/model/image payloads; нужны отдельные DB backups/images/model/
ключи. Полная offsite disaster recovery и RPO/RTO этим не доказаны.

[Машиночитаемые доказательства](../operations/PR146_INSTALLED_2026-12-04.json).
Private helpers/оригинальные snapshots: `.runtime/day-planning-release`, не Git.
Отчётная ветка `codex/calendar-day-planning-installed`, база152bb3a; код не менялся.

## Место в плане и следующий безопасный шаг

Ограниченный пункт этапа3 «предложение плана в явном окне» установлен.
**Весь этап3 частичный**, 4–6 не начаты, автобрифинги off. Нет произвольного
распознавания сложных поручений или автоматического размещения всего Inbox.

Следующий полезный локальный scope — диагностика очереди/задержки серий Telegram
и обнаружимость нового запроса в /help; стартовую RuntimeError сохранить для
отдельного улучшения диагностики, не гадать о причине. Затем контролируемая
проактивность по отдельному согласованию. Новое deployment/Google write/платные
AI/briefing activation/backup cleanup не следуют из этого завершённого задания.
