<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/brand/cstack-dark.svg">
    <img src="docs/brand/cstack-light.svg" width="280" alt="CSTACK">
  </picture>
</h1>

CStack is a network of small skills for eval-driven development. Use them to brainstorm what to test, refine what counts as success, challenge the evals with harder situations, and hill-climb the generator against them.

[One-page cheat sheet](docs/cstack-cheatsheet.pdf) — each skill, when to reach for it, the usual order, and the install command.

Not sure which skill fits the files you already have? Use [`/help`](skills/help/SKILL.md). Learning the pack on the playground? Use [`/tutor`](skills/tutor/SKILL.md). Start with one checked eval in a short sitting, or resume the full playground.

## Start with the evidence you have

Enter wherever you have evidence. An idea can go to `/bootstrap` for an interview. An existing green eval can go straight to `/adversarial-cases` to find a meaningful failure it misses. A failing row with a sound grader can go straight to `/hill-climb`. Skills working on the same eval share one decision ledger. Each reads the prior decision, follows links to the actual artifacts, and appends its result for the next skill. See the [handoff convention](skills/create-eval/references/decision-ledger.md).

```mermaid
flowchart TD
    O["Observe me<br/>/expert-mode"] --> D["Extract judgments<br/>/distill-me"]
    D --> C["Author evals<br/>/create-eval"]
    B["Start from intent<br/>/bootstrap"] --> C
    P["Have production traces"] --> E["LangChain eval-engineering"] --> C
    C --> J["Align with labels<br/>/calibrate-judge"] --> R["Measure<br/>/run-eval"]
    C --> R
    R --> X["Challenge the scoring<br/>/cross-examine"] --> C
    X -. "Offer to retain judgments" .-> J
    R --> A["Challenge existing cases<br/>/adversarial-cases"]
    A -->|"situations.md"| C
    A -. "Open expectations" .-> B
    A -.-> X
    R --> H["Improve<br/>/hill-climb"] --> R
    R --> CC["Improve target and judge<br/>/co-climb"]
    CC --> A
    CC --> H
    CC --> J
    R --> L["Remove complexity<br/>/ablation"] --> R
    M["Upgrade a model"] --> BL["Retest prompts and context<br/>/bitter-lesson"] --> L
```

With good production traces, use LangChain's [eval-engineering](https://github.com/langchain-ai/langchain-skills/tree/main/config/skills/eval-engineering) for grounded tasks, environments, and verifiers. It is referenced, not bundled.

| | Skill | Use it to |
| --- | --- | --- |
| <img src="skills/expert-mode/assets/icon.svg" width="22" height="22" alt=""> | [expert-mode](skills/expert-mode/SKILL.md) | Capture explicit judgments locally while you work, with optional session-gated hooks. |
| <img src="skills/distill-me/assets/icon.svg" width="22" height="22" alt=""> | [distill-me](skills/distill-me/SKILL.md) | Recover judgments from a session via parallel read-only lenses without duplicates. |
| <img src="skills/bootstrap/assets/icon.svg" width="22" height="22" alt=""> | [bootstrap](skills/bootstrap/SKILL.md) | Interview for intent, confirm spec boundaries, and index reviewed scenarios. |
| | [find-state-machines](skills/find-state-machines/SKILL.md) | Trace lifecycles encoded across fields, guards, and callbacks. See the [validation report](evals/find-state-machines/REPORT.md). |
| <img src="skills/create-eval/assets/icon.svg" width="22" height="22" alt=""> | [create-eval](skills/create-eval/SKILL.md) | Turn reviewed evidence into native or Harbor cases and verify controls in isolation. |
| <img src="skills/calibrate-judge/assets/icon.svg" width="22" height="22" alt=""> | [calibrate-judge](skills/calibrate-judge/SKILL.md) | Fit and validate a judge with separated proposer, blind judge, and code comparator roles. |
| <img src="skills/run-eval/assets/icon.svg" width="22" height="22" alt=""> | [run-eval](skills/run-eval/SKILL.md) | Execute frozen evals with code-owned mechanics and fresh blind judge subagents. |
| <img src="skills/cross-examine/assets/icon.svg" width="22" height="22" alt=""> | [cross-examine](skills/cross-examine/SKILL.md) | Audit scoring with isolated attackers, worktree repairs, and a fresh intent reviewer. |
| <img src="skills/adversarial-cases/assets/icon.svg" width="22" height="22" alt=""> | [adversarial-cases](skills/adversarial-cases/SKILL.md) | Challenge existing evals, review harder situations in `situations.md`, and build isolated fault cases for Create Eval and audits. |
| <img src="skills/hill-climb/assets/icon.svg" width="22" height="22" alt=""> | [hill-climb](skills/hill-climb/SKILL.md) | Improve a target in parallel worktrees under a pre-reserved eval budget. |
| <img src="skills/co-climb/assets/icon.svg" width="22" height="22" alt=""> | [co-climb](skills/co-climb/SKILL.md) | Challenge evals and improve the generator across isolated target worktrees and blind judge cycles. |
| <img src="skills/ablation/assets/icon.svg" width="22" height="22" alt=""> | [ablation](skills/ablation/SKILL.md) | Remove complexity in parallel worktrees anchored to the original baseline. |
| <img src="skills/bitter-lesson/assets/icon.svg" width="22" height="22" alt=""> | [bitter-lesson](skills/bitter-lesson/SKILL.md) | Retest prompts and scaffolding across isolated model-by-design cells on upgrades. |
| <img src="skills/help/assets/icon.svg" width="22" height="22" alt=""> | [help](skills/help/SKILL.md) | Read the workspace and name the single next skill. |
| <img src="skills/tutor/assets/icon.svg" width="22" height="22" alt=""> | [tutor](skills/tutor/SKILL.md) | Turn one product boundary into a checked eval, or practice the full playground. |
| <img src="skills/author-short-tutor/assets/icon.svg" width="22" height="22" alt=""> | [author-short-tutor](skills/author-short-tutor/SKILL.md) | Interview the course owner, agree on exercise gates, and build a one-hour tutor. |

