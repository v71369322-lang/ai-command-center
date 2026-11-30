# PR141: пакет подготовлен, установка отдельно

Финальная сверка 2026-11-30T08:15:06.749254+00:00. **ПОДГОТОВЛЕН, НЕ УСТАНОВЛЕН**.
Владелец ответил «давай» на подготовку выпуска и проверку пакета. Это ограниченный
preparation-only scope 2026-11-30T08:11:34+00:00 — 2026-11-30T09:11:34+00:00; deployment,
retention, quota activation, paid/provider calls и брифинги не разрешены.
Не использовать это окно как разрешение установки или автоматически продлевать.

## Версия, CI и pins

PR141 Draft/unmerged, source `77b68460a68cc2adb0d2807be306376d94c19c31`. База PR140/d497f17 сохранена;
origin/main после fetch f5ff8b2757b1b759b08a173fdac9d3e51f84d227.
CI46374174684 SUCCESS3365passed/1skipped/1warning за801.15с. Merge-ref17c6a6e5,
tree def5be057a42e0e7510bc29e3d7e8116dfc95abe совпал с HEAD. New33cases входят;
overlap1014/44/local71 не складывать. Starlette TestClient/httpx warning и отдельный
Actions Node20/forced24 warning сохранены; Python/npm advisories0,
Bandit0MED-HIGH/125reviewedLOW. Local PG NOT RUN (Docker unavailable), Linux CI PASS.

- Candidate `137b5245df95eff76fbec6afbab857bf05cf07c0304fa8662fc6e3e84657af97`.
- Preparation `226e3fa9539e9fcbb8224c862b0705b283a775b616de8d23dfa3c46a2af9df50`.
- Source bundle SHA256 `f2de929c64f88a77a0d8ae4df48d5e8e2b270dbeef5b59ec8d40f763b7d27993`.
- App `sha256:309713b73ca481eabe0b18e41d5c0fb476b5041306600be5269311b3e7da6332`.
- Speech `sha256:077fd2a0eeab81af565f719a13e1ba5c672fef15b63f656b65387ae26f624e14`.
- Каталог `/home/acc-control/jarvis-departments-77b6846-release/candidate`.

Один exact-source build и один stock prepare/inspect. Relabel старого image0,
apply0/reconcile0/runtime restarts0. Новый staging-пакет использует прежние model,
Calendar read/write keys и capabilities, только source bindings новые. Никакого
provider-запроса, нового доступа или активации конфигурации не выполнялось.

## Сохраняемое рабочее состояние

Live остаётся PR140/d497f17, bundle f89f358333e9df81e46302439b89c75417597d1c80dc509f7abe2dbb3eba7d49,
оба журнала VERIFIED. Все5IDs/start/images совпали до/после, running/noOOM/restart0;
основной DB контейнер и данные сохранены. OPEN123/auditPASS/actual4/reserved0/
uncertain0, Telegram heartbeat свежий, voiceIDLE. Developer services не включались.
Брифинги off, attention profile неизменён. Личные записи не менялись и не
переносились в публичные артефакты. Новые Telegram/Google/paid calls0.

Все24archive names/bytes/SHA и latest совпали до/после, удаления0. Действующий
backup cap512MiB не менялся; used310653857B/free226217055B.
Штатный forecast READY_WITHOUT_ROTATION, remove_exact_files пуст. Дополнительно
проверен запас под3архива по65MiB+2MiB; это не разрешение создавать их без install
scope. Старые архивы сохранять. Автоматическая retention не добавлена.

## Защищённая копия пакета

Owner/System-only PC `C:/Users/Zver/.codex/private-backups/jarvis-2/departments-prepare-20261130-0811`. Ciphertext 2792456B,
SHA256 `f142c10cef13461e22192f30759c5d8f5f10aeeeb8ea31c22e8cf40aeefc985e`. Независимая расшифровка в памяти подтвердила все
source/prepared file pins, прежнюю модель и Calendar keys/capabilities. DPAPI/key
не выводились, plaintext key/dump0. Это подготовленный recovery/config package,
**не свежий DB backup**, без model/image payload; полный offsite/RPO/RTO не заявлен.
Свежие pre/post DB backups с decrypt/full isolated restore нужны при установке.

## Конкретный следующий scope для отдельного разрешения

Установка **PR141/77b6846**, именно этого candidate/preparation и действующего
cap512MiB, без его изменения; новое часовое окно от ответа владельца:

1. Fresh source/CI/target/journals/archive/custody/capacity reconciliation. Если
   точные preconditions изменились — остановиться до apply, не ослаблять gates.
2. Stock fresh prebackup, защищённая PC copy/decrypt/full rootless networkless
   disposable restore/audit anchor. Сохранить все24существующих архива.
3. Один штатный apply с existing interlocks/activation backup. При ошибке сначала
   фактический результат; повторный apply/ручная подмена журналов запрещены.
   Stock reconcile только при всех exact preconditions и postchecks.
4. Настоящий owner resume, если требуется, без возобновления старых cancelled.
   Максимум8public disposable test records:6CRM,1маркетинг,1без метки. Проверить
   направления и две страницы, exact next phrase/full original links, затем
   done/archive exclusion и authoritative project mismatch. Реальные задачи/
   приоритеты/назначения/напоминания не менять, их fingerprints/counts сверить.
   Архивировать только созданные тестовые IDs. CI не заменяет этот live acceptance.
5. Postbackup/PC decrypt/full isolated restore, финальные VERIFIED journals/
   images/permissions/heartbeat/OOM/ledger checks и installed recovery copy.

Платные AI, Google reads/writes, включение брифингов, merge, удаление архивов,
SSH/users/units/firewall/credentials/другие проекты не входят в этот scope.
Сохранённые личные напоминания не переносить и не отключать ради теста.

Функция — read-only направления по явным меткам и полные project lists по страницам;
не NLU/структурированный редактор направлений/завершение всего этапа3.
[Feature handoff](JARVIS_DEPARTMENTS_2026-11-30.md).
[Публичные pins и фактическая сверка](../operations/PR141_RELEASE_PREPARED_2026-11-30.json).
Приватные operator checkpoints: `.runtime/departments-release`.
