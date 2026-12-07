# Проверка запаса и предложение ротации резервных копий

7Dec PR150 live acceptance: все40прежних DBarchives/latest/byteSHA сохранены,
used499121495B/free37749417B/quota512MiB unchanged; backup/restore/delete0 в новом
read-only scope09:38:53–10:38:53UTC. ProtectedPC диагностические metadata дополняют
предыдущие pre/post restore proofs. Исторический encrypted pending checkpoint
сохранён без перезаписи; новый recoverycipher/DBbackup не создавались, backup key
в этой фазе не читался. Перед следующим выпуском нужна новая capacity проверка.
[Точная приёмка и границы custody](../handoff/JARVIS_PR150_VOICE_ACCEPTED_2026-12-07.md).

7Dec11:47MSK: PR150 installed/обаVERIFIED. Новое exact owner window
08:29:08–09:29:08UTC; сняты только4согласованных серверных дубликата31907648B.
Fresh PC AEAD/exactSHA/four full restore proofs/interlocks PASS, отдельный
retention journal VERIFIED. Прочие37архивов byte/SHA сохранены, quota512MiB
unchanged. После удаления free72736273B, fresh3-copy forecast72446060B READY.
Pre/automatic apply/post дают40архивов, used499121495B/free37749417B. Pre/post
full rootless networkless audit restores и независимые PC decrypt PASS; installed
checkpoint independentlyPCverified, acceptancepending честно сохранён. PC originals
удалённых копий не удалять. На диске08:46:56UTC free8691843072B. Новая cleanup/
quota expansion не разрешена; перед следующим выпуском fresh capacity check.
[Exact4files, custody, recovery и журналы](../handoff/JARVIS_PR150_INSTALLED_2026-12-07.md).

7Dec PR150 preparation: quota512MiB/all41archives/latest unchanged, delete0.
Used496042287B/free40828625B; fresh RAM dump11593110B, stock3-copy forecast
requires72049028B. Proposal4exactoldduplicates31907648B, projected free72736273B,
margin687245B: fresh recheck and actual post-prebackup budget check required.
All4originalciphertexts protectedPC/decrypt/full rootless isolated audit restore
PASS, targetsremoved. Exact candidate/inspect/encrypted PC review package PASS;
install_readyFalse, no cleanup/quota expansion authorized. Для4exact unlinks и
условной установки нужен отдельный новый grant; иных файлов автоматически не трогать.
[Exact4files, custody, recovery и conditional install plan](../handoff/JARVIS_PR150_PREPARATION_2026-12-07.md).

6Dec18:28MSK: PR149 installed, оба VERIFIED. По новому точному owner grant
15:04:20–16:04:20UTC сняты только5согласованных серверных дубликатов38618061B;
отдельный fsynced retention journal VERIFIED, originalciphertexts protectedPC,
fresh AEAD/SHA и пять полных isolated restore proofs PASS. Остальные38архивов
сохранены byte/SHA. После удаления free74639145B, свежий stock3-copy forecast
70092026B READY. Созданы pre/automatic apply/post, итог41архив, used496042287B/
free40828625B/quota512MiB unchanged. Pre/post full rootless networkless restores
и независимая PC decrypt PASS; encrypted installed checkpoint PC verified.
Automatic retention off; новые удаления/расширение квоты этим не разрешаются.
Перед следующим выпуском нужна новая capacity проверка.
[Установка, exact5files, custody и recovery](../handoff/JARVIS_PR149_INSTALLED_2026-12-06.md).

6Dec PR149 preparation: quota512MiB unchanged, all43archives/latest preserved.
Used500849828B/free36021084B; fresh RAM dump11206928B, stock3-copy forecast
requires69731936B. Proposal5exactoldduplicates38618061B, projected free74639145B.
All5originalciphertexts protectedPC/decrypt/full rootless isolated audit restore
PASS; delete0, install0. No automatic cleanup or quota expansion.
[Exact5files, custody, recovery и conditional install plan](../handoff/JARVIS_PR149_PREPARATION_2026-12-06.md).

5Dec22:30MSK: PR148 fresh voice acceptance PASS. Дополнительный encrypted
installed-recovery package independently PC-verified, прежний pending cipher
сохранён. DB backup/restore/deletion/quota changes при acceptance0; все43архива,
used500849828B/free36021084B и quota512MiB unchanged. Перед следующим выпуском
по-прежнему необходим fresh capacity check.
[Voice acceptance и custody](../handoff/JARVIS_VOICE_LATENCY_ACCEPTED_2026-12-05.md).

5Dec PR148/ad91ec0 установлен: все40прежних архивов сохранены+3новых,
deletions0 в install scope, quota512MiB unchanged. Used500849828B/free36021084B.
Pre/post full rootless networkless audit restores и независимые PC decrypt PASS;
installed checkpoint PC verified. До следующего выпуска нужна новая fresh capacity
проверка; нынешний остаток не разрешает cleanup или quota changes автоматически.
[Установка, копии и восстановление](../handoff/JARVIS_VOICE_LATENCY_INSTALLED_2026-12-05.md).

5Dec PR148 подготовлен, НЕ УСТАНОВЛЕН. Новое точное owner window17:24:45–18:24:45UTC:
только4старых серверных дубликата28194122B сняты после fresh custody/decrypt/SHA/
stock proposal и сверки четырёх full isolated restore proofs. Все40прочих архивов/
latest сохранены, quota512MiB unchanged, used468365345B/free68505567B. Final stock
measured3copy forecast67249730B READY_WITHOUT_ROTATION; размер и запас требуют
новой проверки перед install. Копии4архивов сохранены на private PC, отдельный
retention journal VERIFIED; deployment/activation journals не менялись.
[Точный список, готовый пакет и восстановление](../handoff/JARVIS_VOICE_LATENCY_PREPARED_2026-12-05.md).

