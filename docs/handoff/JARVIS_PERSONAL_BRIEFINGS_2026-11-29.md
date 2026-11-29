# Opt-in personal briefings through the existing attention schedule

LOCAL IMPLEMENTATION, NOT INSTALLED/ACTIVATED. Based on verified PR135/source
3fe634fc17692bfc26fa13427c864547e4d302e8 and its descendant evidence. Owner asked
to continue scheduled briefings; a separate question about Moscow delivery hours
is pending. Suggested hours are examples, NOT an active configuration or consent.
No VPS, deployment, merge, retention/quota action, Calendar/paid AI/model call,
new service, daemon, dependency, table, schema or role. Existing unmerged chain
and F1 authority/source/lease/verifier/broker/watchdog boundaries remain intact.

## One schedule, existing outbox and explicit owner controls

Default: no personal briefing profile. Existing technical behavior is unchanged.
“Мои брифинги” reads status; “Предпросмотр утреннего/вечернего/недельного брифинга”
reads a preview without activation. One explicit owner message can select all
three distinct slots: “Брифинги: утро 09:00, вечер 21:00, неделя вс 18:00”. Weekday
accepts пн–вс. These are setup examples; choose hours before live activation.
“Брифинги: выключить” is permitted even during normal stop/recovery. Enabling is
blocked while stopped. Existing owner timezone/quiet hours must already exist;
slots in quiet hours and duplicate/ambiguous inputs are refused. No guessed zone.

The owner command atomically uses the existing attention schedule writer and
its version/idempotency rules under the same Control/audit lock. Only the explicit
report times/enabled flag change; existing timezone/quiet hours are preserved.
The checked profile event selects personal content and binds exact attention
version/hash. It is not a second scheduler, queue, execution authority or grant.
Replay and repeated same settings are no-ops. Changing the underlying schedule
invalidates the personal binding until a fresh explicit choice. No new API route
or public admin panel. Source commands are owner-authorized Telegram capture.

With a personal profile, noncritical routine slots are reserved for personal
briefings; disabling/stale binding suppresses those slots. It does not silently
restore unwanted routine developer summaries. Existing critical observation and
quiet-hour bypass behavior remain unchanged. Global attention disabled behavior
is unchanged. Profiles do not enable code execution, spending or business rights.

## Content and delivery

Morning reuses local day focus/priorities/reminder counts; evening and weekly
reuse checked period reviews. Google is explicitly not queried in automatic
content; owner can request fresh “Что у меня сегодня” through the existing
network-outside-lock agenda path. Live Calendar integration is not claimed broken
or disconnected, nor are absent Calendar data represented as no events. Adding
fresh automatic agenda reads outside the admission lock remains future work.
No generated recommendations, made-up schedule, quote, learning or financial data.

The existing collector/outbox handles one delivery per local date/slot, including
restart/config changes. Weekly slot on other weekdays is explicitly suppressed.
Only slots within30 minutes are eligible; no backlog storm after downtime.
Ambiguous/nonexistent DST times skip. Quiet hours and source-bound configuration
are checked again before NEW→SENDING. Disable, stop, expiry or schedule change
cancels an unsent personal row with an actual journal receipt. Health distinguishes
known cancellation from unknown delivery. SENDING already admitted HTTP cannot
be unsent; lost replies remain UNCERTAIN and are not automatically retried.
The web activity label says a summary was skipped under delivery rules, rather
than falsely attributing every new suppression/cancellation to unchanged data.

Critical technical receipts are never reclassified as personal. New personal
suppression reasons have their own event kind; historical “unchanged” journals
are not forged/relabelled. Older readers may ignore new policy events and must
not be used for an automatic rollback without separate compatibility review.
Message previews/budgets and ordinary owner source/profile authorization persist.

## Verification, activation and route

Local parser/freshness/DST and existing personal regressions run before commit;
14 actual PG cases prepared for durable configuration, default inactivity,
shared schedule/outbox, replay/restart, weekday/expiry, disabled/stale/stopped
pre-send cancellation, critical preservation, timezone/quiet safeguards, owner
isolation, real mock-sender admission, uncertain no-retry and corrupt profile.
Final exact CI evidence will follow. Mock Telegram/rootful cloud tests are not
live VPS/rootless/systemd/phone/Calendar acceptance. No private business audio or
transcripts are committed. Docker Desktop Linux engine pipe is absent locally;
real PG/container verification relies on final CI. Before activation verify the
existing owner zone matches the separately chosen Moscow hours; no implicit zone change.

Hour selection remains pending; no live command/configuration is sent. A future
combined release needs fresh exact VPS reconciliation/preparation/approval and
backup capacity resolution (last known6,572,039B was insufficient for a dump).
Expired installation/cleanup grants are not reused. Next route: live acceptance
of the combined local Stage3 package when specifically authorized, then controlled
semantic context/model integration and remaining Stage2 free-form/date-only gaps.
Growth/mentors, business read-only connectors and advanced analysis remain later
stages. This slice does not mark Stage3 or the whole assistant complete.
