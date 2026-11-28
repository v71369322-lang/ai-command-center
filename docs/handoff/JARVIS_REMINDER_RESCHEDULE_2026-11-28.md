# Personal Telegram reminder rescheduling — local Stage2 slice

Owner continued Stage2 development after installed PR130. This change is local,
NOT INSTALLED. No VPS access, deployment, merge, paid AI, model download/change,
Google Calendar operation/access change or other project work is authorized here.
Last server observation remains the dated PR130 installation evidence, not a new
health check. Stage2 remains incomplete.

An explicit phrase such as “Перенеси напоминание №123 на завтра в 10:30” changes
only the due time of the existing active personal Telegram reminder. Its title,
original source/fingerprint, project and identity remain intact. The reminder list
shows this example. Missing/ambiguous/past dates, unsupported clock suffixes,
unknown records and non-active/non-reminder records do not change anything.
No guessed meeting time, Google event move or silent task reactivation.

Reuse existing owner admission, control/recovery lock, CHANGED audit version,
source validation, Outbox and pre-send version/hash fence. No new schema, service,
permission system or dependencies. Relative dates use the rescheduling message's
receipt (original voice receipt when provided), never the old reminder's receipt.
A repeated Telegram update or the same requested time produces no extra change.

Only explicit time changes advance the schedule generation (the existing CHANGED
version with rescheduled=true). The latest record determines eligibility, including
moves earlier than the original date. Each generation has a distinct Outbox key;
historical keys and anchors without schedule_version retain generation1 semantics.
Category/status changes alone never authorize repeating an already queued/sent
reminder. Old pending NEW notifications are suppressed by the existing delivery
version/hash fence. Already SENDING or UNCERTAIN notifications block a move rather
than claiming to retract HTTP or retrying unknown delivery. After a completed send,
a new explicit future time intentionally schedules one further notification.

Rollback caveat: schema equality is not behavioral compatibility. The previous
collector cannot interpret schedule generations or reliably schedule earlier moves.
Before reverting after real reschedules, inspect pending generations and use a
compatible forward repair or separately approved recovery; never silently restore
old data over newer owner records.

Local parser tests PASS18 and existing personal phrase tests PASS46 (64 total).
Ruff, contract exports, scoped Bandit and current-runtime credential scan PASS.
Ten new real PostgreSQL cases PASS in final CI below. Local Docker daemon unavailable;
no local database/container/live Telegram/phone/Google acceptance claim. Mock Bot
API is not real delivery. No acoustic recognition change is claimed.

Base is installed-but-unmerged PR130/codex/voice-enumerated-review, retaining the
preceding documentation chain. Final application HEAD, PR merge-ref and CI result
are recorded below. No source label relabeling or weakened gates.
A future release requires fresh exact preparation/approval and backup capacity
reconciliation (last observed free quota4,601,488B); no retention deletion here.

## Final verification

Draft PR131: https://github.com/v71369322-lang/ai-command-center/pull/131
Application HEAD2a86557b02d81e59ec23993eafe51b0ce0f30800;
base PR130/codex/voice-enumerated-reviewbfdef130f06b6a766ab36d3cecdf2cdc7e96ab51;
merge-refdf7014fb3e0f19ed697abab11d3319a42a4e9bfe.
Head and merge-ref have identical tree76beb48cca2c64d20c070bc2d4a00aa3e21ea787.
CI46170199998 SUCCESS, both jobs complete:3114passed/1skipped/2warnings in573.39s;
infra1014passed and speech44passed overlap the full suite, not summed.
Ten new PostgreSQL cases and18 new parser cases are included in that result.
The warnings concern existing Starlette/httpx deprecation and Pydantic alias
metadata in the owner-password test, not schedule SQL or a cartesian product.

Final source-pinned container/restart/persistence and isolated encrypted backup/
audit restore checks PASS, as do dependency/static-security gates and Ubuntu
prerequisites. These are cloud synthetic/rootful checks, not VPS/rootless/systemd/
phone/provider acceptance. Local full security script could not start without uv
on PATH; the final CI dependency/static-security gate actually passed.
No real Telegram, Calendar or acoustic recognition claim follows from mocks.

The grouped schedule query scans eligible history once instead of correlated
per-record history scans; this is not a production latency benchmark. Completed
run46169036882 failed with PostgreSQL GroupingError because separate parameterized
JSON-key expressions appeared in SELECT and GROUP BY. Final code reuses the same
expression; existing/new PG checks pass unchanged. Superseded runs are excluded.

Verification documentation is on a separate descendant branch so application HEAD
remains the final tested commit. NOT INSTALLED. New exact release preparation,
capacity reconciliation and owner approval remain necessary. Stage2/6 incomplete;
future live installation/acceptance remains necessary for this capability.
