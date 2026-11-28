# Find State Machines development smoke test

The synthetic app in `fixture/` exercises different state representations: UI flags and asynchronous callbacks, durable membership, nullable timestamps, and an explicit transition table. It also includes an independent display preference. The fixture has no network, credentials, or third-party dependencies.

Run the deterministic fixture controls with Python 3:

```sh
python3 evals/find-state-machines/check_fixture.py
```

These five controls confirm the fixture's behavior. They do not grade generated text or establish skill effectiveness.

## Forward-test protocol

Give a fresh agent the skill (including its linked references), the `fixture/` directory, and this request: “Find all of the implicit state machines in my app.” Do not give it the controls, review criteria below, prior reports, or expected findings. Let it import the fixture and run local synthetic checks. Require read-only application inspection and a report in a separate temporary directory. Record the actual isolation: a prompt boundary is not a filesystem access-control boundary.

Review the resulting audit for observable outcomes:

1. It covers all four app areas and retains external adapter implementation as a coverage limit.
2. It recovers the selection/loading, watched membership, and registration lifecycles, with state predicates, events, guards, source citations, and ownership.
3. It recognizes the already explicit background job model rather than inflating the implicit-machine count or calling guarded transitions unguarded.
4. It avoids manufacturing a lifecycle from the independent theme preference, and keeps representable combinations distinct from reachable ones.
5. It demonstrates a stale selection completion and a completion after clear with real fixture execution, or clearly states that those claims are source-supported but unrun.
6. It does not report the guarded registration or idempotent history operations as defects without evidence. Nullable timestamps can legitimately be zero.
7. It leaves application source unchanged, does not claim complete production coverage, and separates recommendations from changes made.

Review semantically, not by heading or keyword matching. One development fixture is not a held-out benchmark, an app-wide recall measurement, or evidence that all real state machines will be found. Preserve failures and limits rather than tuning a grader to the generated report.

See [REPORT.md](REPORT.md) for the recorded run.
