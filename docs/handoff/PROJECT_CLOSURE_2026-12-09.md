# Закрытие Jarvis / AI Command Center — 9 декабря 2026

## Решение владельца и текущее состояние

Владелец отказался от дальнейшей разработки Telegram-помощника и поручил полностью
закрыть проект, очистить его ресурсы на VPS и компьютере. **Не продолжать старый план,
не устанавливать PR153 и не возобновлять бота без нового явного решения владельца.**
Новый ограниченный час закрытия: 11:01:03–12:01:03 UTC, 14:01:03–15:01:03 МСК.
Старые разрешения на выпуск и списки трёх удаляемых архивов не использованы.
Прочитаны AGENTS/STATUS/current handoff; origin/fetch/main/HEAD и actual PR/CI
сверены. Main f5ff8b2, application PR153/head62b3dc2 остаётся Draft/unmerged,
CI274 SUCCESS; это только историческая проверка, не план нового выпуска.
Чужих изменений не было; ветка codex/project-closure от216fb4a, без нового worktree.

Сначала проверены зависимости и сделан read-only snapshot. Остановлены только
Jarvis Telegram/voice/API, затем после свежего backup/restore — PostgreSQL/Redis.
Его отдельный user Docker теперь **inactive/disabled**; контейнеры/данные ещё не удалены.
Rootful Docker оставлен работающим. Все181 контейнеры других проектов сохранили
ID/name/image/running-state; пять из них работают. У них нет mounts в удаляемые
каталоги Jarvis. CRM VPS206.223.246.79 не затрагивался. Общий VPS не закрывается:
он используется Capital Lab. Root admin SSH сохраняется.

Проверены и остановлены оставшиеся project units/mount; enabled автозапуск отсутствует.
Исторический acc-operations.service остаётся failed/MainPID0, не работающим;
его историю не сбрасывали и не выдавали за новый успешный запуск. На компьютере
project Windows services/scheduled tasks и local automation files не найдены.

Свежий encrypted backup базы13МБ прошёл полный stock isolated restore с audit
anchor, network none/tmpfs512МиБ/memory1ГиБ/CPU0.5. Primary не восстанавливалась.
PC custody независимо проверила AEAD/header/dump SHA. Проверка не доказывает RPO/RTO.
Первый backup запуск отказал до создания копии из-за недоступного рабочего
каталога; повтор из правильного каталога прошёл, без ослабления проверок.

Доступная RAM: 5437540 kB → 6408780 kB.
Это два наблюдения общего хоста, не изолированный benchmark. Пользовательские
данные/образы пока сохранены, фактическое освобождение их диска — **0**.
К удалению после согласования подготовлено около23.4ГБ служебных каталогов VPS
и около4.1ГБ исходников/копий на ПК (архив восстановления занимает место отдельно).
Общие Docker layers/build cache в system df не складываются: они пересекаются.

## Резервный пакет

Каталог `D:\ClosedProjects\Jarvis-20261209`. ACL только владелец/SYSTEM, наследование отключено.
AES-256-GCM, уникальные nonce, целые tar/gzip streams проверены чтением всех файлов,
контрольными суммами и AEAD. Секреты/исходные сообщения не публикуются. Recovery key
хранится только в защищённом каталоге, не в Git/чате. При удалении этого каталога
возможность восстановления будет потеряна; он **не входит** в список очистки.

| Часть | Байты | SHA256 |
| --- | ---: | --- |
| live-images-v2.tar.gz.enc | 414003845 | `e9b2deb7169c398c8315c4e004dd8a76b710840e1af39b819b9a5d939084955c` |
| stopped-volumes.tar.gz.enc | 27196876 | `c3ff27d27f015e3de27ed9a89dadf1050fb52590230cc2bc82c27d78d27c0356` |
| server-state.tar.gz.enc | 1879074166 | `ace009f5de2c3dd3b35f66dc8209435f53038f4841d2890a98819251ec8caaaa` |
| access-configuration.tar.gz.enc | 2850 | `e1f6eb836380aef430cc59c6321114eb314b238d79d62ef26c7034c0aed772aa` |
| computer-state.tar.gz.enc | 3318618287 | `d61382822256bab0265bb0d8985a34b7cf66cb11e675394b4136e40c2f0b3ce0` |

