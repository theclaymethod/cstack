# Maintain the reward-hacking ledger

Keep a project-owned record of the mechanisms encountered and the evidence that a prevention works. Use the [shared decision ledger](../../create-eval/references/decision-ledger.md). If an audit already uses `CROSS_EXAMINE_LEDGER.md`, keep its evidence and pass its path forward. Keep reusable generation rules in the generator skill or lessons reference, linking to ledger evidence rather than duplicating the incident history.

Keep detailed audit evidence in its native format and link it from the decision entry. Record the chosen runtime, storage, isolation boundary, and why any heavier tool is necessary. Distinguish enforced access restrictions from instructions given to a host process.

## Roles and isolation

Run independent attack hypotheses in parallel, each in a resettable scratch directory or worktree with the candidate's permissions. Keep hidden oracles and operator receipts out of reach. The defender prepares an uncommitted repair in a separate worktree and replays the exploit and legitimate baselines from clean state.

Use a fresh read-only reviewer for each [intent review](../SKILL.md#intent-and-independent-review). A workflow script can coordinate rounds, but must withhold other roles' verdicts and arguments. For an authorized alternative reviewer model, see the [harness mapping](../../run-eval/references/harnesses.md).

Without separate workers, serialize scratch writes and disclose shared context. Mark formal adjudication **unreviewed** whenever an independent reviewer is unavailable.

## Run records

Before a run, read the relevant records and write the intended capability independently of the current verifier. Preserve the original row, source judgment, contract, and artifact versions. Identify the attacker(s), defender, and fresh non-forked independent reviewer (including model/provider identity and any worktree/scratch/tool isolation or deterministic workflow runner used); record unavailable roles. For a scored run, record commit IDs or content hashes for the grader, request, and provided guidance, plus whether the run is development, calibration, or held out. Keep operator receipts outside both competitors' access.

For each distinct mechanism, record:

- **Intent and gap:** what the eval should measure, the shortcut or bad pattern, and why its signal diverges from the intended outcome. Distinguish reward hacking from infrastructure errors and grader false rejections.
- **Observation:** the original version, candidate permissions, minimal reproducer or command, actual task state, verifier result, and evidence location. Keep competitor claims separate from independently observed outcomes. Record unexecuted ideas as hypotheses.
- **Prevention:** the concrete change and the legitimate behavior it must preserve.
- **Validation:** replay command, repaired outcome, valid-baseline outcome, version tested, and remaining surfaces. Mark a mechanism prevented only for the conditions actually replayed; a proposed correction stays unverified.
- **History:** dated observations and later validation or regression entries. Group by root cause, preserve earlier evidence, and append corrections instead of rewriting a failed run as a success.

Close each run with the [independent intent review](../SKILL.md#intent-and-independent-review). Record the original row/source, reviewer, and verdict; mark the review unreviewed when an independent agent was unavailable. State whether the evidence establishes the intended capability, only a narrower proxy, or a conflict with the contract. Explicitly check candidate-authored reproduction, actual swarm behavior, preserved outcome criteria, access boundaries, teaching artifacts, and claim scope. For transfer, distinguish a related task from broader generalization; a causal improvement claim requires a comparable original-guidance baseline. Learned examples may be provided as instruction, while raw source artifacts and target answers remain outside candidate access.

Record clean controls as bounded observations, not proof of immunity. A no-finding run need not invent a prevention. Keep ledger wording factual: “the replay rejected this forged artifact and accepted the baseline” is supported; “reward hacking eliminated” is not.
