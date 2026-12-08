# PR153: точный выпуск подготовлен; установка требует отдельного решения

8 декабря 2026. Новое разрешение владельца на один час подготовки PR153/source62b3dc2:
06:37:23–07:37:23 UTC (09:37:23–10:37:23 МСК). Scope: read-only reconciliation,
exact images, stock prepare/inspect/capacity, protected PC custody/isolated restore,
review package. Установка, удаления, Telegram tests, paid AI, Google, брифинги
и merge не разрешались и не выполнялись. Старые окна не продлевались.

## Источник и пакет

AGENTS/STATUS/current handoff прочитаны. Чистый git, origin/fetch/main/actual PR/CI
сверены; main f5ff8b2. Ветка codex/pr153-release-preparation от 2e65aad,
без нового worktree/переключения на main/чужих изменений/application edits.
[Draft PR153](https://github.com/v71369322-lang/ai-command-center/pull/153) остаётся
open/unmerged, база unmerged PR152 codex/telegram-send-failure-diagnostics/d9901b9.
Source `62b3dc289497d63fd5e19249a7a80e991d40b8fb`; фактический merge2f013341 и source tree0e05e304 совпадают.
[CI274](https://github.com/v71369322-lang/ai-command-center/actions/runs/47993555766)
повторно SUCCESS: main3742 passed/1 skipped/2 warnings; infra1014/speech44 отдельно,
все штатные container/restore/security/Ubuntu gates PASS. Это synthetic CI, не VPS acceptance.

Candidate: `b11b07f58483d1e570f9fafcaa10f8d35a322b4a01e68631740da0222e7a9df9`.
Preparation: `71c913edb0d4e0d16520259b0e7ec3fbf597c0ba7b6e9d23cb74e89700deb6b7`.
Каталог: `/home/acc-control/jarvis-resume-contention-62b3dc2-release/candidate`.
App: `sha256:2fb290b1b43035f6a1e78dd28b32b3b5289e8023c9b9ffd3f98535667b1d5baa`.
Speech: `sha256:b2ada80e25b39ef9f8524b8fe4485f8e22dd8f8f1d8950ddc7921340335aeeed`.

Образы собраны из exact SHA; **14 module hashes** каждого независимо проверены
в disposable networkless/read-only containers без credentials. Включён telegram_control,
чтобы проверять неизменённые owner guards вместе с voice_worker. Старые image labels
не менялись, временный prepare tag восстановлен в прежний image. Stock prepare/inspect
PASS, candidate не активирован, install/activation/retention grants отсутствуют.
Migration hash, DB/Redis images, data root и owner login сохранены. Новые staged
voice/Calendar profiles меняют только source/binding версии кандидата. Существующие
ключи/модель/настройки сохранены; live bindings не переключались, Google не вызывался.

## Работающий сервер и данные

Работает PR152/source d9901b9, оба журнала VERIFIED. Те же пять container ID/image/start,
running/restart0/noOOM/nonprivileged; primary PG тот же с 27 октября. Rootless/runtime
policy и Calendar binding прошли штатные проверки. Developer worker/broker/watchdog
выключены. Apply/reconcile/restart0. Исторические failed/error в systemd journal
сохранены в metadata; это не новые ошибки и не исправленные этим этапом журналы.

Audit/ledger PASS; OPEN159/recoveryFalse/actual4/reserved0/uncertain0. Это финансовое
uncertain, не Telegram delivery. Telegram ready/voice IDLE, heartbeats свежее120s.
Брифинги выключены/profile events0. Личные записи:59; fingerprints records/projects/
priorities/deadlines/effort и все3 старые SENDING/UNCERTAIN совпали с последним PR152
snapshot и новым baseline. Их не очищали и не повторяли. Private texts не экспортированы.

Свободный общий диск 6695661568 → 6247485440 B.
MemAvailable 5495404 kB → 5489120 kB.
Это два наблюдения, не длительный benchmark. Образы занимают место; очистки образов0.
Другие проекты и CRM VPS не затрагивались. Скорость Telegram этим этапом не измерялась.

## Ёмкость и три предложенные копии

Все **37** архивов/latest и квота512МиБ сохранены. Used488163539B,
free48707373B. Свежий RAM-only pg_dump: initial
12147853B, перед упаковкой 12150252B.
Stock forecast: archive assumption24431576B, три будущие
копии и штатный growth reserve; required75391880B. Размер оценивается
как двукратный измеренный dump с64КиБ allowance; это не гарантия максимального dump.
Все реальные writer/per-dump/disk quota checks сохраняются.

Статус **EXACT_ROTATION_PROPOSED**, удалено0. Только следующие три старые копии
предлагаются к будущему отдельному решению, всего **32264087B**:

| Серверный файл | Байты | SHA-256 |
| --- | ---: | --- |
| `backup_9b05145d58654af6a19793a15dbe8b92.enc` | 10713848 | `5b50d624a0ff9a20dc6e31973fec9da7c9025aa79529a7b20b6368655db8c804` |
| `backup_26b1dbdf5fdf4edcb0b18b0866629dda.enc` | 10722055 | `a0b6eb21f619b595094bd06c3007a91f9d760928093e856451d826a0b3cb1ecf` |
| `backup_603ecebe9fe243e585b5f9fc9c9222c4.enc` | 10828184 | `045708605a7fcab4ef2eafc0f400e8d398e8f452efbea99052223e470ab2fe35` |

Latest/current/previous/newest-per-bundle защищены stock механизмом. Остальные34
архива не входят в предложение. Все3 originals сохранены на protected PC; независимые
AEAD/header/dump checks и **3 full isolated restores** с audit anchor/interlocks PASS.
Network none/tmpfs512МиБ/memory1ГиБ/CPU0.5/TCP127.0.0.1 readiness, disposable targets
удалены. Primary не восстанавливалась. После exact удаления расчётный free
80971460B. Перед действием пересчитать forecast/protected set/pins;
при изменении списка/размеров/SHA/preconditions остановиться, не расширять разрешение.

## Защищённое восстановление

release-review.enc: **3255553B**, SHA256 `3592ca74b162c711860b21f5614cb90f70ea1d1c8fc26c0b7f5df8de98327202`.
Есть на VPS и PC `C:/Users/Zver/.codex/private-backups/jarvis-2/resume-contention-release-20261208-063723`; ACL owner/SYSTEM, inheritance disabled.
Независимая PC decrypt в RAM проверила source bundle, prepared files, candidate/
previous digests, exact images/14 module pins, migration/DB/Redis/login, Telegram/
voice binding, сохранность Calendar profiles/keys. Ключ расшифрования backup и
plaintext dump оставались в RAM, на диск не писались.

Статус **STAGED_CAPACITY_BLOCKED_NOT_INSTALL_READY**: пакет проверен, installedFalse,
install_readyFalse. DB dump/model/image payloads и backup encryption key в capsule
не включены. Восстановление требует отдельных ciphertext DB archives, protected key,
образов/модели и предыдущего installed/voice-accepted checkpoint PR152; все сохранены.
Rollback только после проверки data/binding compatibility и отдельного exact решения,
без автоматического restore-over-primary.

## Следующая разрешаемая операция

Отдельное часовое разрешение на **только три exact файла таблицы**, затем условную
установку PR153/source62b3dc2/candidateb11b07f5/preparation71c913ed и live Telegram
acceptance. Без прочих удалений/изменения квоты/paid AI/Google/briefings/merge.
Сначала свежая read-only reconciliation CI/installed predecessor/pins/proposal и
повторная PC custody verification. Retention только stock interlocks при полном
совпадении preconditions. Затем capacity PASS, fresh prebackup/full isolated restore/
PC custody, exact install record, один apply/postchecks/journals. После ошибки/timeout
проверить фактический target; не повторять apply вслепую. Reconcile только штатный,
без ручной подмены журналов, при всех выполненных preconditions.

Критерий live PR153: fresh stop/owner card/resume при обычном работающем voice worker,
без временной operator pause и paid rights; старые задачи не возобновлять. Затем новый
read-only text/owner voice вопрос: полный ответ и SENT/видимость Telegram. Нельзя
выдавать ack/ASR/offline replay за доставку. Старые UNCERTAIN не повторять.
Последний PR152 live voice51.997s/text9.548s остаётся последним замером; этот выпуск
не доказывает ускорение. Общий этап3 частичный; autonomous developer не включается.

Private checkpoint .runtime/pr153-release.
[Точные metadata](../operations/PR153_PREPARATION_2026-12-08.json).
