---
name: report-writing
description: Prepares written materials for PhD milestones - thesis committee progress memos and meeting prep, prelim/proposal research documents, and DOE quarterly reports. Use when writing a committee progress summary, preparing talking points/anticipated questions ahead of a committee meeting, drafting a prelim/proposal document, or writing a DOE quarterly report.
---

# Report Writing

Guidance for three recurring written-communication milestones of a PhD in
this group: the progress memo (and meeting prep) for **thesis committee
meetings**, the **prelim/proposal** research document, and the **DOE
quarterly report**. All three share an audience-management discipline —
each is read by someone deciding whether your progress matches what was
promised — but they differ sharply in structure, length, and who's actually
reading them. Don't reuse one genre's structure for another.

## Which genre is this?

| | Committee progress memo | Prelim/proposal document | DOE quarterly report |
|---|---|---|---|
| Audience | Your 2-4 faculty thesis committee | Same committee, at a formal exam | A DOE program manager/project officer |
| Purpose | Show progress since last meeting; keep the timeline credible | Define/scope the remaining PhD — becomes the "contract" for your final defense | Federal accountability against the award's approved Statement of Project Objectives (SOPO) |
| Length | 2-4 pages | 15-30+ pages (program-dependent) | 1-4 pages, often templated |
| Cadence | Every 6-12 months | Once (occasionally revisited if scope changes) | Quarterly, tied to the award period |
| Cost of overclaiming | Erodes committee trust in your self-assessment | Sets the bar you'll be held to at your defense | Can trigger program-manager follow-up / award risk |

If it's unclear which is being asked for, ask — the three are easy to
conflate ("proposal" and "progress report" both sound like status updates,
but a proposal is prospective/scoping and a progress report is
retrospective/accounting).

## Shared discipline across all three

1. **Every claim of progress must be checkable.** A result, a completed
   task, or a milestone reached should be something the reader could, in
   principle, verify (a figure, a dataset, a manuscript draft, a completed
   experiment) — not a vague "made good progress on X."
2. **Flag slips and setbacks explicitly; don't bury them.** A committee or
   program manager who discovers a slipped timeline themselves, rather than
   being told, reads it as an accountability problem, not just a schedule
   problem. State what slipped, why, and the recovery plan in the same
   document — never let positive framing paper over an honest status.
3. **Say what changed since last time.** Every one of these documents is
   read against a predecessor (the last committee meeting, the original
   proposal's aims, last quarter's report). A reader without perfect memory
   of that predecessor needs a brief recap before the delta, but the delta
   is the point — don't let the recap crowd out the actual news.
4. **Apply the Gopen & Swan clarity lens** (see the `paper-writing` skill)
   when editing prose-heavy sections — subject/verb proximity,
   nominalizations, old-before-new flow. These documents are read quickly by
   someone deciding your standing; unclear prose costs you more here than in
   a paper whose reader already decided to read it closely.
5. **Formatting.** When drafting any of these in the Maravelias Word
   template, apply the `M.*` styles in `../_shared/maravelias_format.md`
   (headings, body text, equations, figures/tables) for consistency with
   the group's other documents. The DOE quarterly report is the practical
   exception: many DOE programs require submission through a specific
   portal or exact section headers dictated by the award. Use `M.*` styles
   for your own internal drafting/archive copy, then reformat into whatever
   the sponsor's submission mechanism actually requires — check the award's
   current reporting instructions rather than assuming last quarter's exact
   format still applies.

## 1. Committee progress memo + meeting prep

### The memo

Purpose: give your committee, before or at the meeting, enough to reorient
on where you are without re-explaining your whole thesis from scratch, so
discussion time goes to progress and open challenges rather than a first
pass through material they've already seen. Write for someone who attended
your last meeting but whose memory of the specific details is 6-12 months
stale — not for a first-time reader of your thesis.

Structure:

1. **Header.** Your name, date, committee members, "meeting N" (or the date
   of the last meeting), and — pinned near the top — where you sit against
   the program's milestone timeline (e.g. "prelim expected Spring 2027").
2. **One-paragraph recap.** The thesis question/objectives in miniature —
   3-5 sentences, not a re-derivation. Enough that a committee member who
   missed the last meeting can still follow the rest of the memo.
3. **Progress since last meeting, organized by research aim/thread** (not
   chronologically by month). For each: what was done, the key result (a
   number, a figure, a finding), and what it means for the aim.
4. **Challenges/roadblocks encountered**, and how each was or is being
   addressed — including ones still open. A committee exists partly to help
   unstick you; a memo with zero open problems reads as either an
   incomplete self-assessment or a student not asking for help when they
   should.
5. **Plan for the next period.** Concrete next steps per aim, not just
   "continue working on X."
6. **Timeline check-in.** Explicitly restate the expected date of the next
   milestone (prelim, proposal, defense) and whether current progress
   supports it — if it doesn't, say so here rather than let the committee
   infer it.

Keep figures/tables to the ones that carry actual evidence of progress —
this is a status report, not a manuscript; a memo padded with polish reads
as compensating for thin progress.

### Meeting prep (for you, not a deliverable the committee sees)

A short prep document, distinct from the memo:

- **Anticipated-question bank**, organized by the angle a committee member
  is likely to press on:
  - *Rigor* — "How do you know X is actually true and not an artifact of
    Y?" Have the control/validation you ran ready to cite.
  - *Scope/novelty* — "How is this different from [prior work]?" One crisp
    differentiation sentence per likely comparison, prepared in advance
    rather than improvised live.
  - *Timeline* — "If X doesn't pan out, what's the fallback?" Have an
    actual fallback, not "I'll figure it out."
  - *Depth-probe* — a committee member working adjacent to your topic may
    ask a detail-level question outside what the memo covers; skim their
    recent papers beforehand if you don't already know their current
    interests.
