# Enumerated personal dictation — local development checkpoint

Scope: the owner continued Stage2 development after installed PR129. This slice
adds explicit list headings to the existing reviewed mixed-message path only.
No VPS access, deployment, merge, paid AI, model change/download, new Calendar
scope/write or other project changes. Production last observed8239478 at14:54UTC;
that dated observation is not a current-health claim. Stage2/6 remains incomplete.

Example: “Первое купить упаковку. Второе идея: новая коробка. Третье напомни завтра
в9:15 позвонить.” Also supports consecutive numbered lines1.–8. or1)–8).
Requires an intact sequence1..N,2–8points, beginning at the start of the source
(apart from whitespace), and a known request starter after every heading.
Missing/duplicate/out-of-order/oversized lists, mixed heading styles, date/ranking
wording, quoted or incompletely quoted examples refuse enumeration. Nested angled,
curly double and straight single/double quotes remain data. Unnumbered extra
explicit requests prevent heading stripping; original explicit-marker review
remains the fallback. No free-form language/semantic understanding claim.

Offsets retain ALL original text/headings. Only the parse input strips headings,
after validating the complete source. The existing source time/timezone, project
hints, personal parser and reminder validity guards produce proposed documents.
Unsupported/negated actions, unknown meeting times and invalid reminder minutes
remain visible without a save document/button. No guessed deadline or Google write.

Each supported point requires its existing actual observed Telegram item callback.
No automatic batch save, fabricated owner Update, synthetic child Inbox row or
new authority mechanism. Existing source/hash/observed-card/epoch/revision/expiry/
one-save guards retained. Audit accepted text and captured_text remain exact raw
spans; personal titles omit headings. Existing accepted-history reconstruction is
unchanged; old revision cards still fail current-revision checks. Refresh/review
cannot silently expand permissions. Voice still requires transcript review first,
then per-item review. Raw/corrected text/audio provenance are unchanged.

Local45 new offline cases and22 existing mixed-review unit cases PASS (67 total,
not additional independent suites). Ruff and generated contracts PASS. Five new
PostgreSQL integration cases cover both typed formats, raw/corrected mock voice,
raw span/audit/project preservation, individual clicks/deduplication, reconstructed
records and forged negated slot refusal; final CI results below. Docker daemon unavailable
locally: no local PostgreSQL/container or live Telegram/Google/phone claim.
Public mocked HTTP/transcription is not real speech recognition or provider use.

Branch depends on installed-but-unmerged PR129/codex/telegram-admission-recovery;
retain predecessor implementation and documentation chain. No second worktree,
merge or retarget. New server release requires a fresh exact package and approval,
plus backup-capacity reconciliation: last quota free8,689,002B. No cleanup from
this local development authorization.

## Final verification

Draft PR130: https://github.com/v71369322-lang/ai-command-center/pull/130
Final application HEADbfdef130f06b6a766ab36d3cecdf2cdc7e96ab51;
base PR129/codex/telegram-admission-recovery8239478068faac40e7d238e9caf263d83ac03f25;
merge-ref6f2645bb795eb5b0fcb36d997705366cc676a50a.
Head and merge-ref have identical tree0dfbe4971a267beeadf7a9102e6d4f4f36ed220f.
Final CI46159204927 SUCCESS, both jobs complete:
3086passed/1skipped/1warning in564.68s, infra1014passed, speech44passed.
Local67 tests are included in the full suite; all these suites overlap, not summed.
Five new real PostgreSQL cases PASS in this final suite, not on the local PC.
Source-pinned container/restart/persistence/isolated audit restore and runtime
boundary checks PASS on the exact merge-ref. Dependency/static security gates PASS.
No real Telegram/Google/phone/VPS acceptance or acoustic quality improvement follows
from public mock transcription and HTTP. Full cloud verification explicitly reports
the final merge-ref; earlier superseded runs are excluded from final evidence.

Final review added explicit refusal when quote masking would consume original
words as heading whitespace, and when out-of-range/zero-padded numeric labels
would otherwise disappear inside the last item. Those guards preserve all words;
no checks were disabled to obtain PASS. Direct unit coverage and final CI include
both repairs. No schema, dependencies, services, permissions or model changes.

The documentation evidence is saved on a separate descendant branch so application
HEAD stays the verified commit above. Future deployment needs new exact preparation
and owner approval; do not reuse PR129 installation windows, cleanup grants or a
historical server snapshot. Stage2 remains incomplete pending installation/live
acceptance and the other open voice/MVP checks in the roadmap.
