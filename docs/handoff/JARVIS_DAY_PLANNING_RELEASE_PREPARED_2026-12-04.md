# PR146 — пакет подготовлен, установка не выполнялась

Проверка 4 декабря **10:07:43UTC /13:07:43МСК**. Владелец разрешил подготовку
в ответ на конкретное предложение PR146/ac8fc2d. Новое ограниченное окно
10:04:13–11:04:13UTC, только read-only reconciliation и build/prepare/inspect/
защищённый PC пакет; apply/Telegram messages/Google/paid/briefings запрещены.
Старые окна не продлевались. Работа завершена в новом окне; автоматического
перехода к установке или продления после его окончания нет.

## Проверенный кандидат

- [Draft PR146](https://github.com/v71369322-lang/ai-command-center/pull/146), open/unmerged.
- Source `ac8fc2de9f12b0d71935da9c2a8cab0cb0cf80a7`.
- Candidate `039d691d9c403ebab4c5c0e9d59800dd52617617d7310bd0b5153194172c5ede`.
- Preparation `33e1c73fb450cc697e2897c764eca0870ebee1f5b658d9bcac151c87615e2ac4`.
- Directory `/home/acc-control/jarvis-day-planning-ac8fc2d-release/candidate`.
- App `sha256:d96ec4efb64b1d4a2e6de5a0111279b23530a4974c411c69f6f6b1558c7e933a`.
- Speech `sha256:539dd50950209be303aad8f1c1a1b7188ff1dacf2263fd26311cabf48eec31ed`.
- [CI47308167662](https://github.com/v71369322-lang/ai-command-center/actions/runs/47308167662)
  SUCCESS3566passed/1skipped/2warnings, all38new cases. Head/merge36842fa
  identical treecd25d2b повторно сверены перед подготовкой.

Одна пара exact-source образов, один штатный prepare/inspect:
`ASSISTANT_CANDIDATE_INSPECTED`, `STAGED_NOT_ACTIVATED`. Source labels и migration
hash проверены. Модель/профили/ключи/полномочия существующего Calendar сохранены;
изменено только закрепление на новый source. Новые credential grants не выдавались.
**Apply0/reconcile0**, нет candidate activation или release authorization.

## Текущая установка сохранена

Live PR145/source8210f7e/candidatec33fde27, deployment.json и activation.json
VERIFIED. Пять прежних контейнеров api/telegram/voice/db/redis с теми же ID,
image/start; running/noOOM/restart0, та же primary DB. Worker/broker/watchdog
не запускались, временных restore targets нет. OPEN138/recoveryFalse,
actual4/reserved0/uncertain0, audit и action ledger PASS. Telegram poll_state=ready
с heartbeat age15.09с, voice IDLE/age9.11с. Это point-in-time reconciliation,
не новый owner phone/ASR или Google acceptance и не гарантия uptime.

Журналы systemd проверены ограниченно без публикации содержимого. User Docker
journal за окно:15информационных записей, OOM mentions0. На момент проверки
доступно около5.37GiB RAM и10.12GiB диска; это доступность всего хоста, не
замер потребления отдельного сервиса. Units/SSH/firewall/users/restart policy
не менялись, другие проекты не затрагивались.

## Копии, запас и независимая PC проверка

Все **40** старых архивов сохранены byte/SHA; новых DB архивов0, удалений0,
quota512MiB без изменений. Использовано447844615B, свободно89026297B.
Перед build свежий RAM dump10067273B, forecast62894006B PASS.
При упаковке повторный dump10067957B, stock envelope20266986B/copy,
три копии+2MiBreserve требуют62898110B: `READY_WITHOUT_ROTATION`.
Это измеренный прогноз2×(dump+65536), не гарантия для трёх максимальных64MiB
дампов. Перед будущим install обязательны свежий расчёт и проверка фактического
остатка после prebackup. При нехватке — остановиться, не чистить/менять quota.
RAM dump не записан на диск; pre/post backup+полный изолированный restore
ещё НЕ выполнялись для новой установки, они входят в будущий install scope.

Зашифрованный пакет **2946075B**, SHA256
`d704efaf4d489da413d57f95312ac7b79418060ad82372032c322532fb5b2312`.
Сохранён на VPS и PC:
`C:/Users/Zver/.codex/private-backups/jarvis-2/day-planning-release-20261204-100413`.
ACL только текущий Windows owner+SYSTEM. Независимые PC decrypt, все source/
candidate/preparation/file pins, сравнение модели/Calendar profiles/keys с
прежним установленным recovery PASS. Секреты и tar contents не публикуются;
plaintext keys/dumps не записаны. Source bundle SHA256
`c8c6ac4de08abc80ced2c97769e33c1e81fe3005b7147429961753afe68bcdc4`.
Пакет не включает DBdump/model/image payloads, поэтому не является самостоятельной
полной disaster recovery копией. Работающая установка и существующие резервные
копии остаются необходимыми для восстановления.

[Машиночитаемые доказательства](../operations/PR146_PREPARED_2026-12-04.json).
Локальные private helpers: `.runtime/day-planning-release` (не Git).
Отчётная ветка `codex/calendar-day-planning-release` основана на95d5c87;
documentation-only HEAD нельзя подставлять вместо application sourceac8fc2d.

## Следующее конкретное разрешение

Нужно новое часовое разрешение на **одну установку именно указанных candidate/
preparation/source**, штатные interlocks, encrypted pre/post backup, независимую
PC проверку и полное одноразовое изолированное восстановление. Сохранить40старых
архивов, quota512MiB, primary DB, существующие полномочия; не выполнять merge.
При несовпадении состояния сначала остановиться и сохранить точный blocker.
Не повторять unknown apply до сверки deployment/activation/result/journal.

Owner Telegram UI acceptance также требует явного scope: /help, запрос плана
дня и недели по существующему основному Calendar **только чтение**, максимум3
публичных синтетических задачи с явными датами/оценками, сравнить занятое время/
резерв/повтор без нового чтения. Не менять реальные задачи; архивировать только
новые точные тестовые IDs. Не создавать/переносить/удалять Google events.
Платные AI0, брифинги off. Неполная выдача не выдаётся за свободное время.
Ограничения основного Calendar/transparency, дат/оценок и preview cap сохраняются
из [описания функции](JARVIS_DAY_PLANNING_2026-12-04.md).

Этап3 остаётся частичным. Следом — отдельный согласованный scope контролируемой
проактивности; этапы4–6 не начинаются автоматически.
