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
Final exact CI evidence follows. Mock Telegram/rootful cloud tests are not
live VPS/rootless/systemd/phone/Calendar acceptance. No private business audio or
transcripts are committed. Docker Desktop Linux engine pipe is absent locally;
real PG/container verification relies on final CI. Before activation verify the
existing owner zone matches the separately chosen Moscow hours; no implicit zone change.

## Final verification — 29November16:48UTC

Draft PR136 remains open/unmerged, based on PR135/codex/personal-memory-search:
https://github.com/v71369322-lang/ai-command-center/pull/136 .

- Application HEADbf622ca14d95844cfe85b57eeb07154c0edc923f.
- Base3fe634fc17692bfc26fa13427c864547e4d302e8.
- Merge-refdfe3e6041af719f207b146dd4481ab0774fa21e7.
- Identical HEAD/merge tree50a7ca681247004abfb7503f358b4848dfc9bc53.
- CI46284397204 SUCCESS, both jobs success. Full suite3250passed/1skipped/
  2warnings in575.61s, including14 actual PG and22 new offline cases.
- Infra1014/speech44/local154 passed and overlap the full suite, not summed.
  Earlier sourceee8c38c/run46283455614 was superseded by the truthful web-label
  correction and is not final evidence. npm is absent from the local PATH;
  actual web build/mobile browser verification passed in final CI.
- Ruff/generated contracts/secret checks and scoped Bandit PASS. Full locked
  audits0 Python/npm advisories,0 medium/high Bandit,125 retained reviewed low.
  The two retained warnings concern Starlette testclient/httpx deprecation and
  an existing Pydantic alias warning in password tests; no checks were disabled.
- Source-pinned cloud images, encrypted backup into distinct networkless PG,
  restart/persistence, independent watchdog, runtime/permission gates and Ubuntu
  prerequisite probes PASS. Legacy coding/mock publisher tests are regression
  checks, not activation of an autonomous developer or real publishing.

Evidence is a separate descendant codex/briefing-schedule-evidence branch;
tested application HEAD/merge-ref remain fixed. No extra docs PR or worktree.
Rootful/synthetic evidence does not establish live VPS/rootless/systemd/phone/
real Calendar acceptance. No live schedule, source, controls, data or services changed.

Hour selection remains pending; no live command/configuration is sent. A future
combined release needs fresh exact VPS reconciliation/preparation/approval and
backup capacity resolution (last known6,572,039B was insufficient for a dump).
Expired installation/cleanup grants are not reused. Next route: live acceptance
of the combined local Stage3 package when specifically authorized, then controlled
semantic context/model integration and remaining Stage2 free-form/date-only gaps.
Growth/mentors, business read-only connectors and advanced analysis remain later
stages. This slice does not mark Stage3 or the whole assistant complete.
