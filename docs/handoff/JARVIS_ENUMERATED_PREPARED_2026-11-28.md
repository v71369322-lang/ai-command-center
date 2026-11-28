# PR130 — prepared package and exact installation proposal

**READY FOR EXACT APPROVAL, NOT INSTALLED. No backup removed.**
Owner continued the concrete server preparation/reconciliation step after the
final local PR130 stage. Preparation-only window15:53:48–16:53:48UTC
(18:53:48–19:53:48 Moscow),28November2026. No install, activation/reconcile, stop,
restart, quota change, deletion, paid AI, model change/download, Calendar action,
Telegram send, merge, access expansion or other project modifications authorized
or performed in this preparation stage. Never reuse this as an install window.

## Source and live reconciliation

Origin/fetch verified, actual mainf5ff8b2757b1b759b08a173fdac9d3e51f84d227.
Draft PR130 remains unmerged, base PR129/codex/telegram-admission-recovery8239478.
Exact sourcebfdef130f06b6a766ab36d3cecdf2cdc7e96ab51;
merge6f2645bb795eb5b0fcb36d997705366cc676a50a;
identical tree0dfbe4971a267beeadf7a9102e6d4f4f36ed220f.
CI46159204927 SUCCESS rechecked:3086passed/1skipped/1warning,
infra1014passed/speech44passed. Overlapping suites, not summed. No implementation
changes/new CI/worktree/merge/retarget needed for this preparation checkpoint.

Initial15:54:14UTC and final16:01:20–16:01:24UTC: production8239478, both journals
VERIFIED, all five services running/noOOM and exact original IDs/images/StartedAt
unchanged. API3eb54d0be041, Telegram4d17ab9ad936, voice58a7412292b9,
DBe5a5feb649c6, Redis672aca3e5777. Developer services off; no temporary restore
containers left. OPENepoch105/actual4/reserved0/uncertain0; last Telegram heartbeat
16:01:05 and voiceIDLE16:01:08. No new-version stop observed since14:47:36 start;
this bounded observation is not permanent-uptime proof. Last stop14:47:13 was the
previous controlled cutover, not a current failure. No live test/ASR invocation.
Calendar/model custody and existing privilege/resource boundaries PASS.

## Exact prepared release

Private root /home/acc-control/jarvis-enumerated-bfdef13-release.
Previous bundle788296d4d3cadff54c384ebade21c2e6d6948ebd69b0779bb111b39412038ad9.
Candidate1781229ab1cdf4d4ed49b0e9e4b5426dfadb0d4ad4fce0f9a3ac8130785e813d.
Preparation4502cd2fcf67eeb71c3b12d46e1a329bba155439db7963c5660e721eebb2805d.
Source archiveSHA256b7be1bbbac0abc69505f40aa736ac37e5d1200d04e87b42a8f81696016e285f4.
Appsha256:d9f904bfb76443e90eded483ff4b8970f9d428e10963b822157f7ce939da8d7b.
Speechsha256:f925450ad1a70da5deae3f57307b08ec37ce7c6a089ec31da3abb9aa575facb5.
Both images source-built/pinned, no relabelled predecessor image. Explicit checked
detached checkout followed the bundle's absent-default-ref warning.
Stock prepare/profile/inspect PASS, STAGED_NOT_ACTIVATED/deployment_authorizedFalse.
Existing local app tag restored after stock prepare. Current runtime unchanged;
new profiles change source/digest bindings only, not model, Calendar keys/scopes.
No candidate activation.json, release-authorization.json or retention-operation.json.

Prepared-package.enc2,629,981B,
SHA2569c9f5b16519f8318c90677f31309d4d0c7003a2056f33e1333201b71d2efeff7.
Owner-only protected PC custody:
C:/Users/Zver/.codex/private-backups/jarvis-2/enumerated-prepare-20261128-1553.
Independent PC in-memory decrypt verifies source archive, candidate/preparation
hashes, every prepared file pin, all five live identities/starts and healthy
checkpoint, exact retention/restore proofs. Compared with protected8239478 recovery
delta: GigaAM manifest/profile unchanged except source/digest; Calendar read/create
keys, capabilities and profiles identical except source binding. No raw key or
plaintext DB dump written to disk/log/chat. Package includes source/profiles/keys/
receipts and image/model references, NOT a DB dump or image/model payloads.
This is not full independent/offsite recovery or an installation acceptance test.

