# Исправление голосовых вопросов — локальная разработка

## Финальный checkpoint — готово к подготовке выпуска, не установлено

[Draft PR147](https://github.com/v71369322-lang/ai-command-center/pull/147),
base PR146 `ac8fc2de9f12b0d71935da9c2a8cab0cb0cf80a7`.
Source `60f6d442d1bfc6a103e07040695f9b7a95ab31c9`,
merge-ref `f3486277a8b085a2e65ca4c18ffeab218f438c6c`, identical tree
`f875cf9204d17068b30d148dc87dc13d9f949ec5` сверены после окончательного CI.
[CI47426231357/run264](https://github.com/v71369322-lang/ai-command-center/actions/runs/47426231357)
SUCCESS: **3612passed/1skipped/1warning за573.05с**, оба jobs success.
Все46новых cases (30pure+16real-PG/mock) включены в полный unfiltered tests/.
Локальные90/infra1014/speech44 не складываются с основным набором.
Новые PG действительно прошли в CI, хотя локально остаются collected-only.

Ruff/API+coding contracts/current-runtime-secret guard/diff PASS. Dependency/static
security gates PASS, npm/speech advisories0. Существующий Starlette/httpx warning
сохранён; также Actions Node20→forced24/punycode, pip audit/root-user notices,
Docker HF_HUB_DISABLE_IMPLICIT_TOKEN flag-name warning. Encrypted networkless
audit restore, rootful transition/reply-loss/reconcile/restart/persistence/permissions/
web/Ubuntu probes PASS; не rootless/systemd/VPS/phone/ASR proof.
Исторический run263/source512bbd4 cancelled после ограниченного исправления:
Google read теперь журналируется и при discard голосового ответа после HTTP.
Это не failed final run; его результаты не прибавляются и не заменяют run264.

НЕ УСТАНОВЛЕНО. Новых VPS/Telegram/Google/paid/briefing операций0, старые grant
не использованы. Source этой функции —60f6d44, не последующий documentation-only
evidence HEAD. Следующий ограниченный разрешаемый шаг — свежая read-only сверка
VPS и capacity plan для exact PR147, без apply/cleanup/quota change. Последний
запас58780327B датирован4декабря13:49МСК и меньше предыдущего3-copy forecast:
не обещать подготовку без нового замера и отдельного решения при нехватке.
Новый release/owner phone acceptance требуют своих exact pins/разрешений.
Этап3 частичный, общий интеллектуальный NLP/ASR quality не объявлены готовыми.

[Машиночитаемые доказательства](../operations/PR147_CI_2026-12-05.json).
Ниже — первоначальная локальная подготовка, её pending статусы исторические.

Owner screenshot: ASR правильно распознал «Какие задачи на завтрашний день?»,
но после «Сохранить запрос» был создан Inbox №131179625 с project picker.
Это дефект маршрутизации, не доказательство плохого ASR. Предыдущий ответ Codex
о произвольном голосовом запросе плана был слишком широким: live PR146 проверял
текстовые day/week queries, не этот phone voice path.

Две причины: finite deadline parser не знал этой фразы; voice decide направлял
подтверждённый текст в mutation/calendar dialogue/personal capture без read routing.
Новая ограниченная доработка: [voice read rules](../telegram/VOICE_READ_QUESTIONS.md).
Вопросы list/deadline/agenda/explicit-window plan проходят через уже существующий
Telegram poller/reader/outbox без карточки сохранения. Непонятные явные вопросы
уточняются; реальные изменения остаются в старом подтверждаемом пути. Нового
модельного интеллекта, платных вызовов или повышения качества ASR не заявляется.

## База и проверки

Ветка `codex/voice-read-questions` от проверенной documentation-only fbb08fb,
кодовая база PR146/ac8fc2d. Origin/fetch/main и PR146 open/Draft/unmerged,
его exact CI47308167662 success сверены заново. Main не назначен новой базой;
не объединённая зависимость PR146 сохранена. Чужих незакоммиченных изменений нет.

Local90passed/9integration deselected по voice reads/day plan/deadlines:
30новых pure cases,46новых cases всего (30pure+16real-PG/mock).
Новые16PG cases collected-only, Docker Desktop engine недоступен. Полный CI
pending, локальный PG не выдаётся за PASS. Ruff/API+coding contracts/diff PASS;
перед commit — current runtime secret guard. No failing check disabled.

Проверки включают exact owner phrase, text parity, worker→poller mock flow,
no-confirm/no-picker/no-new-personal-record, restart/duplicate exactly-one delivery,
stop/epoch/expiry/midnight/revision discard, source tamper/forged mutative intent,
legacy observed card, Google outside DB tx, outage/stop during read. Mock decoder
и Bot API не являются реальными phone/ASR/Google тестами.

Новые VPS/Telegram/Google/paid/briefing операции **не выполнялись**. Ничего не
устанавливалось; старый install grant PR146 не продлевался. Ошибочная запись
№131179625 не удалялась и не исправлялась без внешнего scope.
Последняя live проверка PR146 —4декабря13:49МСК, не новый server probe.

Следующий шаг: финальный exact-source CI и Draft PR, затем отдельно согласованные
prepare/inspect/backup/exact install/owner phone acceptance. После PR146 осталось
58780327B в512MiB quota, меньше прежнего3-copy forecast: обязательна новая оценка
и конкретное согласование capacity repair при нехватке. Не удалять архивы/не
увеличивать quota автоматически. Пока сохранить checkpoint локальной доработки.

Целевая live приёмка после установки: настоящий voice exact question получает
датированный список без «Сохранить»/project picker; unsupported question уточняется;
одна публичная mutative диктовка по-прежнему требует owner confirmation. Только
read-only Google по отдельному scope. Этап3 остаётся частичным,4–6 не начинаются.