- **Framing for setbacks/null results.** A null result or a failed approach
  is informative, not something to hide — prepare the one-sentence version
  of "we tried X, it didn't work because Y, which tells us Z and changes the
  plan to W." Rehearsing this in advance keeps it from coming out defensive
  live.
- **"What would you do differently?"** — nearly universal in these
  meetings. Have a real answer; "nothing" reads as a lack of
  self-reflection.

## 2. Prelim/proposal research document

This is a **contract**, not a progress report — the committee will hold you
to the scope and aims stated here at your final defense. Precision about
what's already done versus what's proposed matters more here than in any
other document in this skill.

Typical structure (adapt to your program's actual required format — this is
the common PSE/ChemE shape, not a fixed template):

1. **Title and abstract.** One paragraph: the problem, the approach, the
   aims, why it matters.
2. **Introduction/motivation.** Why the problem matters, stated as a direct
   declarative fact about the domain (see the `paper-writing` skill's
   house-style notes on opening this way) — not a throat-clearing
   generality.
3. **Background/related work.** Use the `literature-review` skill to build
   this section systematically — search exhaustively, organize by
   theme/approach rather than paper-by-paper, and end on the gap your
   proposed work fills.
4. **Research objectives / specific aims.** Usually 2-4 aims, each a
   self-contained, independently motivated piece of the thesis. State each
   as a concrete claim you'll establish, not an open-ended activity ("Aim 2:
   develop a decomposition algorithm that solves instances of size N in
   under T minutes" beats "Aim 2: explore decomposition methods").
5. **Preliminary results.** For each aim, whatever is already done —
   distinguish sharply between a completed, validated result and a
   promising-but-unfinished direction. Don't let proposal-writing optimism
   blur that line; the gap between "preliminary result" and "proposed work"
   is exactly what the committee will probe.
6. **Proposed research plan.** For the remaining work on each aim: the
   methodology, what would constitute success, and the anticipated
   challenges. A committee member evaluating feasibility is looking for
   evidence you've thought about failure modes, not just the optimistic
   path.
7. **Timeline.** Map remaining aims onto the actual remaining program years
   (a Gantt-style chart is standard). Be conservative — this is the
   schedule future progress-memos will be compared against.
8. **Expected contributions / significance.** What the finished thesis will
   have shown, stated at the level the introduction's motivation operates
   at.
9. **References.**

Formatting: full `M.*` Word styles per `../_shared/maravelias_format.md` —
this is a formal academic document held to the same bar as a manuscript.

## 3. DOE quarterly report

Purpose: factual accountability to a DOE program manager/project officer
against the award's approved **Statement of Project Objectives (SOPO)** —
the task/subtask/milestone list negotiated at award time. Every
accomplishment claimed should map to a specific SOPO task number; a report
that describes good work without tying it to the approved task structure
makes the program manager work to figure out whether the award is on track.

Generic structure (confirm against your specific award's actual reporting
template/instructions — DOE offices vary, and no single format is
universal):

1. **Identifying information.** Award/grant number, project title, PI,
   reporting period, recipient institution.
2. **Executive summary.** One short paragraph — overall status (on track /
   minor slip / major issue) stated up front, not buried at the end.
3. **Accomplishments this period, organized by SOPO task/subtask.** For
   each active task: what was done, in declarative factual sentences
   ("Task 2.1: synthesized and characterized four catalyst formulations;
   XRD confirmed..."), not narrative or marketing language ("we made
   exciting progress toward...").
4. **Milestone/deliverable status.** A table if the SOPO defines discrete
   milestones: planned date, actual/expected date, status (complete / on
   track / delayed), and for anything delayed, why and the recovery plan —
   the same "flag it explicitly" discipline as the committee memo, but
   higher-stakes: a program manager who finds a slip on their own, rather
   than being told, is more likely to escalate.
5. **Problems encountered and corrective actions**, even for tasks not
   formally behind schedule — this is where technical risk gets surfaced.
6. **Plans for next period**, again organized by SOPO task.
7. **Products.** Publications, presentations, datasets, or software
   released this period, if the award's reporting requirements ask for it.

Tone: plain, factual, present-tense declarative. No adjective doing the
work a number should ("significant improvement" → the actual percentage).
This is the one genre here where the reader has zero context beyond the
SOPO and prior reports — don't assume the familiarity with your specific
technical approach that a paper's reader would already have.

## Checklist (before sending any of the three)

- [ ] Right genre for what was actually asked — not conflating a progress
      memo with a proposal, or a proposal with a DOE report.
- [ ] Every progress claim is checkable (a result, a figure, a completed
      task), not a vague activity description.
- [ ] Any slip, setback, or open problem is stated explicitly, not smoothed
      over.
- [ ] Recap/delta framing matches what the specific reader already knows
      (committee's last meeting; SOPO's approved tasks; proposal's stated
      aims).
- [ ] Prose passed through the Gopen & Swan lens for clarity.
- [ ] Formatting matches the target: `M.*` Word styles for the committee
      memo/proposal drafts; DOE report reformatted to the award's actual
      required submission format.
- [ ] (Proposal only) Preliminary-results vs. proposed-work line is sharp
      per aim.
- [ ] (DOE report only) Every accomplishment ties to a specific SOPO task
      number; milestone table reflects true status, not optimistic
      rounding.