Reviews [offer to retain useful corrections and labels](skills/expert-mode/references/calibration-capture.md) for later judge calibration. Saving a proposal does not confirm its label or activate Expert Mode.

Use [Co-Climb](skills/co-climb/SKILL.md) to improve eval coverage and generator behavior together. Start with judge calibration, an adversarial challenge to a covered promise, or a disputed result. Keep multiple promising branches within a budget, alternate target changes and judge calibration in separate blocks, and re-score saved outputs after judge changes. Exploratory retention is separate from confirmed promotion. Reserve a sealed final comparison. The [co-climb decision eval](evals/co-climb/README.md) covers branch selection, evidence boundaries and judge handoffs.

## Agent architecture

Skills keep human judgment, Socratic interviews, and change-review gates inline while isolating everything that benefits from clean context or concurrency: fresh non-forked subagents for blind judging and intent review, parallel fan-out for extraction/scenario/attack slices, Git worktrees returning uncommitted diffs for candidate edits and model-comparison cells, code-owned mechanics for projection/hashing/comparison, Harbor container/verifier separation for executable tasks, optional authorized cross-provider judge diversity, and opt-in session-gated hooks (reference-only) for `expert-mode`. Every skill degrades gracefully on single-agent harnesses with explicit isolation disclosures. See the [agent architecture guide](docs/agent-architecture.md) and [per-harness mapping](skills/run-eval/references/harnesses.md).

## Name the validation

| Level | What it means |
| --- | --- |
| Untuned | The original target's baseline before optimization. |
| Synthetic injection cases | Constructed inputs and controlled failures. |
| Adversarial cases | Targeted attempts to expose failures or scoring gaps. |
| True labeled data | Human judgments on real examples, within their reviewed scope. |

Untuned describes the target; the other rows describe evidence. Playground checks use synthetic and adversarial cases. Keep independent labeled examples outside tuning. See the [validation notes](docs/validation.md). To test whether a skill asks, waits, and edits at the right time, use the [multi-turn interview and thread-review evals](evals/intent-turns/README.md).

## Install and try it

```bash
npx skills add theclaymethod/cstack \
  --skill expert-mode distill-me bootstrap find-state-machines create-eval run-eval cross-examine hill-climb co-climb adversarial-cases calibrate-judge ablation bitter-lesson help tutor author-short-tutor \
  -a codex -a claude-code -a cursor --copy
```

Keep the skill folders together for shared references. Start a new agent session. Codex uses `$bootstrap`; Claude Code and Cursor use `/bootstrap`. See [installation options](docs/install.md).

From this checkout, create a disposable [playground](fixtures/playground/README.md):

```bash
python3 fixtures/playground/scripts/new_workspace.py --out eval-runs/playground
cd eval-runs/playground
python3 -m methods.run --out eval-runs/methods
```

Prefer [Harbor](skills/create-eval/references/formats.md) for new executable agent tasks; existing formats remain supported. [Synthetic generation](skills/adversarial-cases/references/synthetic-methods.md), [failure injection](skills/adversarial-cases/references/failure-methods.md), and [DSPy handoffs](skills/hill-climb/references/data-handoff.md) are references. Implementations stay in your project.

Capture stays local unless you request an export. Installing skills does not activate capture or upload data.

Skill icons from [game-icons.net](https://game-icons.net) (CC BY 3.0); see [NOTICE](NOTICE).

[Sources](SOURCES.md) · [MIT license](LICENSE)
