# Roles and isolation

Keep evidence triage, [trace review](trace-review.md), verifier selection and unresolved questions in the owner conversation. When traces are missing, you can split [early development runs](early-development.md) across independent scenarios. Give each worker a separate scratch directory or worktree.

Before leaving draft, give a fresh, non-forked validator the package and [completion contract](../SKILL.md#completion-contract). Have it run the controls and offline code-check replays through the real grader, inspect the allowlisted judge payloads for label leaks and return observed results.

Without subagents, run the same deterministic scripts inline, inspect the payloads and disclose that the author checked the draft. See the [harness mapping](../../run-eval/references/harnesses.md).
