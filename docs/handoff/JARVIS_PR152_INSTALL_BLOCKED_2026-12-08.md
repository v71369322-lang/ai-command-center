# PR152: установка остановлена до удаления — изменился расчёт места

8 декабря 2026. Владелец разрешил новый час 03:02:55–04:02:55 UTC
(06:02:55–07:02:55 МСК): только три ранее перечисленные серверные копии,
условная установка PR152 и Telegram-проверка. Старое окно не продлевалось.

Свежая read-only reconciliation прошла: по-прежнему PR151/source6c5853d,
оба журнала VERIFIED, те же пять container ID/image/start, restart0/noOOM,
audit/ledger PASS, OPEN156/recoveryFalse/actual4/reserved0/uncertain0,
Telegram ready/voice IDLE, брифинги off. Все38 архивов/latest сохранены.
Финальный CI273 source d9901b9 повторно SUCCESS. Код не менялся.

До удаления заново выполнен штатный capacity inspect со свежим RAM-only dump.
Dump вырос с12062743 до12067138B. Расчёт требует
74893196B; после трёх удалений было бы74888511B: не хватает
**4685B** расчётного резерва. Это не отсутствие общего
диска, а отдельная квота backup512МиБ. Механизм теперь предлагает четыре файла.
Разрешение на три не расширялось: удалено0, apply0, рестартов0, Telegram tests0,
paid/Google/briefings0. Установка **НЕ ВЫПОЛНЕНА**; live voice acceptance прежняя.
Первый локальный capacity helper имел неполные predecessor metadata; исправлен
до remote capacity-запроса, без изменения прав или серверных данных.

## Обновлённый конкретный список

Первые три — прежние, четвёртая дополнительная. Всего38985819B
(37.18МиБ); расчётное свободное место после них84982635B.
Latest/current/previous и новейшие копии каждого bundle защищены stock policy.
Остальные34 архива не входят в предложение.

| Файл | Байты | SHA-256 |
| --- | ---: | --- |
| `backup_8ee2369a78d6416abb092a9a04d455b8.enc` | 9402363 | `f95693b46c05adf3d36a42e4f1a66af20f2f510e6f76e7fb8007909dd56ac1e0` |
| `backup_23b0cd0d3fc446c4a8538b6ac6163157.enc` | 9412474 | `efcdc2811b2bda1a4086678327395a75e5b1be805fc04ac4c8b1a3c31593df83` |
| `backup_7d25958d80024eb08d816b0df2cc5a82.enc` | 10076858 | `57826af2088a11d6b63ebd7de04b947a83ee5be247aae3578f78d287f9a953c3` |
| `backup_cc75220769e7448cb481938556fe87da.enc` | 10094124 | `b876c0f525ae841cc33237d5b576c284648c8078cf452f755a14c84c2728a880` |

Все четыре originals на защищённом ПК независимо проверены AEAD/header/dump.
Первые три full isolated restores сохранены из подготовки; четвёртая отдельно
прошла новый full rootless networkless restore/audit/interlock. Это два явных
непересекающихся набора 3+1, не повторное объявление одного теста. Основная БД
не менялась, все disposable targets удалены. Новых файлов не удаляли.

Candidate `e554a0252f746f34ab7050509a763db42f0824461386fde62e47d0fec1527bd2`, preparation
`a351daf53cc95d9b1015eb2263bbbb93383bf7a7aff3191e41592434dccc3085`, source `d9901b93943b362ac3f4a3c1e353407c1a56de83` прежние.
Проверенные образы/13module pins и encrypted review package из
[подготовки](JARVIS_PR152_PREPARATION_2026-12-08.md) сохранены. Его старый
capacity snapshot на три файла теперь исторический и не разрешает установку.
Новые capacity/custody/restore proofs сохранены отдельно; перед установкой
нужны свежие stock interlocks и обновлённый подготовленный пакет.

Следующее решение: новое exact разрешение на **только четыре файла таблицы**,
затем условную установку того же PR152 и проверку Telegram, с прежними запретами
на платный AI, Google writes, брифинги, другие удаления, quota changes и merge.
Сначала заново сверить proposal, SHA/размеры/protected set, PC copies, runtime,
candidate и CI. При изменении условий не удалять; после capacity PASS — штатные
свежие backup/full isolated restore/PC custody, exact approval, один apply и
postchecks. При ошибке сначала проверить фактический target; не повторять
apply вслепую. Никакой ручной подмены журналов и restore поверх primary.

Общий этап3 частичный. PR152 — диагностика; причина старой недоставки голоса
ещё не доказана. Новых voice samples до установки диагностики не запрашивали.
[Точные metadata](../operations/PR152_INSTALL_BLOCKED_2026-12-08.json).
