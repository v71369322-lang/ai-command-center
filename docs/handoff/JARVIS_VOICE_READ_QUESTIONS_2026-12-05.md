# Исправление голосовых вопросов — локальная разработка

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
