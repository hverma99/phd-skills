# Red-Team Protocol

An adversarial review pass, run by a reader who did not write the text being
reviewed (a fresh agent session, a collaborator, or yourself after enough time
has passed that you've lost the writer's context). The point of the protocol
is that the person who drafted a sentence is the worst-positioned person to
spot what's wrong with it — they read what they meant, not what's on the page.

## What the pass does

The red-team reviewer:

1. Re-runs every check in `author_profile/gate_mechanical.md` against the
   current draft, even if the writer claims to have already done so. Mechanical
   checks are cheap to verify and expensive to trust on faith.
2. Applies `author_profile/gate_semantic.md` with a **cold-reader lens**:
   assume no prior context beyond what's on the page. If a symbol, acronym, or
   claim depends on something the writer knows but didn't write down, that's a
   finding — "I understood it because I already knew it" doesn't count as the
   text working.
3. Returns a **findings list**, not a pass/fail verdict. Each finding gets:
   - **Location** (section, paragraph, or line/equation number).
   - **Severity** — see below.
   - **What's wrong**, stated as an observation, not a rewrite. The red-team
     pass diagnoses; it does not fix. Fixes belong to a separate pass (e.g. the
     `prose-polisher` agent) working from this findings list.

A verdict like "looks good" or "ready to submit" is not an acceptable output of
this pass — it tells the writer nothing they can act on and hides whatever the
reviewer didn't have time to check carefully.

## Severity levels

- **Blocking** — the claim is unsupported, a symbol is redefined inconsistently,
  a figure is referenced but doesn't exist, an optimality gap or result number
  contradicts itself across sections. Must be resolved before the section is
  considered clean.
- **Major** — a reader outside the immediate subgroup would lose the thread
  here, a claim is stated more strongly than the evidence supports, related
  work is characterized unfairly. Should be resolved before submission.
- **Minor** — style/register drift, a figure caption that's technically
  correct but not self-sufficient, a section that ends without tying back to
  the central claim. Worth fixing but not a submission blocker on its own.

## Running it iteratively

A single pass rarely produces a clean section — fixing blocking findings
often surfaces major ones that were masked by the bigger problem, and vice
versa. Run the loop:

1. Red-team pass produces a findings list for the section.
2. Fixes are applied against that list (not opportunistically beyond it).
3. Red-team pass re-runs on the changed section only, checking both that
   listed findings are actually resolved and that the fixes didn't introduce
   new ones.
4. Repeat until a pass returns zero blocking and zero major findings.

If the harness has the `/loop` skill available, this review-fix-review cycle
is a natural fit for it — set it to re-run the red-team pass at each interval
and stop once the findings list is empty at Blocking/Major severity.

## Ledger

Keep one findings ledger per section as a plain markdown checklist, e.g.
`red_team/results_section.md`:

- Each finding is one checklist line: `- [ ] (Major) §4.2, Table 3: reported
  optimality gap 2% here vs. 0.02 in text — units inconsistent`.
- When a fix is applied, check the line and add a one-clause note on what
  changed — don't delete resolved findings, since a later pass reintroducing
  the same issue is itself useful signal.
- A section is "clean" when every Blocking and Major line is checked. Minor
  lines can be triaged into a backlog if a deadline forces prioritization, but
  make that decision explicitly rather than by omission.

The ledger is disk-backed on purpose: it survives across sessions, gives you
an audit trail of what was actually reviewed versus assumed fine, and lets a
fresh reviewer (human or agent) pick up mid-cycle without re-deriving the
state of the review from scratch.
