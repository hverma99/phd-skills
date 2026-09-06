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

## Why hooks are opt-in, not auto-installed

`setup.ps1` and `setup.sh` only copy `skills/`, `agents/`, and `commands/` into
`~/.claude/`. They deliberately do not touch `hooks/` or any `settings.json`.
Hooks require editing a global, shared configuration file that affects every
Claude Code session on the machine, not just work done inside this repo's
skills. Auto-installing a hook via a setup script would mean a `git clone` +
one script run silently changes global behavior (e.g., blocking certain Bash
commands) without the user having reviewed and consciously opted into that. A
hook is exactly the kind of change that should go through deliberate review —
via the `update-config` Claude Code skill, which understands the current
`settings.json` schema and won't clobber other hooks or permissions already
configured — rather than being a side effect of installing the rest of this
repo.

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

- **SNL-UCSB/paper-writing-skill** — kept the concept of a staged pipeline with
  explicit style gates and a red-team pass before submission, and of treating
  figure generation as its own synthesis step distinct from prose drafting.
  The specific gate criteria and red-team checklist were rewritten from
  scratch for this domain (e.g., checking solver reproducibility and physical
  units rather than the ML-paper conventions that repo's gates were tuned for).

- **fcakyon/phd-skills** — kept the idea that experiment discipline (designing,
  launching, debugging, comparing, reproducing) deserves its own codified
  skill with hard guardrails, rather than being left to ad hoc habit. This
  repo's `experiment-workflow` skill (and its warnings against restarting a
  job on a single non-converged proxy metric, or deleting result files from a
  guessed path) is a from-scratch rewrite of that idea for an
  optimization-solver / PINN-training context rather than the general
  experiment-runner context that repo targets.