## Three-file proposal — all still on server

19 server DB archives independently decrypted/checksummed.64 existing protected PC
copies independently verified; three additional older server archives copied into
the owner-only PC directory and verified, total67 PC file copies (includes historical
duplicates). Every proposed file matches name/size/ciphertextSHA/bundle/time/dumpSHA.
Each had a separate full networkless rootless PostgreSQL restore/audit anchor PASS,
primary_modifiedFalse. Existing512MiB tmpfs/1GiB adapter and final TCP readiness
retain all stock checks. Targets removed; no primary restore/RPO/RTO/offsite claim.

Only proposed removals from /home/acc-control/f30/state/backups:

| File | Created UTC26November | Bytes |
| --- | --- | ---: |
| backup_9fddf50aa22f404da48753f8e771a304.enc | 08:07:54 | 5427433 |
| backup_9d824271107a48e0922a99fd9aedcfe5.enc | 10:34:16 | 5501042 |
| backup_c405fdae198b4aa982843932bc524cac.enc | 12:23:06 | 5558246 |

Total16,486,721B; free quota would increase8,689,002→25,175,723B.
[Exact hashes, preserved newest/current/prior copies](../jarvis-2/evidence/PR130_RETENTION_PROPOSAL_2026-11-28.json).
PlanSHA2565250f970f110389c718b83a51a78e1776431a951d938ea056ba68019c788e21f.
Current8239478/bundle788296d4 and priorc837c2e/bundleb0c5037f archives ALL retained;
newest of every older bundle and latest backup_645863509630449b8d3ccac0b9810d96.enc
retained. Protected PC originals remain. Other files unchanged; quota not raised.
Exact regular-file/nonlink/owner/mode/nlink/size/hash/latest/newest and unchanged
usage inspection PASS; no apply/removal has occurred. All19 ciphertexts unchanged
at final check. Final usage259,746,454/268,435,456B; disk free32,073,228,288B.
Actual fresh dump size must still prove enough room for independent pre + stock
pre + post backups and margin; do not rely on a fixed historical dump-size guess.

## Concrete operation for NEW owner confirmation

Within ONE hour after new explicit confirmation, no paid calls/Calendar writes:

1. Fresh read-only live/candidate/PC-copy/backup-plan reconciliation. Stop if pins,
   health, latest/current/prior/newest preservation or restore proofs differ.
2. Remove ONLY the three exact server archives above using the existing bounded
   operator retention pattern/lock with new exact release authorization and own
   INTENT/result receipt. Preserve PC copies, other files, latest and quota.
3. Fresh independent prebackup, full isolated audit restore and protected PC
   decrypt/checksum BEFORE apply; check actual remaining stock+postbackup budget
   plus2MiB margin. Halt admission only through existing controls under this grant.
4. Install exact PR130/sourcebfdef13/candidate1781229a/preparation4502cd2f ONCE
   through stock prepare/inspect/exact approval/apply/postcheck gates. No bare
   compose-up shortcut. On timeout/failure inspect actual result before any action;
   no blind apply retry. Existing stock reconcile only when ALL preconditions and
   postchecks match; never replace application journals or weaken heartbeat checks.
5. After VERIFIED activation, actual fresh owner Telegram web /resume+button to
   reopen ordinary admission, no old tasks/paid/access grants. Test a public list:
   “Первое купить тестовую упаковку PR130. Второе идея: тестовая коробка PR130.
   Третье не создай встречу PR130.” Verify source intact, no auto-save, supported
   items saved only via observed owner clicks, duplicate save blocked, negated
   third point unsavable. Archive ONLY these newly created disposable test requests
   through normal reversible owner commands; leave real prior voice cards untouched.
6. Verify actual Telegram reply, existing voice/model/Calendar custody and optional
   read-only agenda. No Google event or paid AI. Postbackup, isolated audit restore,
   encrypted PC recovery evidence and final runtime/ledger checks. No fresh acoustic
   quality claim from this typed list; a real phone voice remains distinct evidence.

No automatic predecessor rollback from schema equality; pending cards are revision
bound and semantic compatibility must be established separately. Preserve independent
stop/backup/recovery paths. Unknown state, failed diagnosis/restore or insufficient
space is a real blocker, not permission for more cleanup, quota change, altered
services, another source or access expansion. Stage2/6 remains incomplete.
Private operator artifacts: .runtime/enumerated-release and exact private root above.
