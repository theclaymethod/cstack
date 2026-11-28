---
name: find-state-machines
description: Find implicit state machines in an app by tracing lifecycle data, events, guards, and side effects across UI, services, jobs, and storage. Use for an app-wide state audit or questions about hidden workflows, invalid state combinations, and missing transitions.
---

# Find State Machines

Recover the state machines the app already implements, including those spread across booleans, nullable fields, callbacks, database rows, and multiple services. Produce an evidence-backed inventory and prioritized risks. Discovery is read-only on application code and live data; a request to find machines is not a request to refactor them or introduce a state-machine library.

An implicit machine is behavior whose permitted next actions or outcomes depend on remembered state, even when no enum or transition function names it. A status field alone is only a lead. An explicit enum with scattered, unguarded writes can still hide an implicit transition contract. Simple toggles count when they control a lifecycle, but do not manufacture workflows from constants or independent display preferences.

## Set the boundary

Resolve the app and repository from the current project, then read its instructions, architecture, entrypoints, schemas, and relevant tests. Record the revision and relevant uncommitted changes. Ask only when the app or requested scope cannot be resolved from available context.

Treat “all” as a systematic coverage obligation, not a guarantee from keyword search. Map routes/features, packages, services, workers, integrations, and persistent stores. Mark each area inspected, partly inspected, excluded with a reason, or blocked. Exclude generated/vendor code unless it owns behavior the app relies on; inspect the adapter or contract instead. Do not silently narrow an app-wide request to its frontend or the first interesting subsystem.

For a large app, divide read-only investigation by feature or bounded context. Give each reader a disjoint scope and the same evidence contract. One owner merges duplicates and follows transitions across those boundaries. Do not let parallel reports substitute for the coverage map.

## Discover candidates

Use [discovery prompts](references/discovery.md) to guide source searches and end-to-end traces. Search is a starting point, not the finding. Follow definitions, all writers, callers, effects, event handlers, storage reads/writes, and tests. Trace user journeys and background lifecycles too, including behavior with no state-like names.

Keep a candidate register with a stable ID, owning entity or process, files, and disposition: implicit/partly explicit machine, already explicit machine, rejected lead, or unresolved. A machine may span many files; several machines may share one component. Deduplicate by entity, lifecycle, and source of truth, not file or variable name. Existing explicit machines are context, not newly discovered implicit ones.

Separate independent dimensions instead of multiplying them into one giant state enumeration. Identify parent/child lifecycles, concurrent regions, and interactions. For numeric or time-dependent behavior, use meaningful predicates or thresholds rather than pretending every possible value is a distinct finite state. Include external actors and unknown external behavior without inventing their internals.

## Reconstruct each machine

Use [the report contract](references/report.md) for the inventory and detailed records. For each confirmed candidate, establish:

- **Identity and ownership:** entity/instance key, lifecycle boundary, authoritative store, cached or derived projections, and every actor that can write it.
- **States:** named predicates over the actual fields, initial/recovered state, terminal states if any, and unknown or inconsistent combinations. Distinguish observed reachable states from merely representable combinations and intended-but-unimplemented states.
- **Transitions:** source, event, guard, destination, side effects, and code evidence. Cover success, failure, retry, cancellation, reset, timeout, and recovery where they exist. Mark absent or unknown paths rather than inventing them.
- **Invariants:** what must always hold, who enforces it, and the evidence for that rule. Separate product requirements and tests from assumptions inferred from names or UI copy.
- **Time and concurrency:** pending work, identity/generation checks, stale completions, duplicated or reordered events, atomicity boundaries, restart/rehydration, and disagreement between client and server.

Cite repository-relative paths, symbols, and line ranges for state predicates, transitions, and safeguards. Trace callers before calling a transition unguarded. A type, disabled button, test, or database constraint may enforce a different boundary than the apparent writer. When evidence conflicts, retain both and label the contract unresolved.

## Test consequential claims

Try to disprove each high-impact risk. Check reachable traces, existing guards, transactions, idempotency, cancellation cleanup, and regression tests. State whether the finding is reproduced, source-supported but unrun, or a hypothesis needing verification. A missing test is not evidence of a bug; missing source is not evidence of a missing safeguard.

When feasible, use existing isolated tests or a small deterministic scratch harness to exercise important transitions and counterexamples. For high-impact concurrency, retry, or ordering risks where hand-picked test cases miss interleavings, recommend model checking (such as TLA+ / statecharts—routing to PStack’s `/statechart` or `create-formal-verification-skill` when available) mapped to the real code transitions and replayed against the implementation. First inspect commands for live services, credentials, writes, or external effects. Use synthetic data and permitted test environments; do not mutate production or send real notifications to prove a theory. Report unrun checks and their blockers. Model tests establish model behavior, not application behavior, unless the real implementation was exercised.

For each risk, give a concrete starting state, event sequence or interleaving, actual/potential result, violated requirement, impact, and evidence. If reachability or intended behavior is unknown, preserve that uncertainty instead of upgrading it to a confirmed defect.

## Deliver the audit

Lead with the inventory count, coverage limits, and the most consequential findings. Include every confirmed machine in a compact inventory, then enough detail to reconstruct its states and transitions; keep deep traces proportional to risk. Include healthy machines, rejected leads, existing explicit machines, and unresolved candidates without inflating the implicit-machine count. Use diagrams only when they clarify the model and distinguish inferred edges from observed ones.

Recommend the smallest useful improvement per finding: document a stable contract, derive redundant state, introduce a discriminated union or explicit transition function, centralize ownership, enforce an invariant, add an idempotency/generation guard, model-check a concurrent lifecycle with a statechart plus code replay, or test a specific sequence. When a transition contract or invariant is ambiguous, hand the unresolved expectation to `understando` (when available) to confirm owner intent before rewriting behavior. “Keep as is” is valid. A library or rewrite is a tradeoff, not the default answer.

Use the project's audit location or the user's requested format. For a substantial audit without a convention, save a standalone report at `docs/state-machines.md`, checking for existing work before updating it. Keep app-specific reports outside this skill. End with what was searched and traced, checks actually run, areas still unverified, and the next useful action. Do not claim exhaustive discovery beyond the recorded boundary or implementation changes that were only recommended.
