# Design rationale

## Why skills vs. agents vs. commands

These three mechanisms look similar (all are markdown files that shape Claude's
behavior) but serve different purposes here, and the split is deliberate rather
than arbitrary:

- **Skills** (`skills/*/SKILL.md`) are the primary unit of workflow knowledge.
  They are read in full by the main model when triggered — either
  automatically, because the task matches the skill's description, or
  explicitly, via a slash command. A skill is where the actual reasoning steps,
  checklists, and domain judgment live (e.g., how to design a falsifiable
  ablation set, how to classify a solver failure mode). Skills are meant to be
  read by the same context that's doing the main work, because the workflow
  they describe usually needs to interleave with everything else that context
  already knows about the project.

- **Agents** (`agents/*.md`) are focused subagents with restricted tool access,
  dispatched *by* a skill (or directly by the user) to do one bounded job
  outside the main context. The main reason to push work into an agent rather
  than doing it inline is twofold: (1) tool restriction — `code-paper-auditor`
  only gets `Read, Grep, Glob, Bash` and is explicitly told it may not edit
  anything, which is a much stronger guarantee than "please don't edit
  anything" written into a skill that runs with full tool access; and (2)
  context isolation — an audit or review agent should see the paper and code as
  they exist on disk, not as a running commentary of edits-in-progress in the
  main session, so it doesn't accidentally "verify" a claim against an edit
  that hasn't been saved yet, or get talked into treating a mismatch as fine.

- **Commands** (`commands/*.md`) are thin, manually-typed slash-command
  triggers for workflows that also exist as skills. They exist for the cases
  where auto-triggering isn't reliable or desirable — you want to invoke
  `/xray` or `/fortify` on demand, with explicit arguments (a path, a venue
  name), rather than hoping the model's description-matching decides now is
  the right moment. A command file should stay thin: it points at the skill
  and agent that do the real work rather than duplicating their content, so
  there's exactly one place (the skill) where the actual logic is written and
  maintained.

## Inspired-by, in more detail

This repo contains **no verbatim text copied from any of the four source
repos below**. Every skill, agent, and command was written from scratch for
this PSE/ChemE workflow; what was borrowed in each case is a structural idea
or workflow shape, not sentences, not rule text, not file contents.

- **flonat/flonat-research** — this repo's broad split of skills, agents, and
  rules/context files for a dual-client research setup was the model for
  keeping "workflow knowledge" (skills) separate from "bounded, tool-restricted
  execution" (agents) here. Its `code-paper-auditor`/`claim-verify`-style
  agents were the direct inspiration for this repo's own
  `code-paper-auditor` — but the actual verification logic, severity taxonomy,
  and read-only constraints here were written independently for a
  Pyomo/GAMS/PINN-log context rather than adapted from that repo's version.

- **andrehuang/academic-writing-agents** — its parallel-review-agent structure
  (many focused reviewers instead of one monolithic pass) motivated splitting
  paper-quality checks across separate agents (`prose-polisher`,
  `consistency-checker`, `figure-critic`, `peer-reviewer`) rather than one
  do-everything reviewer. Its 30 codified writing principles were not reused —
  a ChemE/PSE paper has different prose conventions (heavier notation, unit
  discipline, solver/method reproducibility expectations) than the general
  academic-writing rules that repo encodes, so the actual style rules live
  independently in `skills/paper-writing/`.

- **SNL-UCSB/paper-writing-skill** — kept the concept of treating figure
  generation as its own synthesis step distinct from prose drafting, and of a
  staged draft order (formulation before results before a rewritten
  introduction). Its style-gate/red-team apparatus was replaced outright,
  not adapted — `skills/paper-writing/` now uses the Gopen & Swan clarity/
  cohesion framework (see below) as the editing lens instead.

## paper-writing's actual basis (not one of the four source repos)

`skills/paper-writing/SKILL.md` is built on two sources outside the four
repos above, both supplied directly by the user rather than found
independently:

- **Gopen & Swan, *The Science of Scientific Writing* (1990)**, as taught in
  Duke's Scientific Writing Workshop (Nathan Sheffield, Duke IGSP, 2011) —
  the four-problems/four-fixes framework (subject-verb distance,
  nominalizations, old-before-new information flow, passive voice) is a
  well-established teaching framework, not an invention of this repo; it
  replaced an earlier from-scratch attempt (`gate_mechanical.md` /
  `gate_semantic.md`) that was less rigorous and more ad hoc.
- **The Maravelias group's Word template** (Lingxun Kong) — reproduced
  directly in `skills/paper-writing/maravelias_format.md` as reference data
  (exact Word style names/specs, the set/variable/parameter bold-italic
  notation convention), since it's the user's own group's format, not
  external material being adapted.

- **fcakyon/phd-skills** — kept the idea that experiment discipline (designing,
  launching, debugging, comparing, reproducing) deserves its own codified
  skill with hard guardrails, rather than being left to ad hoc habit. This
  repo's `experiment-workflow` skill (and its warnings against restarting a
  job on a single non-converged proxy metric, or deleting result files from a
  guessed path) is a from-scratch rewrite of that idea for an
  optimization-solver / PINN-training context rather than the general
  experiment-runner context that repo targets.
