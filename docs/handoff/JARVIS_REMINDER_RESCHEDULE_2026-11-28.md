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

Local parser tests PASS18; Ruff and contract exports PASS. Ten new PostgreSQL cases
are included for CI (not yet claimed passed). Local Docker daemon unavailable;
no local database/container/live Telegram/phone/Google acceptance claim. Mock Bot
API is not real delivery. No acoustic recognition change is claimed.

Base is installed-but-unmerged PR130/codex/voice-enumerated-review, retaining the
preceding documentation chain. Final application HEAD, PR merge-ref and CI result
will be recorded after verification. No source label relabeling or weakened gates.
A future release requires fresh exact preparation/approval and backup capacity
reconciliation (last observed free quota4,601,488B); no retention deletion here.
