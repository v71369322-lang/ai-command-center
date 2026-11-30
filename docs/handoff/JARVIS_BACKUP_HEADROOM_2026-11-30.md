# PR138: готовый пакет с запасом backup storage

**2026-11-30T03:17:23.747100+00:00 — ПОДГОТОВЛЕН, НЕ УСТАНОВЛЕН. НОВЫЙ ЛИМИТ НЕ АКТИВИРОВАН. УДАЛЕНИЙ0.**

## Почему разрешённый PR137 не установлен

Fresh30Nov02:45UTC: данные выросли. RAM dump7721986B; encrypted estimate7726522B.
Три копии+2MiB требуют25276718B, согласованная ротация дала бы24967772B.
Недостаток308946B нарушил точное условие. Apply0/halt0/delete0; приём не остановлен.
[Исходный read-only снимок](../operations/PR137_FRESH_CAPACITY_BLOCK_2026-11-30.json).
Не сокращать резерв и не удалять дополнительные архивы ради обхода этого условия.

Подготовлена bounded поправка: shared ciphertext storage cap512MiB вместо256MiB
в stock writer и read-only planner. Это storage, не RAM/подписка/AI-расходы.
Per-dump64MiB, filesystem reserve1GiB, crypto/custody/isolation/audit/source/F1
и uncertainty checks не меняются. На текущем sourcebf622ca остаётся256MiB.
После согласования новой версии ротация для этой установки не нужна: сохранить
все18серверных DB ciphertext, latest и stage1 recovery/delta, включая ранее
выбранные3файла. Retention/удаление не разрешены новым планом.

## Проверенные исходники и CI

Application PR138 `3cf2e052c6043981ed5cc80bfd0fdff140bfeec4`; база PR137/ece8924, unmerged chain сохранена.
Merge-ref `480d93c8b9cada1e99f6b3a586412bee5216d461`, одинаковое дерево `f89b7014f73a19d8e2c330559a9b9b3e8e56e637`.
Итоговый CI46343171482 SUCCESS: **3302passed/1skipped/2warnings**.
Два новых quota cases входят в полный набор; parent3300 не выдаётся за новый CI.
Infra1014/speech44/local37 не прибавляются к полному набору. Windows6Linux-only
skipped покрыты Linux CI. Ruff/diff/runtime-secret guard, web build/browser,
encrypted isolated restore/restart/persistence/permissions/Ubuntu probes PASS.
Python/npm advisories0, Bandit0MED/HIGH/125 retained LOW. Прежние Starlette/httpx
и Pydantic warnings не скрыты. Rootful/mock CI не является новым live benchmark.

Входит исправление ранних личных ответов PR137: только полностью authenticated
capture/calendar_agenda batch в assistant-only mode. Любой control/callback/
invalid entry оставляет прежний controls-before-sends. Один poller, полный audit,
guard/source/recipient, FIFO,20-delivery budget и UNCERTAIN/no retry сохраняются.
Pending recovery/HTTP/audit ещё могут задерживать ответы; нового live SLA нет.

## Точный пакет и custody

- Candidate `d64250c58f4211550eff89b0b33e93a3748b9108a096720b3d27210d63ba0327`.
- Preparation `7e5ae76dd40e0d9209edda7808bed38501808b3191920f27d9f872d06489e864`.
- Git bundle SHA256 `b2403cbeb65aa2f68e0c5e669da868d2276a7869f0810e5861e1f51b4b1a8ee9`.
- App `sha256:28ba95e1b8c6495e312ac12ef5baa89fd9f204c71280f291a5f83e6ea7e89422`.
- Speech `sha256:158555f6415429f6b8894db57a77500393f9e31f0f0252a86cce6dc078a96a74`.
- Каталог `/home/acc-control/jarvis-headroom-3cf2e05-release/candidate`.

Exact-source images действительно собраны после итогового CI; relabel0. Штатные
prepare/profile/inspect PASS, STAGED_NOT_ACTIVATED, activation grant отсутствует.
Никакого backup новым writer с cap512 ещё не создавалось: это требует отдельного
точного подтверждения, включая operator prebackup до cutover.

PC owner/System-only `C:/Users/Zver/.codex/private-backups/jarvis-2/headroom-prepare-20261130-0251`.
Prepared encrypted package2757884B, SHA256 `a86ba59cd9b821236be9400a5ce385dd383a6f48995d1c1a819dbc5e667fa9d6`.
Независимая decrypt-проверка подтвердила source/все prepared file pins, те же
GigaAM model и Calendar read/write keys/capabilities, только source bindings новые.
DPAPI recovery-envelope key/DB key только в памяти, plaintext dump/key0. Пакет
не содержит свежий DB dump или image/model payload, full offsite/RPO/RTO не заявлен.

Текущая квота268435456B, used264012294B, free4423162B.
При предложенной536870912B free272858618B. Это больше даже
206569472B для3архивов по65MiB+2MiB. Read-only forecast READY_WITHOUT_ROTATION,
remove_exact_files пуст, file_deletions0. Это прогноз новой версии, не активация.

Финальная read-only сверка: bf622ca/eb834ebd, оба VERIFIED, те же5IDs/starts/images,
running/noOOM/restart0; OPEN117/auditPASS/actual4/reserved0/uncertain0, свежие
Telegram/voiceIDLE. Все18archive hashes/size/latest совпали до/после подготовки.
Developer services/брифинги off; модель не скачивалась, платный AI/provider calls0.
Новые только staging files/images; service units/SSH/другие проекты не менялись.

## Авторизация и следующий точный план

Текущее «разрешаю» относится к PR137/ece8924 и3файлам при достаточном месте.
Это условие не выполнено; его нельзя перенести на3cf2e05/512MiB. Подготовка
ограничена новым preparation-only окном из operation-scope.json; deployment,
quota_activation и retention flagsfalse. Старое окно установки не продлевается.

После отдельного подтверждения **PR138/точного SHA и storage cap536870912B**,
в новом часовом окне от ответа владельца:

1. Fresh exact reconciliation/source/CI/bundle/preparation/custody, оба прежних
   VERIFIED, архивы/latest/used, RAM dump-size estimate и filesystem reserve.
2. Stock prebackup с прежним bundle источника через **новый точно одобренный
   operator code/cap512MiB**. PC copy/decrypt/full networkless isolated restore
   до cutover. Не применять monkeypatch или временный обход quota/source guard.
3. Один штатный apply через existing interlocks; встроенная activation copy —
   второй backup, postbackup после acceptance — третий. **Никаких удалений**.
4. При ошибке сначала фактический target, без повторного apply/ручной подмены
   журналов. Stock reconcile только при всех exact preconditions/postchecks;
   bounded ожидание настоящего свежего PAUSED≤40s не ослабляет strict checks.
5. Настоящий owner /resume+подтверждение для новых поручений, старые cancelled
   не возобновлять; короткий бесплатный Telegram burst benchmark с публичными
   disposable PR138 notes. Архивировать только эти test IDs, измерить фактические
   delivery timestamps, не обещать улучшения до результата.
6. Postbackup/PC/full isolated restore, VERIFIED journals, images/permissions/
   heartbeat/OOM/ledger checks. Paid AI, Calendar writes, briefing activation,
   merge/SSH/daemons и чужие проекты не разрешены.

Новый cap конечен; автоматическая retention и полнота шести этапов не заявляются.
Все прежние free-form voice/date-only/semantic/education/integration долги остаются.
Приватные helpers/proofs `.runtime/headroom-release`. [Публичные pins и прогноз](../operations/PR138_RELEASE_PREPARED_2026-11-30.json).
