# Восстановление чтения Telegram после временного сбоя

Область: только Jarvis assistant-only CLI, существующий single-leader процесс.
Внешняя причина старого сбоя 1 декабря не установлена. Известно другое: прежний
процесс выходил после3ошибок, а RestartPolicy=no оставлял его остановленным.
Этот код не меняет RestartPolicy и не перезапускает контейнеры.

В assistant-only entrypoint включается recover_reads. Прямой конструктор и
developer/F1 CLI сохраняют прежний bounded default(max_failures1–3). Включение
recover_reads вне assistant-only отклоняется. Новых env/config/permissions нет.

Транспорт теперь отдельно помечает httpx.TransportError безопасным кодом
telegram_transport_unavailable и фиксированным именем Bot API метода. URL/token/
исключение провайдера не выходят в журнал. Остальные непредвиденные ошибки и
невалидный JSON не получают классификацию временной сетевой недоступности.

Без конечного количества попыток восстанавливаются **только** getMe,
getWebhookInfo на старте и getUpdates в основном цикле: TransportError, HTTP5xx,
HTTP429 с целым retry_after1–30. Каждая попытка по-прежнему проверяет private-file
binding/revocation, source и session advisory leadership до/после HTTP.
Повторная startup verification может снова прочитать getMe после ошибки webhook;
никаких handlers/sends при этом нет. Poll offset снова берётся из durable inbox,
его нельзя продвигать из неуспешного/непроверенного ответа.

Ожидания2/4/8/16/30секунд, затем30секунд между попытками; retry_after соблюдается.
Это не бесконечный быстрый retry: число HTTP probes ограничено частотой, задержка
и размер ответа ограничены, вычисление backoff не растит неограниченную степень.
Ожидание разбито на шаги≤1секунды, с проверкой leadership/config/credential и
существующим heartbeat≤раз в15секунд. SIGTERM прерывает ожидание; уже начатый HTTP
остаётся ограничен прежним25секундным timeout. Потеря БД/lock/config/source,
отзыв/ротация credentials,401/403/409, identity/webhook mismatch и security errors
закрывают процесс как прежде. Неопознанные retryable errors сохраняют прежний
конечный лимит; долгий/невалидный429 не включает recovery.

Во время недоступности heartbeat имеет poll_state=recovering. Owner health
показывает degraded/live_connected=false, а не «бот подключён» из-за свежего
локального heartbeat. После успешного полного polling cycle публикуется ready
немедленно. Старый heartbeat без нового поля читается совместимо; неизвестное
значение не подтверждает подключение. Новых audit kinds/таблиц нет, разрешения
resume не расширены. Обычная остановка сохраняется, offline Telegram не даёт
независимого канала /stop; это не гарантия доставки или uptime.

sendMessage/sendDocument/answerCallbackQuery никогда не получают новый recovery
policy. Штатные durable handlers, Outbox и uncertain delivery не менялись:
неопределённая отправка не становится NEW и не отправляется повторно из-за
восстановления чтения. Новый поток, supervisor, второй poller, paid API, Google,
дополнительные сервисы и инфраструктурные полномочия не добавлены.

Проверки: pure policy/HTTP/cooldown/health и отдельные реальные PostgreSQL+mock
Bot API cases для startup/poll recovery, credential/leadership/stop barriers,
durable replies и неопределённой отправки. Локальный Docker недоступен: реальные
PG cases подтверждать итоговым CI, не выдавать collect-only за PASS. Нового
настоящего Telegram/VPS/phone/ASR acceptance это не доказывает.
