# PR143 установлен: длительность задач и дневной бюджет

Финальная серверная сверка 2026-11-30T12:28:39.819781+00:00. Установлен source
`89ec8569849c5b836a4160da33917aea22ab94a6`, candidate `aa4d9b9bba1c88232555e3988a355c5c4bef426e5bca600ca415f723e2898403`,
preparation `d9afdeeebd93d41b249c46a96b98a8d7e8b0fd8fabbcd45221290840a39bbfd6`. Оба журнала VERIFIED.
Один штатный apply exit0; повторный apply/reconcile/manual journal repair0.
PR143 остаётся Draft/open/unmerged с прежней базой PR142; merge/retarget0.
Исходники после verified exact-source CI не менялись.

## Теперь доступно

- «Длительность задачи №123: 30 минут» — сохранить оценку владельца.
- «Убери длительность №123» — снять оценку, сохранив историю.
- «Нагрузка на сегодня» — сумма известных оценок и число задач без оценки.
- «Нагрузка на сегодня: 120 минут» — сравнить с бюджетом этого запроса.

Учитываются только active task со структурированным сроком сегодня в часовом поясе
владельца. Из бюджета20% резерв с округлением вверх;120минут дают96для задач.
Неизвестная оценка не выдаётся за ноль. Длительность не выводится из названия,
не является фактическим временем работы и не меняет срок/статус/напоминание.
Встречи, дорога и другие обязательства не вычисляются автоматически: бюджет
задаётся с их учётом. Это расчёт по введённым оценкам, не интеллектуальная оценка
здоровья/перегрузки, свободные слоты Google или автоматическое планирование.
Бюджет не сохраняется в расписание; никаких новых уведомлений/Google actions.

## Настоящая Telegram-проверка

В owner Telegram Web отправлен /resume и нажата свежая карточка epoch131.
Приём OPEN132; old cancelled задачи не возобновлялись. Ровно четыре публичные
тестовые задачи №131179551–554: сегодня30минут, сегодня без оценки, blocked
сегодня400минут, завтра400минут. Две последние исключились из суммы дня.
Проверены отсутствие бюджета,30минут+1неизвестная при бюджете120; затем
второй задаче100минут: сумма130, доступно96, превышение34. После done второй
задачи сумма30/без неизвестных/остаток66. После снятия первой оценки — одна
неизвестная, полнота нагрузки не заявляется. Повтор30минут не добавил версию.
Все пять настоящих report bodies совпали с checked source-render snapshots
и наблюдались в Telegram UI, включая числа и ограничения выше.

Архивированы только эти4IDs, все дельты пяти открытых состояний вернулись к нулю.
Реальные records/projects/priorities/deadlines/effort metadata/reminder documents
совпали с приватным baseline. В Git нет реальных названий/числа задач/fingerprints/
raw reply bodies. Все 27 выбранных ответов SENT;
intake→observed SENT min5.494/median12.459/max36.855с;
пять reports 11.019–13.301с. Эта метрика не включает ожидание
Telegram update до server intake. Пакет настроек в UI занял несколько минут;
общая проблема пакетной задержки, строгий A/B/phone SLA не считаются закрытыми.
Нового акустического/ASR-теста в этом выпуске не было.

## Версия, состояние и резервные копии

CI46400170503 SUCCESS3440passed/1skipped/1warning за584.92с, включая35new cases
(23pure+12PG). Source89ec856/mergeafc940ad имеют одинаковое деревоed03ce5d.
Overlap103/1014infra/44speech и parent3405 не складывать; local PG31deselected,
NOT RUN (Docker engine unavailable). Ruff/API+coding contracts/secret guard PASS.
Starlette TestClient/httpx, Actions Node20/forced24 и punycode warnings сохранены;
advisories0/Bandit0MED-HIGH/125reviewedLOW. Rootful CI не заменяет VPS acceptance.

На VPS пять exact-pinned сервисов running/noOOM/restart0; primary DB тот же,
runtime permissions/voice/Calendar bindings PASS, developer worker/broker/watchdog
остановлены. Audit/ledger PASS, actual4/reserved0/uncertain0, OPEN132, свежие
Telegram/voiceIDLE heartbeats. Старый attention profile сохранён, briefings off.
Paid AI/Google reads/writes0; новые schema/services/dependencies/access/SSH/users/
firewall/units/credentials и инфраструктура других проектов не менялись.

Все30старых DB archives сохранены byte/SHA-идентично,+3новых, deletion0.
Cap512MiB unchanged, used382705063B/free154165849B.
Свежий RAM-only dump8063076B; штатный measured forecast
2×(dump+65536B)/copy + общий2MiB reserve потребовал50868824B
для3копий. Это не гарантия трёх maximal65MiB dumps. Production hard writer quota
512MiB/per-dump64MiB/disk reserve1GiB неизменны; actual remaining budget после
prebackup проверен до runtime mutation. Ротация не требовалась и не выполнялась.

Pre/post encrypted backups скопированы на защищённый PC и независимо
расшифрованы/checksummed; оба полных штатных isolated audit restores PASS,
rootless/networknone/tmpfs512MiB/memory1GiB/TCP readiness, primary modifiedfalse.
Plaintext keys/dumps на диск не записаны. Installed recovery capsule2845354B,
SHA256 `ace7fdf17a6f52b7a36fc03785a525f557ff5eb00734411f0242c4593c56eba2`, independently PC verified: source/file pins, both journals,
неизменные voice/Calendar profiles/keys и acceptance PASS. Капсула включает
фазовые acceptance proofs, без DBdump/model/image payload; не полный offsite
RPO/RTO или резерв payload образов. Source/app при установке не исправлялись.
Первый CRLF helper launch при прежней подготовке остановился до build и был
исправлен до установки; история сохранена в подготовительном handoff.

## Границы и дальнейшая работа

Новое точное разрешение 2026-11-30T12:05:46+00:00 — 2026-11-30T13:05:46+00:00:
только указанные source/candidate/preparation, штатные backups/restores/install,
максимум4public test tasks и soft archive только этих IDs. Не продлевать
автоматически; новые deployment/merge/paid/Google/briefing activation/retention/
quota/access/другие проекты не разрешены. Рабочее ядро этапа2 доступно,
этап3 остаётся частичным: релевантная память и согласованная проактивность,
автоматическая календарная доступность и общая latency остаются доработками.
Этапы4–6 этим выпуском не закрыты.

[Сервер](../operations/PR143_INSTALLED_2026-11-30.json) ·
[Telegram](../operations/PR143_TELEGRAM_ACCEPTANCE_2026-11-30.json) ·
[CI](../operations/PR143_CI_2026-11-30.json).
