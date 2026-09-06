---
name: experiment-workflow
description: Disciplined workflow for designing, launching, debugging, and comparing computational experiments — optimization runs, PINN training, case studies. Use when designing an ablation/case-study set, a run is diverging or failing, or comparing results across runs/configs.
---

# Experiment Workflow

This skill covers three related but distinct moments in computational research work:
designing a set of experiments before you run anything, debugging a run that is
failing or diverging while it runs (or after it dies), and comparing results once
multiple runs exist. Treat them as separate modes — do not let the instinct to
"just rerun it" substitute for actually diagnosing what happened.

## A. Designing an experiment / ablation set

The starting point is always a claim, not a method. Before touching a solver or a
training script, write down the one-sentence claim the experiment set is meant to
support (e.g., "the physics-informed loss term improves extrapolation accuracy
outside the training pressure range" or "the decomposition scheme scales better
than monolithic NLP solves as the number of membrane stages grows"). Then work
backward from that claim to the minimal set of runs that could **falsify** it, not
just the set that would look good if it confirms it.

Concretely:

- **Identify the axis of variation that would break the claim if you're wrong.**
  For a PINN claim about a physics-loss weight, that means sweeping the weight
  across several orders of magnitude, including values where you expect the model
  to fail — not just the value you already suspect works.
- **Include the null/ablation case.** If the claim is "component X helps," you need
  a run with X removed, at matched settings, not just a run with X included compared
  against an unrelated baseline from a different paper.
- **Vary problem size/difficulty, not just the proposed method.** For optimization
  claims (e.g., a decomposition or reformulation), test across a range of problem
  sizes or instance difficulty (number of stages, degree of nonconvexity, number of
  binary variables) so a scaling claim isn't drawn from a single instance.
  Compare against at least one credible baseline solver/method run under the
  same instance, not a baseline number pulled from another paper's different
  problem setup.
- **State in advance what result would count against the claim.** If you can't
  articulate what a "the claim is false" result would look like, the experiment
  set is not yet falsifiable and needs another axis.
- **Avoid the confirmation trap.** A design that only sweeps settings you already
  expect to succeed, or that omits the one baseline most likely to beat your
  method, is not a real test — flag this explicitly if you notice yourself doing
  it, and add the uncomfortable comparison back in.

Output of this stage should be a short table: case ID, what varies, what's held
fixed, what result would support the claim, what result would falsify it.

## B. Debugging a diverging or failing run

This is an evidence-first process. The order below is deliberate — do not
hypothesize about a code bug before you have actually looked at the run's own
output.

1. **Read the actual artifact first.** Pull up the solver log, the loss curve, the
   infeasibility/IIS report, or the termination status before forming any theory.
   For Pyomo/GAMS-style solves, check the solver's termination condition string
   directly (e.g., `optimal`, `infeasible`, `maxIterations`, `maxTimeLimit`,
   `unbounded`) rather than inferring it from a wrapper script's return code.
   For PINN/NN training, plot or print the actual per-epoch loss components
   (data loss, physics/PDE residual loss, boundary loss) separately — an
   aggregate loss going up can hide one term collapsing while another explodes.
2. **Diff against the last known-good config before assuming a code change broke
   it.** Most "it used to work" regressions are a config or data drift, not new
   logic. Diff the current run's solver options, tolerances, initial point,
   scaling, random seed, and input data file against the most recent run that
   is known to have converged correctly. Only look at the code diff once the
   config diff comes back clean.
3. **Classify the failure mode before proposing a fix.** These are different
   problems with different fixes and must not be conflated:
   - *Resource/limit hit*: solver stopped at a time or iteration limit while
     still making progress (check the gap trend, not just the final gap).
   - *Genuine infeasibility or unboundedness*: the model itself has no feasible
     point, or is unbounded given current bounds/objective — check the IIS
     (irreducible infeasible set) or relax bounds one at a time to localize it.
   - *Numerical scaling issue*: the solver reports success but with suspiciously
     large constraint violations, or reports failure despite a well-posed model —
     check variable/constraint scaling, unit consistency, and objective
     magnitude before assuming the model formulation is wrong.
   - *Training instability (PINN/NN)*: distinguish a learning-rate/optimizer
     instability (loss oscillates or spikes) from a genuine loss-term imbalance
     (one term dominates and the others never get gradient signal) from a data
     problem (bad normalization, leaked test data, corrupted samples).
4. **Only after 1–3 propose a hypothesis**, and state it as a hypothesis with a
   specific, cheap test to confirm it — not as an action to take immediately.

### Hard warnings (from real incidents — follow these literally)

- **Never restart, kill, or resubmit a long-running job based on a single
  non-converged proxy metric** (e.g., "loss looks high at epoch 50," "gap is
  still 8% at the printed checkpoint") **without first diffing the run's config
  against the last known-good reference config.** Long optimization/training
  jobs can look "wrong" mid-run and still be on track; killing early destroys
  the only evidence you have.
- **Never delete or overwrite a result file, log, or checkpoint without
  confirming the exact path first** — read the path back from the actual job
  output, config, or directory listing. Do not guess a path from memory or from
  what it "should" be named. An `rm`/overwrite issued against a guessed path is
  the single most common way to destroy irreplaceable run output.
- When in doubt about whether a run is salvageable, copy or archive its current
  state before touching it, then investigate.

## C. Comparing runs

Comparisons are only valid at matched conditions. Before reporting a "win," verify:

- **Same problem instance** — same data file, same case study, same network/
  process topology, not a superficially similar one.
- **Same budget** — same wall-clock time limit, same iteration/epoch count, same
  number of solver restarts/multistarts. A method that "wins" only because it was
  given more compute is not a fair comparison unless the claim is explicitly about
  compute efficiency (in which case report both time and quality).
- **Same solver tolerance/termination criteria** — an optimality gap of 1% is not
  comparable to one reported at 5% tolerance; a converged run is not comparable to
  one that hit a time limit.
- **Never compare a converged run against a non-converged run and report the
  gap as if it were a real performance difference.** Report the termination
  status of both runs alongside every reported number. If one run did not
  converge, say so explicitly rather than letting the number stand alone.
- When comparing across seeds or stochastic training runs, report variability
  (multiple seeds, a range or std) rather than a single best-of run, unless the
  claim is specifically about best-case behavior.

Output of a comparison should always carry, next to each number: the instance,
the budget, the termination status, and (for stochastic methods) the number of
seeds/replicates behind it.
