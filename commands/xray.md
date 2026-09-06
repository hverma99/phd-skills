---
description: Cross-check every quantitative claim in a paper against the code/data that produced it.
argument-hint: [path to paper, or "." for current project]
---

Run the `code-paper-audit` skill against the paper located at `$ARGUMENTS`
(if `$ARGUMENTS` is `.` or empty, treat the current project directory as the
paper location and locate the manuscript source and results/code within it).

Follow the code-paper-audit workflow: extract every quantitative claim from the
paper's text, tables, and figure captions; delegate the claim-to-artifact
mapping and verification to the `code-paper-auditor` agent (read-only, ideally
in an isolated session); and produce the findings report grouped into
**Critical / Major / Minor / Unverifiable** severity, per `skills/code-paper-audit/SKILL.md`.

Present the final report to the user directly. Do not modify the paper or the
code as part of this command — this is an audit, not a fix.
