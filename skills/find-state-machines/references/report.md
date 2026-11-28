# Audit report contract

Adapt the presentation to the app and requested scope. Keep these facts, not a prescribed amount of prose. Use stable IDs so recommendations, diagrams, and tests refer to the same machine.

## Summary and coverage

- App/repository, revision, relevant dirty files, date, and requested boundary.
- Confirmed implicit/partly explicit machines, separately counted explicit machines and unresolved candidates. List rejected leads with short reasons.
- Main risks and decisions, with confidence and evidence rather than an unexplained severity score.
- Coverage register: feature/subsystem, entrypoints and stores inspected, search/trace performed, disposition, and remaining gap. Report sampled or inaccessible areas explicitly. Counts of files or matches alone are not coverage.

## Inventory

| ID | Machine / entity | Representation and owner | States at a glance | Risk / confidence | Evidence |
| --- | --- | --- | --- | --- | --- |

Every confirmed machine gets a row, including those needing no change. Group trivial, repeated instances only when they share a verified implementation; record the callsites or scope of the group.

## Machine record

**ID and purpose:** What behavior depends on history? Which entity/instance does this describe? Is the model implicit, partly explicit, or already explicit?

**Ownership and lifetime:** Source of truth, writers, projections, persistence, initialization/rehydration, termination, child/concurrent machines, and external actors.

**States:** Name each state with its predicate over real fields. Include initial/recovery and terminal behavior. Label source-observed, runtime-observed, inferred, unknown, or intended-only states; identify overlapping predicates and inconsistent combinations.

**Transitions:**

| From predicate | Event / actor | Guard | To predicate | Effects / durability | Source |
| --- | --- | --- | --- | --- | --- |

Include same-state events when they have effects. Note ignored/rejected events and unknown transitions when relevant. A source citation should identify `path:line-range` and the symbol; cite both the guard and write if separated. Mark inferred edges explicitly, including in diagrams.

**Invariants and evidence:** Separate the rule, its authority, and its enforcement. Distinguish safety (“a cancelled job never publishes”) from progress (“a leased job eventually completes or becomes retryable”), including timing/fairness assumptions. If the product never promised a rule, do not present it as violated.

**Risks and checks:** For each actionable finding, supply:

1. Starting state and concrete event sequence or interleaving.
2. Observed or predicted outcome and user/system impact.
3. Rule or requirement at issue, counter-evidence checked, and confidence.
4. Test/reproduction command, result, and whether it ran the real app or only a model. If unrun, say why.
5. Smallest recommendation, likely owner/files, tradeoffs, and a testable acceptance condition. Keep proposals separate from existing behavior.

**Open questions:** Missing code, inaccessible service behavior, ambiguous intent, or uncertain reachability; explain what evidence would resolve each.

## Closing handoff

Summarize checks run, areas remaining, and prioritized next steps. State that app code was unchanged when true. Discovery does not require implementing the recommendations. If no defects were established, say so without implying that untested paths are proven safe.
