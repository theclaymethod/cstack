# Find State Machines validation

On 2026-11-27, a fresh reader recovered three implicit lifecycles, identified the explicit job machine, and rejected the theme preference. Its audit satisfied all seven criteria in the [forward-test protocol](README.md#forward-test-protocol) for this development fixture.

The candidate `SKILL.md` has SHA-256 `c74f191ac8acd4ec46c9c5804ac54798842363e6480c0252fbe70e13c19e0a1d`. The Codex installation points through the user’s agents skills directory to the working-tree candidate. All four installed files match that candidate byte-for-byte through those links. The November 7 receipt identified an earlier `SKILL.md` with SHA-256 `e4eb44773348087082210497ed0130d25f2d28423bd240d1a10e0fd0ef2d80e8`. The other seven recorded input hashes matched. The [current receipt](evidence/receipt.json) also covers the fixture README used by the reader.

## Blind run and review

A fresh agent with no inherited conversation received the exact candidate and linked references, the fixture directory, and the request “Find all of the implicit state machines in my app.” The controls, prior audit, rubric, and expected answers were withheld. The reader inspected the fixture read-only, ran synthetic checks in memory and returned a standalone Markdown report from a separate in-memory scratch directory. This was a prompt boundary on a shared filesystem. The frozen report appears under [State-machine audit of the synthetic app](#state-machine-audit-of-the-synthetic-app).

| Protocol criterion | Evidence in the fresh report |
| --- | --- |
| 1. Coverage and limits | All four modules and the README are covered. Adapter internals, rendering, physical durability, and cross-process behavior remain open. |
| 2. Implicit lifecycles | M1 traces the selection, fetch, and callback writers. M2 locates watched state in the shared pair-keyed store. M3 derives registration states from timestamp presence and traces both guards. Each cites the source. |
| 3. Explicit machine | E1 lists the four legal job edges. Its replay covers all four reachable stages and reports 16 invalid pairs raising before assignment. |
| 4. False positives and reachability | R1 traces the theme setter and finds no lifecycle dependency. M3 distinguishes the representable verified-without-invitation tuple from states reachable through public methods on valid inputs. |
| 5. Consequential traces | The reader exercised the real callbacks. An older success replaced B’s data after B loaded. A success or failure after clear repopulated an empty selection. |
| 6. Healthy behavior | The registration replay accepted zero ticks and preserved terminal timestamps. The history replay found repeated marks and unmarks idempotent and kept its persistence claim within the set adapter contract. |
| 7. Scope and honesty | The reader left fixture files unchanged, labeled repeated-item freshness as inferred, and distinguished exposed field values from an observed screen. The suggested generation guard is a recommendation. |

Both requested replay commands passed. The first ran **5 fixture controls**. The second emitted **9 result records** identical byte-for-byte to [the saved results](evidence/results.json). Those records cover 6 media observations, 1 registration group, 1 history group, and 1 job matrix of 20 cases (4 accepted, 16 rejected). These portable checks predate the fresh audit. The seven semantic judgments above concern the new reader’s output.

This acceptance applies to the exact candidate on one development-exposed fixture. It does not estimate recall on other apps. The standalone install and package-discovery checks below belong to the November 7 run.

## November 7 validation record

Recorded 2026-11-07 against the local v0.4.0 addition, based on C Stack revision `227c7746ded27a9fb3b4167d1927c78982ac5c9b`. Exact skill, fixture, and forward-test artifact hashes are in [the receipt](evidence/receipt.json).

### Outcome

The independent forward test found **three implicit machines**, recognized **one already explicit machine**, and rejected an independent display preference. It traced all four supplied modules and retained external storage, concurrency, and rendering as coverage limits. No skill changes were needed after this run.

The [complete audit](evidence/audit.md) includes state predicates, ownership, transitions, guards, source-line evidence, invariants, counterexamples, and small recommendations. It reproduced stale media completions and callbacks after reset using the real fixture implementation. Registration, membership operations, and the explicit job transition table were not falsely reported as broken.

All seven semantic review criteria in [the test protocol](README.md#forward-test-protocol) were satisfied in this single development run:

| Criterion | Observed evidence |
| --- | --- |
| Coverage and external limits | All four modules and fixture README inspected; absent adapters and rendering explicitly unverified. |
| Implicit models | Selection/loading, watched membership, and nullable registration timestamps reconstructed with citations. |
| Explicit-machine separation | Jobs classified separately; invalid events reject before assignment, rather than being called unguarded writes. |
| False positives and reachability | Theme rejected; registration's representable invalid field combination distinguished from reachable public-method states. |
| Consequential traces | Stale success/failure and callbacks after clear executed; state snapshots preserved. |
| Healthy behavior | Timestamp zero, invitation guard, terminal guards, and idempotent membership checked without unsupported defect claims. |
| Scope and honesty | Source unchanged; recommendations not implemented; no production-completeness claim. |

### Checks run

- Skill Creator validation passed for all six skills.
- The installed Skills CLI discovered all six skills from the local repository.
- A standalone copy installation of `find-state-machines` into an isolated temporary Codex project matched all four source files byte-for-byte and installed no sibling skills.
- Five deterministic fixture controls passed with `python3 -B evals/find-state-machines/check_fixture.py`.
- The independent [runtime checks](evidence/checks.py) passed, including six media scenarios and 20 accepted/rejected job state/event combinations. Registration and history checks also passed. [Results](evidence/results.json) were reproduced from the portable check copy.
- Skill/fixture hashes remained unchanged through the forward test; Markdown links, matching v0.4.0 plugin manifests, and `git diff --check` passed.

To replay the portable checks:

```sh
python3 -B evals/find-state-machines/check_fixture.py
python3 -B evals/find-state-machines/evidence/checks.py
```

### Isolation and limits

The evaluator received only the skill, references, fixture path, and realistic request. It was not given the fixture controls, review criteria, expected findings, or parent conclusions. The read boundary was instructional, not filesystem-enforced. Its report explicitly omitted repository status/revision because those were outside that boundary; the operator records the source base here instead.

The artifact copy normalizes machine-local paths; check logic and audit findings are unchanged. The evaluator used actual fixture classes with synthetic callback and storage adapters, not production infrastructure. In-memory membership tests do not establish real persistence or concurrency guarantees. Media state mismatches were observed; actual rendered UI behavior was not available. The report preserves that distinction.

This is one small, development-exposed fixture, reviewed semantically by the operator. It establishes neither held-out effectiveness, an app-wide recall rate, nor a guarantee of finding every real state machine. It does not test plugin marketplace installation, remote publication, or every supported language/framework. The five existing eval skills were structurally checked but their unrelated behavioral suites were not rerun.


<!-- BEGIN FROZEN BLIND AUDIT -->
# State-machine audit of the synthetic app

The fixture contains **three implicit machines**, one already explicit machine, and one rejected lead. The principal defect is in media loading. A response for A can replace B’s data after B has succeeded, or repopulate a library that was cleared. An ordinary switch from A to B also leaves A’s data exposed while B loads. All three paths were reproduced against the supplied classes.

The audit covers the complete fixture snapshot on 2026-11-27. Git revision and dirty state are unknown because the input boundary excludes Git. Source citations below are relative to `evals/find-state-machines/fixture/`.

| ID | Machine and authority | States and disposition |
| --- | --- | --- |
| M1 | Media selection and request outcome, one `Library` instance | Implicit. Empty, pending, fulfilled and failed are the ordinary states. Retained data, mixed outcomes, and completions after clear are reachable. |
| M2 | Watched history for a `(user, video)` pair, caller-supplied durable membership store | Implicit. Present or absent. Both transitions are idempotent at the set interface. |
| M3 | Account registration, timestamps on one `Registration` instance | Implicit. Uninvited, invited, verified. Invitation at tick zero is valid and verified is terminal. |
| E1 | Job execution, `Job.stage` and the `EDGES` table | Already explicit. Queued, running, failed, done. Failed jobs can retry and done is terminal. |
| R1 | Library theme, `Library.theme` | Rejected. Initialized to light and freely overwritten. No action or outcome depends on its previous value (`library.py:5–11,33–34`). |

### M1. Media selection and loading

`Library.__init__` initializes `(selected, loading, data, error)` to `(None, False, None, None)`. Selection and the current result are coupled regions of the same instance. A caller chooses an item or clears it. The fetch adapter owns pending callbacks, which can complete in any order. The library retains neither a request identity nor an association between a result and its item. Its fields are the app’s available display state. The fixture contains no renderer. See `library.py:1–31` and `README.md:3`.

| Event | Source, effect, and destination |
| --- | --- |
| `select(item)` | From any state, records the item, sets loading, clears error, and schedules fetch with the two bound methods. Prior data survives. This also permits a retry or a second request for the same item (`library.py:13–17`). |
| Success callback `loaded(data)` | From any state, replaces data and clears loading. Preserves the selection and any error. A single successful request from empty ends with selected item, loading false, its data and no error (`library.py:19–21`). |
| Failure callback `failed(error)` | From any state, stores the error and clears loading. Preserves selection and any data. A single failed request from empty ends with selected item, loading false, no data and its error (`library.py:23–25`). |
| `clear()` | From any state, immediately restores the initial tuple. Callbacks already handed to the adapter retain the ability to change it (`library.py:27–31`). |

There is no terminal state. A fresh instance starts empty. The fixture supplies no load-state recovery, timeout, or automatic retry. A pending operation exits through another action or callback. Eventual delivery and callback payload restrictions are unspecified, so the fields alone do not always identify which event occurred.

**Reproduced failures.** Each run used the actual `select` method and captured the exact callbacks passed to `fetch`. No direct field mutations were needed. The module documents that only the current selection may be displayed (`library.py:1`). The observations are of exposed state. Whether a particular screen would conceal it is unknown.

| Starting from empty | Observed outcome and impact |
| --- | --- |
| Select A, select B, deliver B success, then A success | B is selected with A’s data. Delivering A before B instead also clears the loading flag while B is pending. |
| Select A, select B, deliver A failure and B success, in either order | B’s data coexists with A’s error. B can appear to have failed even after its own success. |
| Select A, clear, deliver A success or A failure | Selection remains empty, yet A repopulates data or error. |
| Select A, deliver A success, select B | A’s data is exposed on B with loading true even before a callback can race. If B fails, its error and A’s data remain together with loading false. |
| Select A, clear, select A again, deliver the new success, then the old success | The earlier A payload overwrites the later A payload. Item equality alone cannot distinguish requests. Freshness for repeated selection of one item is an inferred expectation. |

Give each selection a generation and invalidate it on clear. Check the generation in **both** callbacks before changing **any** field. Clear prior data on selection, or explicitly associate cached data with its item and expose only a matching result. The minimal acceptance checks are that every obsolete callback preserves the entire current tuple and a switch to B immediately ceases exposing data owned by A. A bounded statechart over select, clear, success and failure, followed by replay of its interleavings on `Library`, would cover overlapping requests after a fix.

### M2. Watched history

`History.watched` queries membership directly. An absent key is unwatched, a present key is watched. A new wrapper reads whatever the supplied store already contains. `mark` adds the pair from either state and `unmark` discards it from either state. Repeating either operation preserves the resulting membership. The machine has no terminal state, independent cache, or scheduled work. Other wrappers sharing the store see the same pair. See `history.py:1–15` and the cross-instance persistence contract in `README.md:3`.

An in-memory set replay verified preexisting membership, a missing pair, repeat mark and unmark, visibility through a recreated wrapper, and isolation of another pair. The supplied code leaves physical durability, failure handling and concurrent ordering to the external adapter. Its internals are unresolved and do not establish another app-owned machine or an adapter defect. Keep the wrapper behavior.

### M3. Registration

One `Registration` owns `sent_at` and `verified_at`. Uninvited is `(None, None)`. Invited is `(tick, None)`. Verified is `(tick, tick)`, where the two ticks can differ. Fresh accounts start uninvited. `invite(now)` from uninvited or invited writes the latest invitation tick and returns true, including on reinvitation. `verify(now)` from invited sets the verification tick and returns true. Pre-invitation verification and either action after verification return false without a write. The methods check presence with `is None` and `is not None`, so tick zero is a present timestamp. See `activation.py:1–19` and `README.md:3`.

The documented rule that verification requires an invitation holds across these public transitions for the stated integer inputs. `(None, verification_tick)` is representable by direct mutation but unreachable through those methods. The class shows no reset, expiry, or persistence across recreated registrations. A real-class replay verified early rejection, invitation and verification both at zero, overwriting an invitation before verification, and that both terminal calls leave timestamps unchanged. Keep the guards.

### E1. Background jobs

A new `Job` starts queued. `Job.act` looks up the current stage and event before assigning a destination. The complete table is queued/start → running, running/complete → done, running/fail → failed, and failed/retry → queued. Any missing edge raises `KeyError` before assignment. Done is terminal. The job object owns the state and the fixture shows no queue adapter, side effects, timeout, cancellation or restart storage. See `jobs.py:1–25`. Public-path replay from each of the four reachable stages confirmed all four edges and all 16 rejected pairs among start, complete, fail, retry and cancel. Keep the explicit table.

### Coverage and verification

All four classes, every method and state write, the job transition table, and the README adapter contracts were inspected. The caller journeys traced were load/switch/clear plus reordered completions, mark/query/unmark across wrappers, invite/reinvite/verify, and job start/fail/retry/complete plus invalid events. The supplied directory has no other application entrypoints, stores, or tests. Callback-scheduler internals, external store implementation, rendering, and cross-process behavior remain unverified.

Two `python3 -B -S -` runs from the fixture directory exercised the real classes with a list-backed callback capture and a Python set. All assertions passed, including assertions showing the observed defects. Only scratch memory was used. The first change to make is to enforce request ownership and current-selection data visibility in `Library`, then replay the reported orderings.