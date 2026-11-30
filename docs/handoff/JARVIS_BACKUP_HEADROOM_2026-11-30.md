# Запас backup storage: подготовка следующего выпуска

30 ноября02:45UTC /05:45МСК: разрешённый PR137/ece8924 **не устанавливался**,
архивы не удалялись, приём не останавливался. Fresh source/package/CI inspection
PASS, но размер базы за ночь вырос. RAM pg_dump7721986B; encrypted upper7726522B.
Три копии+2MiB требуют25276718B, согласованная ротация дала бы24967772B:
**не хватает308946B**. Условия не ослаблялись, apply attempts0/delete0.
[Проверяемый снимок](../operations/PR137_FRESH_CAPACITY_BLOCK_2026-11-30.json).

Действующий bf622ca/eb834ebd, оба VERIFIED,5контейнеров running/noOOM/restart0,
OPEN117/auditPASS/actual4/reserved0/uncertain0, voiceIDLE, briefing off. Stock quota
по-прежнему256MiB, free4423162B. На filesystem свободно около22GB. Новый paid AI,
Telegram/Google вызов или изменение SSH/daemon/другого проекта не выполнялись.

Вместо тесной ротации готовится ограниченная поправка: shared backup ciphertext
storage cap **512MiB** вместо256MiB. Это storage quota, не RAM, подписка или AI.
Используется существующий диск; не создаются новые сервисы/доступы. Тот же cap
применяется к stock writer и read-only capacity inspection. Per-dump64MiB,
filesystem reserve1GiB, криптографическая проверка и isolated restore не меняются.
Новый cap не активирован. Без его отдельного точного подтверждения не использовать
новый operator writer для создания backup и не развёртывать новую версию.

После разрешения нового source и cap512MiB ротация этих трёх архивов **не нужна**:
их и protected history сохранить. Сначала fresh preconditions/stock prebackup
под новым точно согласованным storage cap с прежним bundle источника, protected
PC copy/decrypt/full isolated restore. Один штатный apply/interlocks, настоящее
owner resume, бесплатная проверка Telegram, postbackup/PC/full restore. Ошибка
apply требует сначала reconciliation фактического target, без повторного apply/
ручной подмены журналов; stock reconcile только при всех strict preconditions.
Платный AI, Calendar write, включение брифингов, merge и чужие проекты запрещены.

База — PR137/ece8924, цепочка unmerged PR136→137 сохранена. Его ранние ответы и
read-only backup-capacity входят в новый пакет. Существующий3300pass CI относится
к ece8924 и не выдаётся за финальный CI нового source. Локально37passed/6Linux-only
skipped;2новых capacity cases покрывают history выше прежнего cap без удаления
и сохранение жёсткого верхнего512MiB. Финальный CI/пакет ожидаются отдельно.

Предыдущее «разрешаю» относилось к ece8924 и точным трём архивам при достаточном
месте. Оно не разрешает увеличение лимита или иной application SHA. Перед новым
подтверждением подготовить точный tested source/images/candidate/package и
проверяемый план. Полная автоматическая retention/offsite/RPO/RTO не заявляется.