30Nov PR143/89ec856 installed: all30previous archives preserved+3new, delete0,
active512MiB unchanged; used382705063B/free154165849B.
Fresh RAM dump8063076B, stock measured forecast2x(dump+
65536B)/copy +2MiB shared reserve requires50868824B for3copies;
not universal3x65MiB guarantee. Writer/per-dump/fs guards unchanged, actual
post-prebackup remaining budget checked before runtime mutation. Pre/post PC
decrypt/full isolated restores and installed recovery PC proof PASS.
[Current installed evidence](../handoff/JARVIS_TASK_EFFORT_INSTALLED_2026-11-30.md).

30Nov PR142/fe918a4 installed: all27previous archives preserved+3new, delete0,
active512MiB unchanged; used358486293B/free178384619B.
Fresh RAM dump7991677B; measured stock forecast2x(dump+65536B)/copy +2MiB shared
reserve requires50440430B for3copies; not universal3x65MiB guarantee. Writer/per-dump/
filesystem hard limits unchanged; actual post-prebackup budget checked before apply.
Pre/post PC decrypt/full isolated restores and installed recovery PC proof PASS.
[Current installed evidence](../handoff/JARVIS_TASK_DEADLINES_INSTALLED_2026-11-30.md).

30Nov PR141/77b6846 installed: all24previous archives preserved +3new, delete0,
active512MiB unchanged; used334481520B/free202389392B.
Pre/post PC decrypt/full isolated restores and installed recovery PC proof PASS.
[Current installed evidence](../handoff/JARVIS_DEPARTMENTS_INSTALLED_2026-11-30.md).


30Nov05:33UTC: current PR140/d497f17 installed, both VERIFIED. Storage cap512MiB
unchanged, used310653857B/free226217055B. All21previous DB archives
preserved+3new, delete0. Pre/post independent PC decrypt/full isolated restore PASS.
[Current installed proof](../handoff/JARVIS_WORKLOAD_INSTALLED_2026-11-30.md).

Older snapshots below retain their dates.

30Nov03:47UTC: PR138/3cf2e05 installed and both journals VERIFIED after explicit owner
approval. Current shared storage cap512MiB, used287252446B/free249618466B. All18
original DB archives preserved, +3 new, no deletions. Automatic retention remains off.
[Installed proof and recovery](../handoff/JARVIS_PR138_INSTALLED_2026-11-30.md).

Earlier proposed/not-activated paragraph below records the pre-install state.

Предлагаемая поправка30Nov повышает shared ciphertext storage cap до512MiB.
На действующем bf622ca остаётся256MiB; новый cap не активирован и требует
отдельного точного deployment/operator approval. Размер одного dump64MiB и
filesystem reserve1GiB сохраняются. При текущих264012294B это позволяет оставить
архивы на сервере; для ближайшей установки ротация не понадобится.

Новая операторская команда `python -m command_center.deployment backup-capacity
--active-state /home/acc-control/f30/state` только читает. Она не является
разрешением на ротацию, не удаляет файлы, не создаёт backup/lock, не меняет quota
и не включает автоматическое удаление. Cap задаётся версией stock writer/helper;
его изменение не разрешается одним результатом capacity inspection.

Используются существующий verified deployment и VERIFIED activation, shared lock
уже существующего deployment.lock и штатная криптографическая verify_backup.
Проверяются owner/mode/type/nlink файлов, контрольные суммы dump, стабильность
inventory/latest/deployment/activation до и после чтения. Чужие directories и
проекты, БД/AI/Telegram/Google не вызываются. Содержимое dump/ключи не выводятся.

По умолчанию резервируются три копии максимального размера среди проверенных
архивов плюс общий запас2MiB. Это **оценка**, не свежий pg_dump и не гарантия
будущего размера. `--archive-bytes N` задаёт более свежую измеренную оценку;
`--reserve-copies 1|2|3` меняет количество резервируемых копий.

Всегда защищены latest, все копии текущего и предшествующего bundles и новейшая
копия каждого более старого bundle. Не-DB recovery artifacts учитываются в quota,
но никогда не выбираются к удалению. Среди оставшихся выбирается минимальный
префикс старейших архивов, достаточный для заданного запаса. Если недостаточно,
результат BLOCKED_PRESERVED_HISTORY не содержит частичного списка удаления.

READY_WITHOUT_ROTATION означает достаточную quota при заданных допущениях.
EXACT_ROTATION_PROPOSED содержит точные filenames/bytes/SHA256 и предусловия;
это не инструкция немедленно удалить файлы. В ответе остаются
retention_authorized=false, deployment_authorized=false,
pc_copies_or_restores_verified=false и file_deletions=0.

Перед фактической ротацией нужны защищённые независимые копии и полные isolated
restore выбранных файлов, fresh reconciliation, отдельное точное разрешение
владельца с сроком и журнал. После ротации — штатные свежие backup/PC verification,
перед deployment его существующие interlocks. Данный helper не заменяет этот путь.

Read-only проверка VPS29Nov: free4423162B. При предположении7509762B/copy и трёх
слотах требуется24626438B; предложены три старых архива20544610B, projected
free24967772B. Ничего не удалено. Эти файлы ещё не получили независимую проверку
копий/restore для новой операции. Нельзя переиспользовать предыдущее разрешение
до18:34UTC — оно истекло. Изменение лимита также не разрешено этой диагностикой.

Это подготовка ближайшего запаса, не законченная автоматическая retention или
offsite/RPO/RTO. Если история/размеры изменились или protected history не помещается,
остановиться и согласовать новую ротацию/лимит, не ослаблять условия ради PASS.