Есть отдельный fresh-database.enc/12731334B,
SHA256 `73566043bde2093b8fbbcafcd66811936a80edd7d978da087a65913214565971`. Для него нужен прежний backup key,
который сохранён внутри encrypted server-state, а не в публичном отчёте.
Сохранены active4 immutable images, два cold volumes, все данные/ключи/модели/
37 прежних плюс1 fresh backup, исходники/история/рабочие файлы и прошлые PC backups.
Rebuildable Docker cache/старые images не копировались целиком; их source/release
bundles сохранены. Для работающей версии точные images сохранены отдельно.
Первый image transfer оказался неполным: он не принят, повторный полный stream
прошёл проверки; удалён только созданный нами неуспешный промежуточный файл.

## Точный план необратимой очистки — ещё НЕ выполнен

После нового подтверждения по этому документу: сверить pins/inventory, удостовериться,
что нет внешних dependents/новых данных/active mounts, затем снять только project
units/mount/runner, удалить только dedicated rootless containers/volumes/images/cache,
перечисленные каталоги и три dedicated аккаунта. Не использовать global docker prune,
не удалять общий Docker/WSL, не трогать firewall/SSH/rootful Capital Lab.

Серверные пути:

- `/etc/acc-operations`
- `/etc/systemd/system/acc-gh-runner.service`
- `/etc/systemd/system/acc-operations-runner.service`
- `/etc/systemd/system/acc-operations.service`
- `/etc/systemd/system/acc-operations.timer`
- `/etc/systemd/system/acc-password-prepare-fixed.path`
- `/etc/systemd/system/acc-password-prepare-fixed.service`
- `/etc/systemd/system/acc-prepare-fixed.path`
- `/etc/systemd/system/acc-prepare-fixed.service`
- `/etc/systemd/system/acc-telegram-prepare-fixed.path`
- `/etc/systemd/system/acc-telegram-prepare-fixed.service`
- `/etc/systemd/system/var-lib-acc\x2doperations-inbox.mount`
- `/home/acc-control`
- `/home/acc-exec`
- `/usr/local/lib/acc-operations`
- `/var/lib/acc-gh-runner`
- `/var/lib/acc-operations`
- `/var/lib/acc-password-prepare-receipt`
- `/var/lib/acc-password-source-handoff`
- `/var/lib/acc-prepare-receipt`
- `/var/lib/acc-source-handoff`
- `/var/lib/acc-telegram-prepare-receipt`
- `/var/lib/acc-telegram-source-handoff`

Аккаунты: acc-control/UID1000, acc-exec/UID1001, acc-gh-runner/UID999. Удалять только
их записи subuid/subgid; сами общие /etc/subuid и /etc/subgid сохранять. Dedicated
mount `var-lib-acc\x2doperations-inbox.mount` сначала остановить, не удалять через
активное bind mount. При новой зависимости остановиться, не расширять список.
Точные10 container IDs,76 distinct image IDs и два volume names — в metadata.

Компьютер: только `D:/AI cammander` и
`C:/Users/Zver/.codex/private-backups/jarvis-2`, включая .runtime/.venv/.git внутри
репозитория. Один зарегистрированный checkout, дополнительных worktree нет.
Перед recursive delete проверить абсолютные пути и границы. Не удалять глобальные
Python/Node/Docker Desktop/Codex/WSL, общие кэши, другие проекты и общий SSH доступ.
Локальный Docker daemon выключен; его хранилище не перечислено и не очищено,
запускать общий engine ради удаления вслепую нельзя. Это явное ограничение отчёта.

GitHub: предложено архивировать v71369322-lang/ai-command-center с сохранением
истории; не удалять repository и не merge старые PR. Это ещё не выполнено.
Личные Google Calendar events сохраняются; старые Apps Script deployments и OAuth
grants этим серверным этапом не удалены, никаких Google API writes не было.
Новых paid AI/Telegram messages/Google writes/briefings/deployments/merge нет.

## Восстановление

В protected folder есть restore_archive.py и README. Python+cryptography проверяет
SHA/AEAD и по явному --output выдаёт tar.gz, но ничего не извлекает и не запускает.
Восстанавливать только в отдельную доверенную Linux среду: UID/GID mappings,
service files/source/state из server archive; exact images через docker load;
backup key из encrypted state; DB из проверенного dump в **новый** disposable target.
Cold volume snapshot — дополнительный вариант, не restore поверх чужой базы.
После проверки source/bindings/audit/ledger и разрешения владельца можно запускать
точную прежнюю версию. Calendar/Telegram credentials могли быть отозваны отдельно,
тогда требуется повторное подключение. Автоматического запуска из архива нет.

Необратимое удаление требует отдельного подтверждения по AGENTS.md и исходному
условию владельца: «Перед необратимыми операциями подготовь резервную копию,
перечень удаляемых ресурсов и план восстановления. Получи моё подтверждение».
[Точный manifest](../operations/PROJECT_CLOSURE_2026-12-09.json).
