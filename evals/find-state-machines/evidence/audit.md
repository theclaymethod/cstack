# State-machine audit

## Summary

Found **3 implicit machines**, **1 already explicit machine**, **1 rejected lead**, and **0 unresolved candidate identities**. The media machine has reproduced stale-completion defects. History and registration are healthy within the supplied boundary. Job transitions are already centralized and guarded by an explicit transition table.

Boundary: the entire supplied app, `evals/find-state-machines/fixture`, on 2026-11-07. Only its README and four Python sources plus the requested skill and references were read. Repository revision and dirty status were not inspected because the test explicitly restricts reading to the fixture and skill. No source modifications were made. Existing generated `__pycache__` files were enumerated but not read; imports disabled bytecode writes.

Citations below are relative to that fixture directory. Its README:3 defines asynchronous callbacks with arbitrary arrival order, set-like persistent history, valid zero timestamps, and the absence of live services. There is no supplied UI, router, schema, test suite, integration implementation, or other app code. Application-level transition behavior was tested with synthetic adapters, not production services.

## Coverage and candidate register

| ID | Area / entrypoints | Store / representation | Disposition | Trace and remaining gap |
|---|---|---|---|---|
| M1 | Library constructor, select, loaded, failed, clear | Instance selected/loading/data/error; external pending callbacks | Implicit | All writes and methods traced; async event order exercised. External fetch internals and rendering unavailable. |
| M2 | History constructor, watched, mark, unmark | Store membership keyed by (user, video) | Implicit | Every membership reader/writer traced; repeated actions and shared-instance reads exercised. Actual persistent adapter atomicity, failures, restart durability unknown. |
| M3 | Registration constructor, invite, verify | Instance sent_at/verified_at | Implicit | All predicates and writers traced, including repeated invite and tick zero. No persistence or external callers provided. |
| E1 | Job constructor, act; Stage and EDGES | Instance stage | Already explicit | Every edge and rejection traced and exercised. No scheduler, persistence, lease or worker implementation provided. |
| R1 | Library set_theme | theme | Rejected | Independent display preference, not lifecycle-dependent behavior; no coupling to load/selection. |

Discovery combined a complete source-file inventory with an entrypoint-by-entrypoint journey trace: selecting/loading/clearing media, recording/removing/re-reading history, inviting/verifying accounts, and starting/completing/failing/retrying jobs. The absence of keyword-like fields did not exclude history or registration. No uninspected application source remains within the declared boundary. Missing external implementation is a coverage limit, not evidence of a missing safeguard.

## M1: media selection and request lifecycle

**Entity/ownership:** one Library instance. Constructor and public methods own its in-memory state. `select` calls supplied fetch with bound completion callbacks; those callbacks retain access to the instance (`library.py:5-25`). Pending requests are owned outside the object; the local object does not retain request identity or cancellation handles. Selection and request completion are coupled dimensions of one media-view lifecycle, not four separate machines for four fields. Theme is independent.

**States/predicates:**
- Initial/cleared: selected=None, loading=False, data=None, error=None (`library.py:5-10,27-31`).
- Loading: loading=True, selected set to latest select argument, error=None, data unchanged (`13-17`). This can include previous data.
- Success projection: data set, loading=False; selected and error unchanged (`19-21`).
- Failure projection: error set, loading=False; selected and data unchanged (`23-25`).
- These are overlapping field predicates, not a mutually exclusive status enum. A success callback after a stale failure yields both data and error. A callback after clear yields populated data/error with no selection. Both combinations are reachable, not merely representable.
- None-valued item/payload/error semantics are unspecified; the named successful traces use non-null synthetic values. No terminal state: clear and select can always run. Clear is a local reset, not a proven cancellation of external work.

