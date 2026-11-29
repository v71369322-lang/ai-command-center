# Personal priorities and on-demand day overview — local Stage3 slice

NOT INSTALLED. Continues the tested PR132 Decision Log chain; no main switch,
merge, VPS access, deployment, backup rotation, Calendar write or paid/model call.
Previous server installation/retention grants are expired and are not reused.

## Behavior

“Обзор дня”, “Мой день” and “Что главное сегодня” reuse the existing owner-only
Google agenda read path. In assistant mode, the reply combines the actual Google
status/events with up to three active personal tasks and counts of deferred,
delegated, waiting and blocked tasks. Done/archived records, ideas and notes never
become active priorities. Google errors remain explicit; local records still show.
External reads remain outside the global admission transaction. A stop during
the read discards the calendar response; a pre-existing stop allows local recall
without contacting Google. Repeated update IDs replay their saved response.

“Приоритет №123: высокий/обычный/низкий” sets an explicit owner preference for
an unfinished personal task. The preference is a source/fingerprint/title-hash-
bound versioned event in the existing audit chain, scoped to the same profile.
It does not alter the strict personal document schema, original capture, status,
project, deadline, reminder, Calendar or F1 execution authority. Normal is default;
setting the existing value is a no-op. Status changes preserve the preference;
archive/reclassification suppress the task in the view. A changed title does not
inherit the previous title's priority. No new service, dependency, model or schema.

Ordering is explicit priority, then original capture order, not inferred urgency,
income impact, AI recommendation or capacity estimate. Undated tasks remain
undated. Titles are marked previews (up to140 characters); source records remain
complete. The whole reply is budgeted against the actual canonical Telegram wire
limit. Reminder counts use the existing owner timezone and the selected local day;
they do not claim undelivered status or schedule another notification. Calendar
retains its own displayed timezone. No guessed deadlines or automatic scheduling.

## Verification

Local parser/ranking/transport tests and scoped static checks run before commit.
PostgreSQL integration tests cover persistent priority, replay/no-op/reset,
restart, stop/recovery, archive/restore/reclassification, completed tasks, owner
isolation, reminder date boundaries, corrupted history and the existing mock
Google lock/read/error/epoch guards. They are synthetic tests, not live Telegram,
acoustic recognition, real Google permission or VPS acceptance. Local Docker
daemon is unavailable; final source/merge-ref CI evidence will be recorded below.

### Final verified evidence — 29November14:57UTC

Draft PR133 remains open/unmerged, based on PR132/codex/personal-decision-log:
https://github.com/v71369322-lang/ai-command-center/pull/133 .

- Application HEAD7497329b4fbcb6c292f95c0f31a2982321b40223.
- Basec94c852d98984604305c345b4ff75742c9ad5642.
- PR merge-ref014d9ad6df4b3d4460b71c17aff474100a16cd7c.
- Identical HEAD/merge tree2f8a8a05c0e9a5718e5f2f477d70ccd14d50e5d4.
- CI46274180646 SUCCESS, both jobs success. Full suite3164passed/1skipped/1warning
  in552.57s;10 new actual PostgreSQL cases and17 new offline cases included.
- Infrastructure1014 and speech44 passed, overlapping the full suite. Local96
  offline cases (new17 plus prior personal/decision/reminder cases) also overlap;
  counts are not summed. Ruff/generated contracts/secret checks passed.
- Locked security audit: zero Python/npm advisories, zero Bandit medium/high,
  125 retained reviewed low findings. Scoped local Bandit had one unchanged
  reviewed B110 in the existing approval acknowledgement handler, none new.
- Source-pinned cloud images, actual encrypted isolated PostgreSQL restore,
  restart/persistence, independent watchdog and runtime/permission gates PASS.
  Legacy coding/mock publisher tests are regression checks; no live coding or
  real publisher execution was enabled. Ubuntu prerequisite probes PASS.

This is rootful synthetic cloud evidence, not live VPS/rootless/systemd/phone or
real Google acceptance. No installed revision, production data, service, model,
expense limit, access scope, Calendar event or reminder schedule changed.
Evidence is committed on separate descendant codex/daily-focus-evidence, retaining
the exact tested application HEAD and PR merge-ref. No extra docs PR or worktree.

## Route and remaining limits

Stage3 now has bounded decision recall plus this daily overview, not complete
long-term semantic memory, scheduled personal briefings or strategic intelligence.
No briefing hour or new notification recurrence is invented. Existing technical
attention alerts and schedules are unchanged. Next useful slice: a personal
evening/weekly review over recorded changes, using the existing scheduling/outbox
only after a clear schedule choice; then controlled retrieval of relevant memory.

Stage2 free-form voice splitting and structured date-only task deadlines remain
explicit debt. The five actual voice-derived tasks were operator-assisted saves,
not proof of deployed automatic extraction. ASR refinement is not the sole gate
to advancing the route. Stages4 growth/mentors,5 read-only business integrations,
and6 advanced analysis remain separate later stages.

Old code ignores the new sidecar event but retains ordinary task documents.
This compatibility does not authorize a server rollback: any release needs fresh
reconciliation, exact approval and backup capacity (last free quota6,572,039B was
smaller than a current encrypted dump). Do not delete archives or raise quota
under an expired grant. Other projects/business actions stay outside this task.
