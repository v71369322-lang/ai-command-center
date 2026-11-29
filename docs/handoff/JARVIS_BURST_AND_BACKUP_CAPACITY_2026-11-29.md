# Следующий выпуск: ранние личные ответы и запас резервных копий

Реализовано локально от проверенного PR136/bf622ca, НЕ УСТАНОВЛЕНО.
Draft PR и окончательный CI будут привязаны к финальному application HEAD.
Ветка: codex/telegram-burst-replies. Base: codex/personal-briefing-schedule.
История unmerged feature chain сохранена; main отдельно, merge/worktree не было.

## Что разрешено и фактический сервер

Владелец сказал «Делай» после установленного выпуска и перечисленных проблем
скорости/backup capacity. Выполняются диагностика read-only и локальные changes/
tests/commit/Draft PR. Это не повторное разрешение на deployment или удаление.
Предыдущее installation window до18:34UTC истекло, не продлевается/не используется.

Fresh29Nov18:36UTC: sourcebf622ca/bundleeb834ebd, оба VERIFIED, те же пять
container IDs/images/starts, noOOM/restart0; OPEN117, auditPASS, actual4/reserved0/
uncertain0. Telegram heartbeat10.44s, voiceIDLE0.43s. Briefing events0, attention
disabled. Backup quota used264012294B/free4423162B, latest8c0317. Никаких новых
service changes, backup/delete/AI/Calendar/Telegram calls в этой диагностике.

Установленный результат прошлого задания и доказательства сохраняются отдельно:
[installed handoff](https://github.com/v71369322-lang/ai-command-center/blob/a61c0643991d05eb90f7a9e8d331e1acd9afad54/docs/handoff/JARVIS_STAGE3_INSTALLED_2026-11-29.md).
В новой ветке application-only база PR136 не подменяется documentation branch.

## Изменение очереди

Receive целой пачки задерживал первый готовый ответ. Теперь assistant-only пачка,
полностью проверенная настоящим owner/text normalizer и состоящая только из
capture/calendar_agenda, выпускает один прежний FIFO reply после каждого handler.
Полный audit и guard не ослаблены. Любой поздний control/callback/невалидный
update сохраняет прежнюю обработку всех controls до sends. Общий бюджет20
deliveries, UNCERTAIN/no retry, старый backlog и единственный poller сохранены.
См. [ограничения и проверки](../telegram/PERSONAL_BURST_REPLIES.md).

Это устранение одного источника ожидания, не обещание конкретной live скорости.
Pending recovery, смешанные control batches, audit, медленный HTTP и сеть всё
ещё могут задерживать ответы. Новый live Telegram/voice benchmark не выполнялся.

## Запас резервных копий

Новый trusted operator backup-capacity — только read-only verified inspection и
proposal. Shared existing lock, private custody, криптографическая проверка всех
DB ciphertext, стабильность inventory/latest/journals; stdout без dump/ключей.
Quota256MiB и правила удаления не меняются; второй механизм полномочий не создан.
При нехватке даже eligible history — BLOCKED без частичного списка удаления.

Actual read-only helper выполнен в памяти на VPS с прежним trusted Python:
никаких новых файлов/installed source на сервере. Последняя проверенная версия
helper связана SHA256 в [снимке предложения](../operations/BACKUP_CAPACITY_PROPOSAL_2026-11-29.json).
Предположение7509762B/copy,3копии+2MiB: требуется24626438B; доступны три старые
копии20544610B, projected free24967772B. Это оценка, не новый pg_dump/restore.
Ротация НЕ ВЫПОЛНЕНА; PC copies/full restore этих трёх для новой операции ещё
не проверены. Старые approvals/restore evidence не дают новой delete authority.

Порядок дальнейшей подготовки: итоговый CI, exact-source images/candidate,
fresh capacity inventory, независимые PC copies и isolated restores выбранных
файлов, конкретный release/rotation plan; затем одно отдельное подтверждение
installation/точных файлов/срока. До этого не удалять и не повышать quota.
Полноценная автоматическая retention/offsite/RPO/RTO этим helper не реализована.
См. [операторские условия](../operations/BACKUP_CAPACITY.md).

## Проверки и оставшееся

Windows:35passed/6skipped в новых offline/FS наборах;6 Linux-only filesystem/
flock cases не объявляются passed. Ruff src/tests/scripts/infra PASS, diff check
PASS. Docker Desktop Linux pipe отсутствует; PG/контейнерные проверки локально
не запускались. Новые9 PG/mock protocol cases ожидают CI; это не live Telegram.
Всего50 новых cases, поднаборы не суммировать с итоговым полным CI.

Все остальные незакрытые free-form voice/date-only, semantic context, автоматический
Google briefing, выбор часов и поздние этапы остаются прежними. Новый deployment,
платный вызов, реальный Calendar write или включение брифингов не разрешены.
