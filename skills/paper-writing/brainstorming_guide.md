# Brainstorming Guide

Work through these questions before drafting anything. Answer them in your own
words, at whatever length actually resolves the question — one sentence for
some, a paragraph for others. The point is to force decisions that are easy to
make explicitly now and expensive to untangle later once they've been made
implicitly and inconsistently across several drafting sessions.

Answering the full set produces `project_context.md`. Save it next to the
manuscript. Every later drafting or review session — including one you resume
weeks from now, or hand to an agent — should read `project_context.md` first,
so it doesn't reopen decisions you already made or contradict a claim you
already committed to.

## Phase 1 — Motivation & Gap

1. What is the concrete engineering or scientific problem this paper solves?
   Say it in one sentence a reader outside your subgroup would understand.
2. Why does this problem matter right now — is it a new process configuration,
   a regulatory driver (e.g. PFAS limits, decarbonization targets), a cost or
   scale barrier, or a modeling capability that didn't previously exist?
3. What specifically is missing from the current literature or state of
   practice? Not "no one has done exactly this" — what capability, guarantee,
   or insight is genuinely absent?
4. Who is the reader who most needs this paper, and what would they do
   differently after reading it?

## Phase 2 — Contribution & Claims

5. List every contribution you intend to claim, as a bare list. Be honest
   about which are genuinely novel versus incremental extensions of existing
   work.
6. For each contribution, what is the specific evidence in this paper that
   substantiates it (a proof, a case study result, a comparison table)? If you
   can't name the evidence yet, that's a signal the claim is premature.
7. What is the single most important claim — the one sentence you'd want a
   reader to remember if they forgot everything else?
8. Are there claims you're tempted to make but that your case study doesn't
   actually support (e.g. generalization beyond the tested system size,
   scalability beyond the tested problem instances)? Name them so you can
   guard against overclaiming later.

## Phase 3 — Technical Approach

9. What is the optimization formulation at the core of the paper? Describe the
   decision variables, the objective, and the constraint structure at a level
   someone could sketch from your description alone.
10. Is the problem continuous, mixed-integer, dynamic/DAE-constrained, or some
    combination? Does it require a specific solver class (NLP, MINLP, dynamic
    optimization)?
11. What solver(s) will you use (e.g. IPOPT, BARON, Gurobi, CONOPT) and through
    what modeling layer (Pyomo, GAMS, JuMP)? Note this now so the methodology
    section's solver description is decided in advance, not reconstructed from
    memory at write-time.
12. Does the work involve a surrogate model or physics-informed neural network
    (PINN)? If so, what are its loss terms (data loss, physics/residual loss,
    boundary/initial condition loss) and how are they weighted or scheduled?
13. What is the physical system being modeled — a membrane network, a metal
    recovery circuit, a wastewater treatment train, a reactor network, a
    superstructure of process units? Sketch its topology in words.
14. What assumptions or simplifications does the model make, and which of
    them, if challenged, would meaningfully change the results?
15. What is the computational cost of the approach (problem size, solve time,
    hardware), and is that cost itself part of the story (e.g. a speedup
    claim) or incidental?

## Phase 4 — Evaluation & Case Study Design

16. What is the case study or dataset used to demonstrate the method? Is it a
    literature benchmark, plant data, synthetic data, or a new instance you
    built for this paper?
17. What baseline(s) or comparison method(s) will the results be measured
    against? Are they existing published methods, a simpler formulation, or a
    "no optimization" reference case?
18. What metrics decide success (cost, energy, recovery rate, optimality gap,
    solve time, constraint violation, prediction error)? Are these the metrics
    the target community actually expects, or ones you're introducing?
19. What negative, partial, or unexpected results do you already know about
    (infeasibilities, solver time-outs, cases where the method underperforms
    the baseline)? Decide now that these will be reported, not omitted.
20. What sensitivity or robustness checks (parameter sweeps, multiple problem
    instances, different initial conditions) will back the results beyond a
    single point estimate?

## Phase 5 — Positioning vs. Related Work

21. What are the 3-5 closest prior works, and what specifically does each one
    do that your paper does not (or vice versa)? Avoid strawmanning — describe
    competing methods as their authors would recognize them.
22. Is your contribution a new formulation, a new solution method for an
    existing formulation, a new application of an existing method, or a new
    finding from applying an existing method to new data?
23. What would a critical reviewer's strongest objection be, and how does the
    paper preempt or address it?

## Phase 6 — Logistics

24. What is the target venue (AIChE Journal, Computers & Chemical Engineering,
    ESCAPE, FOPAM, an AIChE conference proceeding, a thesis chapter), and what
    are its page/word limits and formatting requirements?
25. What is the submission deadline, and does that constrain scope (e.g. cut a
    planned case study, defer a proof to future work)?
26. Who are the co-authors, and does anyone have a required section, a
    required citation, or a required framing (e.g. tying back to a funded
    DOE project's stated objectives)?
27. Is this paper reusing or extending content from a prior conference paper,
    thesis proposal, or report? If so, what needs to be cited or
    differentiated to avoid self-plagiarism concerns?

## Output

Once you've worked through these, write the answers into `project_context.md`
in whatever structure fits the paper — a running list under each phase heading
is usually enough. Treat it as a decisions log, not a polished document: it
only needs to be legible to you and to future drafting sessions, not to a
reader of the paper itself.