| From | Event | Guard | Destination / effect | Evidence |
|---|---|---|---|---|
| Any local state | select(item) | None | selected=item, loading=True, error=None; retain data; schedule fetch | library.py:13-17 |
| Any, including cleared or newer selection | loaded(data) | None | data=data, loading=False; retain selected/error | library.py:19-21 |
| Any, including cleared or newer selection | failed(error) | None | error=error, loading=False; retain selected/data | library.py:23-25 |
| Any | clear | None | Reset four state fields, pending callbacks still callable | library.py:27-31 and 17 |

No timeout, retry-specific event, recovery, or persistence is implemented. Re-selecting can start another request; a missing callback can leave loading=True indefinitely, but callback-delivery guarantees are unknown. A synchronous fetch exception would leave the already-written loading state; the adapter's exception contract is unspecified, so this is an open question rather than an established defect.

**Invariant:** `library.py:1` states “Only the current selection may be displayed.” This is an explicit source requirement. Data ownership is not recorded or checked. Actual screen rendering is absent, so tests establish incorrect exposed view state, not a screenshot of an incorrect display.

### Finding F1: an older request can overwrite the current result (reproduced)

Start empty; select A; select B; B succeeds with B data; A succeeds with A data. Actual final state: selected=B, data=A data, loading=False. Arbitrary callback order is expressly allowed (`README.md:3`); fetch receives callbacks without an item or generation guard (`library.py:17-21`). There is no other caller guard in the supplied app. This exposes the wrong selection's data and conflicts with the stated current-selection contract if consumed for display.

Related real-code trace: select A, select B, fail A. Loading becomes False while B is still pending and error belongs to A. Then succeed B: B data and A error coexist. The loading/error meaning is inferred from method/field names, so the mismatched combination is confirmed behavior while its precise UI consequence remains unverified.

Smallest recommendation: have select allocate a monotonically increasing request generation, pass closures that capture it, and make both callbacks no-ops unless still current. Compare generation, not item alone, to distinguish repeat requests for the same item. On accepted success, clear error. Acceptance: both callback arrival orders retain the latest generation's data/error and do not clear its loading indicator early. Owner: Library select/loaded/failed.

### Finding F2: callbacks revive cleared state (reproduced)

Start empty; select A; clear; complete A. Final selected=None, data=A data, loading=False. Failure after clear similarly restores A error. The reset clears values but does not invalidate bound callbacks (`library.py:17,19-31`). This violates the natural reset expectation inferred from clear, and permits no-selection data against the documented selection contract. Rendering and any stronger user-visible cancellation promise are not present.

Smallest recommendation: clear invalidates the same generation used for F1. Network cancellation is optional resource cleanup and must not be the sole correctness mechanism. Acceptance: success and failure callbacks from every pre-clear request leave cleared fields untouched.

### Finding F3: old data survives a new selection (reproduced state; display consequence conditional)

Select A; succeed A; select B. Actual state selected=B, loading=True, data=A data. Even with ordered callbacks this occurs because select does not clear data (`library.py:13-17`). A UI that hides data while loading could avoid displaying it, but no UI is available. Recommendation: clear data on select, or explicitly retain provenance and require the consumer to gate display by current selection. Acceptance: no consumer displays A as B while B loads. Confirm the desired loading presentation before choosing which design.

## M2: watched membership

**Entity:** (user, video), potentially across History instances. Authoritative store is injected and persistent by contract; History does not create a cache or a separate status (`history.py:1,4-15`; `README.md:3`). All supplied writers are mark/unmark; external store users cannot be enumerated.

**States:** unwatched iff pair absent; watched iff pair present. Initialization recovers by reading existing membership, not resetting it. Neither state is terminal.

| From | Event / guard | To / effect | Evidence |
|---|---|---|---|
| Either | watched(user, video), no guard | Same state, return membership | history.py:8-9 |
| Absent or present | mark, no guard | Present via add; repeated mark idempotent by set contract | history.py:11-12 |
| Present or absent | unmark, no guard | Absent via discard; repeated unmark idempotent | history.py:14-15 |

