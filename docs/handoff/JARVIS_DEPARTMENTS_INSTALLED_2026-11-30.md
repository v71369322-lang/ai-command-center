# PR141 установлен: направления и страницы задач

Финальная серверная сверка 2026-11-30T08:44:50.865414+00:00. **УСТАНОВЛЕН** exact source
`77b68460a68cc2adb0d2807be306376d94c19c31`, candidate `137b5245df95eff76fbec6afbab857bf05cf07c0304fa8662fc6e3e84657af97`,
preparation `226e3fa9539e9fcbb8224c862b0705b283a775b616de8d23dfa3c46a2af9df50`. Оба журнала VERIFIED.
Один stock apply exit0, reconcile0/повторный apply0/manual journal repair0.
PR141 остаётся Draft/unmerged, merge/retarget не выполнялись.

Владелец отдельно подтвердил конкретную установку PR141/77b6846, stock backups/
restores и максимум8public disposable Telegram records. Разрешение зарегистрировано
2026-11-30T08:22:53+00:00 — 2026-11-30T09:22:53+00:00. Не продлевать автоматически,
не переносить на новый source/этап; retention и изменение cap не разрешены.

## Что теперь работает

- «Направления по кондитерской» — CRM, маркетинг, финансы, общие и без метки.
- «Задачи по кондитерской: CRM» — выбранное направление, пять записей на страницу.
- «Все задачи по автосервису» — все открытые задачи, включая без явной метки.
- «Все задачи по автосервису страница 2» — следующая страница; полный текст /request.

Это read-only обзор явных меток в начале сохранённых названий с проверкой
authoritative project. Не AI/NLU, не структурированный редактор направлений,
не миграция записей. Без метки не означает «Общие». Пять open states учитываются;
done/archive/idea/note/reminder исключены. Порядок сохранения, страницы отражают
текущий реестр, не snapshot между разными запросами при одновременных изменениях.
Canonical next phrases пока используют допустимый alias в именительном падеже
(«по автосервис»/«по кондитерская»): разбираются корректно, формулировки — UX-долг.

## Настоящая Telegram-проверка

Owner /resume и новая карточка epoch125 подтверждены через существующий owner
Telegram Web; ordinary admission OPEN126. Старые cancelled задачи не возобновлялись.
Ровно8public records №131179496–503:6CRM/1маркетинг/1без направления. Проверены
две страницы и обзор проекта, исходная запись через /request, затем done и archive
исключения. Назначение третьей тестовой записи изменено на другой проект: чужая
метка CRM не засчиталась и не превратилась автоматически в «Общие».

Семь настоящих report bodies совпали с hash проверенных source-render snapshots
до/после изменений. Их содержимое и исходная запись наблюдались в Telegram UI.
Архивированы только эти8IDs; real record documents (включая напоминания), project
assignments и priorities совпали с приватным baseline, все open-state deltas0.
Реальные business texts/counts/record fingerprints не копировались в Git.

Все29text/control replies SENT. Reports:13.379/11.970/36.171/28.152/12.535/
12.455/28.656с intake→observed SENT. Вся выборка min7.774/median17.200/max73.121с.
Большие control batches всё ещё задерживают ответы; общей победы над latency,
строгого A/B, phone SLA или новой акустической/ASR-проверки этот выпуск не доказывает.
Одна начальная ошибка подстановки токенов read-only operator probe исправлена
в helper до SQL-пробы; production code не менялся и apply не повторялся.

## Проверки версии и рабочее состояние

CI46374174684 SUCCESS3365passed/1skipped/1warning за801.15с. New33cases включены,
overlap1014/44/local71 не складывать. HEAD77b6846 и merge17c6a6e5/tree def5be05
проверены; исходники приложения после CI не менялись. Starlette warning и отдельный
Node20/forced24 Actions warning сохранены. Python/npm advisories0,
Bandit0MED-HIGH/125reviewedLOW. Rootful CI не выдаётся за live rootless acceptance.

App `sha256:309713b73ca481eabe0b18e41d5c0fb476b5041306600be5269311b3e7da6332`;
speech `sha256:077fd2a0eeab81af565f719a13e1ba5c672fef15b63f656b65387ae26f624e14`.
Пять intended services running/noOOM/restart0, exact revision/images/runtime
permissions/bindings PASS, developer worker/broker/watchdog stopped. Primary DB
container/volume сохранён, primary restore0. Audit+ledger PASS, actual4/reserved0/
uncertain0, свежие Telegram/voiceIDLE heartbeats. Брифинги off и прежний attention
profile сохранён. Paid AI/Google reads/writes0. SSH/users/units/firewall/credentials/
другие проекты не менялись. Новых схем/сервисов/полномочий нет.

## Резервные копии и восстановление

Все24прежних archive names/bytes/SHA сохранены, +3штатных copies, удалений0.
Действующий512MiB cap неизменён; used334481520B/free202389392B.
Pre/post owner/System-only PC copies независимо decrypted/checksummed;
полные rootless networkless disposable restores с audit anchor PASS, targets
удалены. Tmpfs512MiB/RAM1GiB/TCP readiness — прежний bounded operator restore
adjustment, проверки source/backup/audit не ослаблялись.

Installed encrypted recovery capsule 2792950B,
SHA256 `87ee769540a92a0ffc9b278e8d082a62e8d6ff8098557caf0a8d8b2218146aa4`, независимо PC verified с source/preparation/files/
VERIFIED journals и прежними voice/Calendar profiles/keys. Protected directory:
`C:/Users/Zver/.codex/private-backups/jarvis-2/departments-prepare-20261130-0811`. Plaintext key/dump0. Капсула не содержит DB dump/model/image
payload, нужны отдельные backups/model/images; полный offsite/RPO/RTO и
автоматическая retention этим выпуском не доказаны.

[Финальные pins/состояние/backup proofs](../operations/PR141_INSTALLED_2026-11-30.json).
[Санитизированная Telegram acceptance](../operations/PR141_TELEGRAM_ACCEPTANCE_2026-11-30.json).
Private operator checkpoints `.runtime/departments-release`.

## Общий маршрут

Этот ограниченный пункт завершён и доступен. Весь этап3 остаётся частичным:
структурированные сроки/длительность, анализ реального времени/баланса,
расширенная память и согласованная проактивность/наставничество не заявлены.
Оставшиеся free-form/voice/date UX долги ядра этапа2 сохранены. Последующие
изменения/выпуски/paid calls требуют своего scope.
[Маршрут](../jarvis-2/ROADMAP.md).
