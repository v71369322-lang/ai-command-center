# Jarvis закрыт: ресурсы VPS удалены

9 декабря владелец подтвердил новый час 14:34:22–15:34:22 UTC
(17:34:22–18:34:22 МСК) на точную очистку по PROJECT_CLOSURE_2026-12-09,
с сохранением protected recovery package и архивированием GitHub repository.
Старое окно не продлевалось. Не продолжать разработку и не устанавливать PR153.

Повторно сверены origin/fetch/HEAD/main, актуальное состояние repository,
все шесть encrypted files и Git bundle SHA; recovery key аутентифицирован.
Новая read-only VPS проверка: прежний VERIFIED PR152, свежий backup совпадает,
все project units не работают, Docker inactive/disabled, active mounts и внешние
container dependencies отсутствуют. Все абсолютные пути сверены с exact manifest.

Удалены все **23** согласованных серверных пути: project homes/data/models,
отдельное rootless Docker storage со всеми его containers/images/volumes/cache,
runner/source-handoff/operations directories и установленные project unit files.
Нет active project units или project Docker sockets; namespace mappings сняты
только у dedicated пользователей. Общие файлы /etc/subuid и /etc/subgid сохранены.
Свободный диск: **5535068160 → 28989034496 B**, наблюдаемое освобождение
**23453966336 B** (около23.45ГБ/21.84ГиБ), без сложения overlapping image/cache sizes.
Изменения чужой нагрузки могли влиять на общий диск; все целевые пути отсутствуют.

Аккаунт acc-exec удалён. **acc-control/UID1000 и acc-gh-runner/UID999 оставлены
заблокированными/nologin, без homes и linger**: те же числовые UID используются
процессами rootful контейнеров Capital Lab. Не применялись userdel --force или
kill по UID; не останавливались чужие процессы. Служебные записи не запускают Jarvis.
Все **181** rootful containers сохранили ID/name/image/running-state; пять работают.
Общий Docker, root SSH, firewall, Capital Lab, CRM и Google данные не изменялись.

Protected recovery package: D:/ClosedProjects/Jarvis-20261209 (owner/SYSTEM only).
Все исходные encrypted archive parts и recovery.key сохранены. Пять tar/gzip
архивов, свежая DB copy и исходный Git bundle были проверены перед удалением.
Full isolated DB restore выполнен на предыдущем этапе; primary других проектов
не восстанавливалась. Temporary operator files на VPS убираются после выгрузки
проверок; журнал операции хранится в protected package.

Следующие заключительные действия уже разрешены тем же точным scope: сохранить
этот checkpoint, заархивировать GitHub с сохранением истории, удалить только
D:/AI cammander и C:/Users/Zver/.codex/private-backups/jarvis-2. Это ещё не
выдаётся за выполненное в данном checkpoint. Итоговый результат сохраняется
в protected folder как CLEANUP_COMPLETE.json и итоговый отчёт после проверок.
Локальный shared Docker daemon выключен; его хранилище не перечислено и не
очищается вслепую. Windows/Codex/WSL/global caches и admin SSH остаются.
Apps Script deployments/OAuth grants и Google Calendar events не удалялись.
Paid AI/Google writes/briefings/deployment/merge0.
