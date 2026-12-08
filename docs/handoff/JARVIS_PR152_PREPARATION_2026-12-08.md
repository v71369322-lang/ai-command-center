# PR152: выпуск подготовлен, установка ожидает отдельного решения

8 декабря 2026. Владелец ответил «разрешаю» на новый час подготовки PR152/source
d9901b9: сверка VPS, точные образы и проверка установочного пакета. Окно
02:41:55–03:41:55 UTC (05:41:55–06:41:55 МСК). Это новое разрешение, старое не
продлевалось. Установка, удаления, платные AI, Google, Telegram tests, merge
и включение брифингов не разрешались и не выполнялись.

## Проверенная база и кандидат

AGENTS.md, STATUS.md и предыдущий handoff прочитаны, origin/fetch/main/HEAD,
актуальный PR и финальный CI проверены. Main на момент fetch: f5ff8b2; в него
не переходили. Чужих изменений не было. Ветка `codex/pr152-release-preparation`
от checkpoint6037c76, без нового worktree и без изменения application source.

[PR152](https://github.com/v71369322-lang/ai-command-center/pull/152) остаётся
Draft/open/unmerged, база unmerged PR151 `codex/telegram-local-read-admission`.
Финальный source `d9901b93943b362ac3f4a3c1e353407c1a56de83`; фактический merge-ref f26dc2e и source
имеют tree2e813ea4. [CI273](https://github.com/v71369322-lang/ai-command-center/actions/runs/47874987923)
повторно SUCCESS: 3739 passed / 1 skipped / 1 warning; infra1014/speech44
отдельно, все штатные container/restore/security/Ubuntu gates PASS.

Candidate: `e554a0252f746f34ab7050509a763db42f0824461386fde62e47d0fec1527bd2`.
Preparation: `a351daf53cc95d9b1015eb2263bbbb93383bf7a7aff3191e41592434dccc3085`.
Каталог: `/home/acc-control/jarvis-send-diagnostics-d9901b9-release/candidate`.

Новые immutable образы из exact SHA:

- App: `sha256:e3a58446f217e843b0e060d2db5d0831ae2f1114915afa5acce08f4639e6fd76`.
- Speech: `sha256:b3d91a94d35fae5a73f25feec0ae019e09b4199f96e37d1e1a658447c82466fe`.

13 module SHA в каждом образе независимо сверены в disposable networkless
контейнере без credentials, с read-only rootfs и ограничениями ресурсов.
Revision labels старых образов не менялись. Временный prepare tag восстановлен в
прежний sha71c049a7. Штатные prepare/inspect прошли. Candidate не активирован,
activation/installation/retention grants отсутствуют. Migration hash, DB/Redis
images, data root и owner login сохранены. Новые voice/Calendar профили меняют
только source/binding версии кандидата; существующие ключи, настройки и модель
сохранены, live bindings не переключались, Google не вызывался.

## Фактическое состояние VPS

Работает PR151/source6c5853d, оба журнала VERIFIED. До/после совпали все пять
container ID/image/start; running/restart0/noOOM/nonprivileged, основная БД имеет
прежний ID/image/start от 27 октября. Rootless/runtime policy и Calendar binding
прошли штатные проверки. Developer worker/broker/watchdog выключены. Новых
apply/reconcile/restart нет; исторические systemd failed/error counts сохранены
в metadata, не объявляются новыми failures или исправленными журналами.

Audit и внешний ledger проверены, control OPEN156/recoveryFalse/actual4/
reserved0/uncertain0. Это финансовое поле uncertain, не статус доставки Telegram.
Последние heartbeats: Telegram ready и voice IDLE, оба свежее 120s. Брифинги
отключены, изменений профиля брифингов0. Личные данные сверены read-only: 59
записей; records/projects/priorities/deadlines/effort и все 3 старые
SENDING/UNCERTAIN deliveries совпадают с последним snapshot PR151 и с новым
baseline. Среди них две ранее недоставленные voice replies. Их не очищали и
не повторяли. Частные тексты в публичный отчёт не включены.

Свободный общий диск: 7177302016 → 6730260480 B; новые образы
занимают место, очистка образов не выполнялась. RAM MemAvailable:
5481188 kB → 5470476 kB.
Это два наблюдения, не длительный ресурсный замер. Другие проекты и CRM VPS
не затрагивались. Скорость Telegram в этом scope не измерялась.

## Копии: конкретное условие будущей установки

Все **38** серверных архивов, latest и активная квота **512 МиБ** сохранены.
Использовано 490874096 B, свободно 45996816 B.
Свежий pg_dump только в RAM: первоначально 12060430 B,
перед упаковкой 12062743 B. Штатный inspect использует
оценку 24256558 B на архив (двукратный измеренный
размер с 64 КиБ allowance), три будущие копии и 2 МиБ growth reserve.
Требуется 74866826 B. Это оценка, а не гарантия максимального
dump. Квота writer/per-dump/disk и все штатные проверки остаются обязательными.

Статус **EXACT_ROTATION_PROPOSED**, удалено **0**. Stock предлагает только
следующие три старые копии, всего **28891695 B** (27.55 МиБ):

| Серверный файл | Байты | SHA-256 |
| --- | ---: | --- |
| `backup_8ee2369a78d6416abb092a9a04d455b8.enc` | 9402363 | `f95693b46c05adf3d36a42e4f1a66af20f2f510e6f76e7fb8007909dd56ac1e0` |
| `backup_23b0cd0d3fc446c4a8538b6ac6163157.enc` | 9412474 | `efcdc2811b2bda1a4086678327395a75e5b1be805fc04ac4c8b1a3c31593df83` |
| `backup_7d25958d80024eb08d816b0df2cc5a82.enc` | 10076858 | `57826af2088a11d6b63ebd7de04b947a83ee5be247aae3578f78d287f9a953c3` |

Это дополнительные копии старых releases. Latest, current/previous bundles и
новейшая копия каждого bundle защищены штатным механизмом. Остальные 35 архивов
не входят в предложение. Все три originals уже сохранены на защищённом ПК,
прошли независимую AEAD/header/dump-проверку и все **3 полных isolated restore**
с audit anchor/interlocks. Restore — rootless, network none, tmpfs512МиБ,
memory1ГиБ, CPU0.5; TCP127.0.0.1 readiness. Основная БД не восстанавливалась,
disposable targets после теста удалены. Повторные/пересекающиеся проверки не
складываются; это не доказательство RPO/RTO или восстановления поверх primary.

После разрешённых exact удалений расчётное свободное место было бы
74888511 B. Перед реальным действием заново пересчитать рост и
stock proposal: текущий запас оценки небольшой. Если список, protected set,
SHA, размеры, ёмкость или runtime/preparation pins изменились — остановиться;
никаких дополнительных удалений из этого списка не выводить автоматически.

## Защищённый пакет и восстановление

`release-review.enc`: **3187295 B**, SHA-256
`2f223b07e86b77fd6af3a5935109081c0073e7cdbfab6bb6ae46d8738c67e92a`. Есть на VPS и на защищённом ПК:
`C:/Users/Zver/.codex/private-backups/jarvis-2/send-diagnostics-release-20261208-024155` (ACL только владелец и SYSTEM, наследование отключено).
Независимая PC decrypt в RAM проверила source bundle, все preparation file pins,
candidate/previous digests, exact images/13 module hashes, migration/DB/Redis/
login-инварианты, Telegram/voice binding и сохранность Calendar profiles/keys.
В пакет включены финальные read-only proofs; plaintext ключи и dump не писались.

Статус **STAGED_CAPACITY_BLOCKED_NOT_INSTALL_READY**, installedFalse/
install_readyFalse: пакет проверен, но для места нужно отдельное решение.
DB dump/model/image payloads и backup encryption key в capsule не включены.
Для восстановления отдельно нужны ciphertext DB archives, защищённый backup
key, серверные образы/модель и предыдущий installed checkpoint PR151. Он и
старые runtime/profile directories сохраняются. Откат — только по новому
exact разрешению и после проверки data/binding compatibility; автоматического
restore поверх primary нет.

## Следующая разрешаемая операция

1. Получить отдельное новое часовое разрешение на **только три exact серверных
   файла из таблицы**, затем условную установку PR152/source d9901b9 /
   candidate e554a025 / preparation a351daf5, свежие backup/restore/PC custody
   и живую проверку доставки Telegram. Без иных удалений, изменения квоты,
   merge, платных AI, Google writes и включения брифингов.
2. Сначала read-only reconciliation actual PR/CI/source/images/package pins,
   VERIFIED predecessor, audit/ledger/heartbeats и свежего stock proposal.
   PC originals проверить заново; exact retention только штатными interlocks
   при совпадении всех preconditions. Подтверждение не распространяется на
   дополнительные файлы или изменившийся proposal.
3. После capacity PASS — штатные свежие prebackup/full isolated restore/PC
   decrypt, отдельный exact install approval record, один apply, postchecks и
   обновление журналов. При таймауте/ошибке сначала сверить фактический target;
   не повторять apply вслепую. Reconcile — только штатный и при выполненных
   preconditions, без ручной подмены журналов.
4. Проверить полный ответ на новый read-only text/owner voice вопрос и время
   доставки. ASR, ack или offline replay не заменяют SENT/реальную доставку.
   При сбое читать новый ограниченный диагностический event, не повторять
   UNCERTAIN. Обычный stop, если потребуется после установки, снимается только
   настоящим owner confirmation. Платные права этим не выдаются.

PR152 добавляет диагностику, а не доказанное исправление неизвестной причины
живой недоставки. На текущем сервере последние text PASS / voice delivery FAILED
остаются прежним результатом. Общий этап3 Jarvis 2.0 частичный; после надёжной
доставки продолжаем память/Decision Log, нагрузку и управляемую проактивность.
Автономный AI-разработчик не включается.

Private checkpoint `.runtime/pr152-release`.
[Точные metadata и proofs](../operations/PR152_PREPARATION_2026-12-08.json).