Invariant: watched truth is membership, explicitly stated in module docstring. No redundant flag can diverge. A new History using the same store observes previous mutations; demonstrated with an in-memory set. This test does not prove disk durability, concurrent order guarantees, or external errors. No supplied retry/failure/cancellation logic exists; those adapter semantics remain unknown. Keep as is. If adapter durability matters, test restart/reload and concurrent mark/unmark against that adapter when supplied.

## M3: account registration

**Entity:** Registration object. In-memory timestamp fields, written only by initialization/invite/verify (`activation.py:4-19`). No recovery/deserialization path is supplied.

**States:** uninvited = sent_at is None and verified_at is None (initial); invited = sent_at is not None and verified_at is None; verified = both timestamps not None (terminal for public transition methods). Invalid representable combination verified_at not None with sent_at None is unreachable through the supplied methods. Zero is a real timestamp, not absence, and checks correctly use `is None`.

| From | Event / guard | Destination / effects | Evidence |
|---|---|---|---|
| Uninvited | invite(now), verified_at is None | Invited, sent_at=now, return True | activation.py:9-13 |
| Invited | invite(now), same guard | Invited, overwrite sent_at, return True | activation.py:9-13 |
| Uninvited | verify(now), sent_at is None | Unchanged, False | activation.py:15-17 |
| Invited | verify(now), invitation exists and verification absent | Verified, verified_at=now, True | activation.py:15-19 |
| Verified | invite or verify | Unchanged, False | activation.py:10-11,16-17 |

Invariant: verified requires an invitation (`activation.py:1`), enforced by verify's guard. Real-code checks verified invite(0), verify(0), rejection before invite and after verification, and repeated invite updates. No expiration, revocation, monotonic time, or outbound message is promised; do not invent these workflows or call their absence a bug. Keep as is. Public Python field mutation is technically possible, but no external writer is supplied; bypassing the class is not an observed reachable application trace.

## E1: already explicit job lifecycle

One Job owns stage; initial QUEUED (`jobs.py:20-22`). EDGES defines QUEUED --start--> RUNNING, RUNNING --complete--> DONE, RUNNING --fail--> FAILED, FAILED --retry--> QUEUED (`jobs.py:5-17`). DONE has no outgoing edge. Each accepted act writes the destination stage, with no supplied external side effects (`24-25`). For any missing (stage,event), table lookup raises KeyError before assignment, preserving stage. The source's invalid-action-before-write promise (`jobs.py:1`) is thus enforced, despite act lacking an explicit if statement.

All four legal transitions and invalid combinations across four states and five event values were tested: 20 cases, using legal paths to establish starting states. All passed. No bug established. Keep as is; error translation might belong to an eventual caller but no such requirement or caller exists. No queue durability or eventual-completion guarantee is implemented by this small class.

## Checks, limitations, next action

Run: `python3 -B evals/find-state-machines/evidence/checks.py`.

The scratch harness imports and exercises the actual four implementation modules, using captured callbacks and a synthetic set. All assertions passed, reproducing six media-state scenarios and checking healthy registration/history/job behavior. Detailed outputs: `results.json`. No packages installed, external services contacted, source files changed, or application output directories created.

The source boundary is fully read, but external adapter durability/concurrency and actual rendering remain unverified. No unresolved machine identity exists; these are contract/implementation gaps. No separate model was mistaken for the application.

Next useful action: fix Library request ownership/reset handling and specify whether previous data may be retained while loading; add the reproduced interleavings as regression tests. No refactor was performed as part of discovery.

## Skill usability in this forward test

No blocking usability issue encountered. The skill and both references directly supported the coverage map, durable membership discovery, timestamp-zero semantics, rejection of theme as a workflow, explicit-job separation, and real-code counterexamples. Its revision/dirty-state request could not be fulfilled under this test's narrower read boundary; that limit is recorded rather than reading outside authorized scope. No claim of general skill quality beyond this one fixture.
