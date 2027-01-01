# Velisaria · change history

## Unreleased · combined associative recall

- Reuse the already maintained current evidence index instead of scanning unrelated pending events during combined recall; preserve exact scope, evidence order, conflicts, corrections and output shape.
- Keep the standalone and bundled learner changes in parity and add an isolated regression for scan count, restart and result mutation. See [developer notes](DEV_NOTES.md#combined-recall-reuse-the-validated-live-evidence-index--1-january-2027); no new storage schema or stable release.

## Unreleased · one-file larger monolith and inline developer guide

- Include the learner and snapshot/runtime definitions directly in `velisara_monolith_final_fixed_empathy.py`, making that one script sufficient to copy and run the larger headless program.
- Retain `velisara_runtime.py` as a compatibility reexport facade and Sanctified's separate `associative_memory.py`, with a regression checking learner-definition parity.
- Add a source reading map and developer explanations throughout the main file, including data flow, real effects, retained limitations, and explicitly unimplemented upgrade ideas with acceptance checks.
- Add isolated copied-file execution/restart coverage and update usage documentation, including the retained 50/100/20 extension-history caps. Current validation and release status belong to the [developer decision](DEV_NOTES.md#single-file-consolidation-and-inline-developer-guide--12-november-2026).

## Unreleased · repair the larger empathy monolith

- Restore the larger file's misplaced symbolic methods, overwritten startup, voice and richer organ variants while retaining the recursive design and original repository history.
- Add a quiet headless lifecycle, per-instance RNG, complete validated snapshots, failed-turn rollback, explicit JSON-lines requests and bounded feedback runs.
- Reuse Sanctified's sourced associative learner; preserve observation provenance, corrections, conflicts and the distinction between generated dreams and factual support.
- Repair empathy ordering, numeric/symbolic mood separation, mythos recounting, recursive pattern reentry, archive retention and fresh memory search.
- Add synthetic large-core/persistence/preservation regressions and a disposable demonstration to the existing Python 3.11/3.12 workflow. See [LARGE_MONOLITH.md](LARGE_MONOLITH.md) and the [developer decision](DEV_NOTES.md#larger-monolith-repair--12-november-2026) for behavior and limits. No stable/device release claimed.

## Unreleased · review follow-up for requests, profiles and file synchronization

- Decode JSON-lines and interactive `/memory` requests with the existing strict duplicate-key, numeric and nesting checks before sourced evidence can be written. Invalid request responses gain `error_code: "invalid_request"`; state/storage failures retain their separate handling.
- Validate ordinary `think` user/context labels and UTF-8 text before live changes, consistently with learning enabled or disabled. Labels must be nonblank strings of at most 512 characters; empty/long thought text remains supported. Invalid labels previously accepted without learning now fail explicitly.
- Skip non-regular optional profile paths before their blocking read, retaining defaults or the last valid profile. This prevents an existing FIFO from hanging startup/reload but does not close concurrent path-swap races.
- Flush and `fsync` the exclusive temporary memory file before replacement; preserve primary bytes and `.tmp` evidence when synchronization fails. Precompute the new digest before publication. Post-replacement directory syncing remains deferred until callers distinguish unpublished failures from published-but-unconfirmed durability.
- Add disposable request, profile-path and file-sync regressions. Record verified diagnostic-score limits and correct the obsolete `hash(text)` continuation note. See [development decisions](./DEV_NOTES.md#decision-m-021--validate-requests-before-any-live-change); no source-memory migration, numeric-model change or device/release certification.

## Unreleased · explicit associative recall and consolidation

- Add the optional stdlib `associative_memory.py` journal and derived lookup table: exact user/context scope, normalized cues, source-linked answers, visible conflicts, explicit corrections and non-learning hypotheses.
- Enable with `--learning`; expose explicit JSON/interactive operations and use combined recall in ordinary responses. `--state PATH` selects the experiment's guarded state file.
- Persist the derived table and consolidation cursor with raw evidence through the existing memory saver, publishing live learning only after a successful save. Duplicate event retries and empty sleep passes make no additional writes.
- Add isolated persistence/failure tests and a deterministic sequential A/B demonstration with an equally informed archive baseline. The experiment tests associative retention, not neural or semantic generalization. See [usage](./ASSOCIATIVE_MEMORY.md) and [development decision](./DEV_NOTES.md#decision--make-associative-memory-affect-later-responses).

## Unreleased · M20 failed-memory-publication rollback

- Discard a request's newly appended **in-memory** session if its memory save fails, rather than silently including that rejected turn in a later successful publication. The original error is propagated and committed on-disk history remains unchanged.
- Preserve unresolved `.tmp` evidence and existing stale-writer protection; add disposable synthetic failure, stale-writer and failed-rename regression cases. Decision and revision-specific evidence: [M-020](./DEV_NOTES.md#decision-m-020--rejected-save-must-not-queue-a-phantom-session), [PR #22](https://github.com/levelinglucy/Velisaria/pull/22).
- This does not revert mesh/governance dynamics, create a cross-process transaction or prove iPhone/power-loss durability. Existing session schema, normal successful output and historical source files remain unchanged.

## Unreleased · M19 CLI option validation

- Parse the existing `--profile` and `--origin-io` flags strictly before initializing history; missing values and unknown options now exit 2 with a usage error rather than silently running in an unintended mode.
- Add safe `--help`, plus synthetic CLI subprocess regressions preserving valid combined flags and confirming no state files are created by errors/help. Test-only precursor failed six cases per Python 3.11/3.12; evidence and limits: [PR #21](https://github.com/levelinglucy/Velisaria/pull/21), [decision M-019](./DEV_NOTES.md#decision-m-019--refuse-invalid-cli-flags-before-state-initialization).
- Previously ignored stray flags now cause an explicit error, potentially requiring caller corrections. No memory schema, archived source, profile validation policy or iPhone support changes.

## Unreleased · M18 regular-file memory contract

- Reject named pipes, directories and other non-regular primary memory paths before their blocking read or save verification; preserve ordinary absent-file initialization, regular-file storage and explicit symlink refusal.
- Add synthetic test-first FIFO load/post-load substitution and directory regressions. The predecessor had three failures per Python 3.11/3.12 (two child-process timeouts); candidate evidence and integration status belong to [PR #20](https://github.com/levelinglucy/Velisaria/pull/20).
- Require a direct regular-file state path; special-file configurations that previously blocked or failed now refuse early without altering the path or adjacent staging file. This is not race-free against concurrent replacement; see [decision M-018](./DEV_NOTES.md#decision-m-018--refuse-non-regular-primary-memory-files).

## Unreleased · M17 refuse symlinked primary memory state

- Refuse a symbolic link used as the final-component primary state path both at load and immediately before save; the prior writer read through the link and then renamed over the link itself, silently splitting histories.
- Keep both the alias and its target unchanged on refusal. Direct regular-file saving and the memory JSON format remain intact. Owners using a symlink must point to the actual state file instead; the historical monoliths are untouched.
- Add disposable test-first startup and post-load substitution regressions, plus direct-file compatibility coverage. Both failures reproduced on the predecessor on Python 3.11/3.12 ([red CI](https://github.com/levelinglucy/Velisaria/actions/runs/42727711848)). Candidate integration evidence belongs to [PR #19](https://github.com/levelinglucy/Velisaria/pull/19).
- This is not a race-free filesystem transaction or proof of power-loss, multiwriter, parent-directory symlink or iPhone safety. See [decision M-017](./DEV_NOTES.md#decision-m-017--prevent-history-split-through-a-symlinked-primary).

## Unreleased · M16 strict empathy-profile JSON decoding

- Refuse duplicate JSON keys at any depth and nonstandard `NaN`/`Infinity` literals before applying a profile; previously a duplicate `curiosity_bias` silently selected its last value.
- Keep the last validated profile or defaults after an invalid replacement; ordinary standard JSON, partial overrides, existing memory format and historical monoliths are unchanged.
- Add synthetic test-first hot-reload, nested-key and unused-field regressions, with seven predecessor subcase failures on each Python 3.11/3.12. Exact candidate and integration evidence: [PR #18](https://github.com/levelinglucy/Velisaria/pull/18), [decision M-016](./DEV_NOTES.md#decision-m-016--reject-ambiguous-json-before-profile-activation).
- Previously accepted ambiguous/nonstandard profile files will require owner review and correction; unknown *standard* JSON keys remain accepted. This does not establish iPhone, profile authenticity, race or power-loss guarantees.

## Unreleased · M15 reproducible MotionForge input features

- Derive MotionForge's local 32-bit random seed from SHA-256 of UTF-8 input rather than process-randomized Python `hash(text)`; the same text now yields identical motion vectors across independently launched Python processes with different hash seeds.
- Add isolated subprocess and independently computed seed regressions; no session-memory schema, owner data, empathy calculations or archived sources change. Evidence and exact validation: [PR #17](https://github.com/levelinglucy/Velisaria/pull/17).
- Existing motion vectors intentionally change; this is not a guarantee of complete session replay or cross-interpreter RNG compatibility. See [decision M-015](./DEV_NOTES.md#decision-m-015--stable-input-derived-motion-seed).

## Unreleased · M14 release removed profile overrides

- Treat each successfully validated hot-reloaded profile as the complete override set: omitted bias, gain and lexicon settings return to built-in defaults instead of retaining stale custom values.
- Preserve the same live EmpathyCore object, cached last-good configuration on malformed/unreadable replacement, partial profile support, saved-session schema and historical sources.
- Add disposable partial/empty reload regressions after reproducing two failures against the predecessor on CPython 3.11/3.12. Exact evidence: [PR #16](https://github.com/levelinglucy/Velisaria/pull/16) and [decision M-014](./DEV_NOTES.md#decision-m-014--removed-profile-overrides-revert-to-defaults).
- This intentionally changes behaviour when owners remove overrides; same-metadata in-place edits, iPhone and concurrent/power-loss semantics remain unverified.

## Unreleased · M13 use live empathy in refinement

- Run a provisional empathy pass before refinement and recompute its final weight after RTE stability scoring. Refined text now shows actual input/profile warmth, tension and curiosity rather than hard-coded fallback values.
- Add disposable end-to-end default/custom-profile tests, checking the displayed refinement and the logged stability-based weight. Preserve the existing session schema and archived monoliths; [PR #15](https://github.com/levelinglucy/Velisaria/pull/15) owns exact candidate validation.
- The extra empathy evaluation adds small per-thought work; RTE remains a formatting/stability model. No iPhone, concurrent-write, or power-loss guarantee. [Decision M-013](./DEV_NOTES.md#decision-m-013--feed-live-empathy-to-refinement-then-finalize-weight).

## Unreleased · M12 resonance lexicon normalization

- Normalize incoming text for resonance terms using the existing empathy lowercase input, so capitalized and mixed-case occurrences of built-in or custom multiword phrases now contribute equally to curiosity.
- Add synthetic default/custom profile tests and non-resonance invariants; no memory schema, stored owner data or archived monoliths change. The improved direct affect score does not independently verify the separate refiner-stage order.
- Preserve the previous substring/Unicode matching limitations. [PR #14](https://github.com/levelinglucy/Velisaria/pull/14) holds revision-specific checks and [M-012](./DEV_NOTES.md#decision-m-012--normalize-resonance-input-like-other-empathy-lexicons) records the decision.


## Unreleased · M11 profile replacement detection

- Detect profile changes by nanosecond modification timestamp, size and available inode instead of requiring a *later* timestamp; restored older configurations and atomic equal-size replacements can now reload.
- Retain all-or-nothing validation and last-good fallback after a malformed replacement; no existing memory state files or archived monoliths are rewritten. [PR #13](https://github.com/levelinglucy/Velisaria/pull/13) owns disposable regressions and exact-commit checks.
- Metadata-preserving in-place same-size edits can remain invisible; no power-loss, iPhone/Pythonista, concurrent modification or profile authenticity guarantee. See [decision M-011](./DEV_NOTES.md#decision-m-011--reload-replaced-profiles-even-with-non-increasing-mtime).


## Unreleased · M10 empathy profile validation

- Validate supported profile sections and settings before caching an incoming profile, preventing malformed JSON from crashing later empathy processing or partially updating a live core.
- Reject wrong-shaped priors/gains, nonfinite or nonnumeric configured values and term lists that are not arrays of strings; preserve the last good profile (or defaults) when a reload is invalid.
- Keep existing partial-profile semantics and persistent session schema; no historical sources or user data are modified. Synthetic regressions and decision rationale: [PR #12](https://github.com/levelinglucy/Velisaria/pull/12) and [M-010](./DEV_NOTES.md#decision-m-010--validate-empathy-profiles-before-application).
- Finite values are not magnitude bounded; unusual huge numbers or terms can still produce runtime/resource issues. This is not a full profile authentication, filesystem or device safety guarantee.


## Unreleased · M9 stale-memory save protection

- Reject an ordinary save if the on-disk primary changed since this instance last loaded or successfully saved it; prevent sequential stale writers from silently replacing more recent sessions.
- Detect a new primary appearing after first-start, as well as externally edited existing files. Reject *before* opening staging files; preserve the disk state on refusal.
- Retain normal successive saves from the same process and accept CRLF-originated histories, with LF UTF-8 staging so checksums match emitted bytes across platforms.
- Synthetic test-first failures reproduced the original three overwrite paths on both Python 3.11/3.12. The guarded candidate passed 35/35 per version plus compilation; exact integration proof and final revision belong to [PR #11](https://github.com/levelinglucy/Velisaria/pull/11).
- This is not an atomic multiwriter transaction: simultaneous writers can still race between the check and replace. No iPhone or power-loss durability claim. See [decision M-009](./DEV_NOTES.md#decision-m-009--reject-stale-memory-snapshots-before-staging).


## Unreleased · M8 complete-history retention

- Stop silently dropping older saved sessions once a new entry crosses 4,000 records. Previously 4,001 became only the latest 2,500; the new behavior preserves all existing records without changing the JSON schema.
- Add a disposable 4,000→4,001 history round-trip regression. Exact test-first failure on Python 3.11/3.12: [CI 42494651459](https://github.com/levelinglucy/Velisaria/actions/runs/42494651459). Final validation and integration evidence belong to [PR #10](https://github.com/levelinglucy/Velisaria/pull/10).
- History, file size and memory required for full serialization now grow without automatic pruning. Owner-controlled archival is a future, separately validated decision; no target-device storage, concurrency or power-loss guarantee. See [decision M-008](./DEV_NOTES.md#decision-m-008--never-prune-saved-sessions-implicitly).

## Unreleased · M7 strict generated-memory save preflight

- Validate and serialize the complete in-memory state with standard JSON numbers before creating `.tmp`, refusing generated NaN/Infinity instead of publishing a state the next strict loader cannot read.
- Reject unserializable records and circular structures before filesystem writes, avoiding partially written staging files on ordinary JSON encoding failures. Actual failed staging/rename operations continue to retain recovery evidence; previously committed memory remains untouched.
- Preserve the existing JSON shape and output formatting, with a proportional in-memory serialization buffer cost. Disposable regression coverage and trade-offs are in [decision M-007](./DEV_NOTES.md#decision-m-007--validate-generated-memory-before-staging) and [PR #9](https://github.com/levelinglucy/Velisaria/pull/9). Unreleased; no device or power-loss claim.

## Unreleased · M6 finite numeric history fidelity

- Reject saved finite JSON decimals whose numeric value would be rounded or underflowed by the live float loader and next standard JSON save; do not overwrite contested original history.
- Preserve ordinary float runtime types, the existing file schema and numerically equivalent spellings such as `1e0` and `1.0`; this is numeric-value protection, **not** original number-token preservation or automatic repair.
- Added disposable loss/compatibility regressions. See [decision M-006](./DEV_NOTES.md#decision-m-006--reject-lossy-finite-decimal-rewrites) and [PR #8](https://github.com/levelinglucy/Velisaria/pull/8) for evidence. No stable or target-device release claimed.

## Unreleased · M5 strict live-memory JSON load

- Refuse ambiguous primary memory state containing duplicate object keys (including nested session fields) instead of silently accepting the last value and potentially overwriting lost history on the next save.
- Reject nonstandard JSON constants, nonfinite float overflows and excessive parser nesting with a clear startup error; preserve original bytes and adjacent temporary evidence for owner investigation.
- Added isolated, byte-preservation regressions and documented availability/compatibility trade-offs in [decision M-005](./DEV_NOTES.md#decision-m-005--refuse-ambiguous-json-before-live-memory-rewrite); exact validation and integration belong to [PR #7](https://github.com/levelinglucy/Velisaria/pull/7). Valid JSON state schema and archived originals remain unchanged.

## Unreleased · M4 conservative memory-generation comparison

- Fixed false equivalence/prefix reports in copied JSON state when binary float parsing rounded or overflowed distinct recorded numbers, or Python equated JSON booleans with numbers.
- Inspector comparisons preserve exact numeric tokens behind an internal type tag. Equal-value spellings (e.g. `1` versus `1.0`) may now conservatively report divergence; primary and temporary files, live memory formats and historical sources remain unchanged.
- Added disposable type/precision/prefix regressions; recovery remains manual and inspection-only. See [decision M-004](./DEV_NOTES.md#decision-m-004--preserve-evidence-distinctions-in-json-scalars) and PR #6 for exact validation.

## Unreleased · M3 read-only state inspection

- Added standalone stdlib `inspect_memory_state.py --state PATH` to inspect copied primary and adjacent `.tmp` histories. It does not change memory files, promote either generation, or print session contents.
- Reports strict JSON/schema validity, private session counts and conservative equality/prefix/divergence relationships; rejects symlinks, special files, oversized files and detected file-change races.
- Added disposable synthetic tests for missing, damaged, divergent and prefix-related generations, CLI privacy, links and byte-for-byte preservation. Validation evidence belongs to the associated pull request's checks.
- Recovery implication: **no automatic repair**. A prefix relationship is not a trustworthy chronology or proof of crash durability. Inspect only owner-made copies with writers stopped; retain original evidence. See [decision M-003](./DEV_NOTES.md#decision-m-003--inspect-competing-memory-copies-without-choosing-one).

## 2026-11-07 · interrupted-save preservation merged candidate (PR #3; not released)

**Affected:** `sanctified_monolith.py` (Memory.load/save + developer header), `tests/test_memory_integrity.py`, project developer documentation. The Covenant and all archived monoliths are unchanged.

**Verified previous behaviour:** writing state through a fixed `state.json.tmp` in `"w"` mode silently truncated any existing temporary record. Loading a valid primary with an orphan `.tmp` ignored that recovery evidence; loading a missing primary with a potentially recoverable `.tmp` treated it as a new installation. A subsequent save could erase an interrupted generation. Regression tests first demonstrated this against baseline commit `61b8d3f` (red CI [42318018754](https://github.com/levelinglucy/Velisaria/actions/runs/42318018754): six failing assertions/variants in each Python version; these are expected failures on the old behaviour, not a production crash report).

**Change and why:** startup now refuses any existing `.tmp` rather than selecting a generation automatically; saving creates that path exclusively (`"x"`) rather than truncating it. A dangling primary-state symlink also cannot masquerade as a genuinely absent first launch. Valid first installs and existing valid history without leftover temporaries continue with the same JSON shape. Intentional extra caution preserves copies of recoverable local memory at the cost of manually inspecting orphan files.

**Validation:** five new bounded synthetic test methods cover existing/missing primary, injected rename failure, an already-running saver encountering a pre-existing temp, and real subprocess termination via `os._exit(37)` immediately before replacement. All use disposable state. After the code and developer documentation changes, **12/12 tests passed independently on Python 3.11 and 3.12** at candidate `78e93607` in [CI run 42318191650](https://github.com/levelinglucy/Velisaria/actions/runs/42318191650). The exact final PR head `f112440b` passed [CI 42318289406](https://github.com/levelinglucy/Velisaria/actions/runs/42318289406) in both versions; merged main `d3082d1a` then passed [CI 42318351081](https://github.com/levelinglucy/Velisaria/actions/runs/42318351081). This is an integrated, untagged candidate; neither a stable release nor power-cut durability is established.

**Limitations and rollback:** `os.replace` is not a claim of power-loss durability (no directory/file fsync). Concurrent independent writers can still lose updates; `.tmp` may be partial, stale or newer and is never auto-promoted. On intentional rollback, copy both primary and temporary files first; reverting to the old saver could destroy the temporary evidence. No device validation, tagged version or released artifact yet. See [decision M-002](./DEV_NOTES.md#decision-m-002--never-overwrite-interrupted-temporary-memory).

## 2026-11-06 · memory-integrity maintenance candidate integrated (untagged, unreleased)

**Affected:** `sanctified_monolith.py` `Memory.load`, `tests/test_memory_integrity.py`, developer documentation and Python CI.

**Previously:** an existing unreadable or malformed `sanctified_state.json` silently reset `sessions` to an empty list in memory; the next valid input could overwrite recoverable history.

**Now:** the loader treats a truly missing file as first launch, while refusing to continue on invalid JSON, unreadable text/files or missing/non-list `sessions`. Unknown extra top-level fields are preserved. No change to the standard JSON record shape for valid files.

**Why:** preserving owner history is more important than silently treating damaged history as new.

**Compatibility:** invalid pre-existing files now prevent startup until repaired; callers that assumed silent fallback must handle the exception. No automatic migration/recovery, auto-clearing or modification to archived monoliths.

**Validation:** seven isolated synthetic tests, including real subprocess CLI and byte-identical malformed-state preservation, passed on BOTH Python 3.11 and 3.12 in [CI run 42311924735](https://github.com/levelinglucy/Velisaria/actions/runs/42311924735) at candidate commit `5306bcd9`. The exact final PR head `d773fdb7` passed [CI 42312031091](https://github.com/levelinglucy/Velisaria/actions/runs/42312031091), and merged main `fdbe2494` passed [CI 42312078957](https://github.com/levelinglucy/Velisaria/actions/runs/42312078957), each on Python 3.11 and 3.12. PR #1 was merged as a candidate; this entry is a documentation-only status correction. Power-cut and actual Pythonista/iPhone semantics not yet tested.

**Rollback:** preserve the complete damaged file and possible `.tmp` evidence. Reverting the loader without repairing corrupted data can trigger the original silent data-loss behaviour. Merged through [PR #1](https://github.com/levelinglucy/Velisaria/pull/1); no stable tag or published release.

See [decision M-001](./DEV_NOTES.md#decision-m-001--preserve-corrupt-state-rather-than-silently-forget-it).

## Historical originals

The `README.md` Covenant v1.0 and archived Velisara monoliths predate this workshop. Their past design rationale is not reconstructed or retroactively attributed to this change. This changelog begins with verified workshop changes only.
