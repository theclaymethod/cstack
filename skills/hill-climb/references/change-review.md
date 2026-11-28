# Reviewing automated changes

Open the review with 3–5 plain lines on what the end user will experience differently. Group before/after cases, checks, regressions, and uncertainty under those lines, with one adoption decision per item. Put spec changes, assertions, diffs, and receipts one click down. At a checkpoint, offer these choices:

- **Review now.** The user can accept named changes, request revisions, or decline.
- **Continue.** Keep exploring until the current campaign’s agreed stopping condition, then return for review.
- **Continue for N more rounds.** Count completed search blocks (or attack/repair rounds for Cross-Examine). Stop for review after N, or sooner if the existing budget or stopping rule ends the run.

Honor a cadence the user already chose. The coordinator tracks remaining rounds across workers and resumes. Nested skills return their evidence to it. During a batch, a tested candidate can be the next experimental parent. Preserve the approved baseline. Existing scope, budgets, independent review, and human-label requirements still apply.

## Private local checkpoints

When freezing the contract for an isolated campaign, record any explicit owner authorization for private local Git checkpoints and the scope it covers, including the isolated branch or worktree and any workers covered. Within that scope, candidate commits may be used for recovery or experimental parentage while review is pending. Record the checkpoint SHA with the candidate evidence. Keep those commits local and separate from the approved baseline and active targets. Without recorded checkpoint authority, keep proposed changes uncommitted as patches or file snapshots with content hashes until the user explicitly accepts the specific change or tested bundle.

## Adoption

At the stopping point, review the accumulated changes against the last accepted baseline. Obtain explicit user acceptance of the exact change or tested bundle before adopting it into any active target, including a grader, rubric, skill, or release target. A request to continue, an automated verdict, a passing score, or silence leaves the changes pending. Keep pending work out of the active target.

Record acceptance against the reviewed content. If the user selects a subset, test that combination; if its behavior differs from what they accepted, present it again. Later edits require fresh acceptance. Outside the private checkpoint scope, commit only accepted content when committing is within scope. Push, merge, or deploy only under the corresponding authority. If nothing changed, report the result without asking for acceptance.
