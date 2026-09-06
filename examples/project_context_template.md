# project_context.md (example)

> This is an EXAMPLE of the artifact produced by the `paper-writing` skill's
> brainstorming stage. It shows the expected shape and level of detail — copy
> the structure, not the content, when starting a real paper.

## Working title

Physics-Informed Neural Surrogates for Dynamic Optimization of Membrane
Networks in Metal Recovery from Wastewater

## Target venue

Computers & Chemical Engineering (primary target); AIChE Annual Meeting
proceedings as a fallback/companion conference presentation.

## Core claim

A physics-informed neural network (PINN) surrogate trained on the governing
DAE system of a multi-stage membrane separation network can replace repeated
full DAE integration inside a dynamic optimization loop, cutting wall-clock
optimization time by at least an order of magnitude relative to direct
collocation with negligible loss of recovered-metal yield accuracy (within 2%
of the full-model optimum), across a range of feed compositions and membrane
fouling states not seen during PINN training.

## Contributions

1. A PINN architecture and training procedure that embeds the DAE residual
   (species balances, transmembrane flux equations, fouling dynamics) as a
   physics loss term, tuned specifically for the stiff, multi-timescale
   dynamics of staged membrane separation.
2. A dynamic optimization formulation that substitutes the PINN surrogate for
   the DAE constraints inside a nonlinear program, with an explicit accuracy
   vs. speed comparison against direct collocation (Pyomo + IPOPT).
3. A case study on metal recovery (copper) from a synthetic industrial
   wastewater stream, including sensitivity to feed composition and membrane
   fouling state as out-of-distribution generalization tests.
4. An open-source implementation and benchmark dataset (DAE trajectories used
   for PINN training/validation) enabling reproducibility.

## Related work landscape (summary)

- Classical dynamic optimization of membrane processes relies on direct
  collocation or shooting methods against full DAE models — accurate but
  computationally expensive for repeated online/what-if optimization.
- PINNs have been applied to surrogate modeling of PDE/DAE systems in other
  process domains (reactor networks, distillation), but published work
  specific to multi-stage membrane separation with fouling dynamics is sparse.
- Existing membrane-process ML surrogates in the literature are largely
  data-driven only (no physics loss term) and have not been benchmarked
  against direct collocation on solve-time and accuracy simultaneously.
- **Gap this paper fills**: no existing study benchmarks a physics-informed
  surrogate against full DAE-based dynamic optimization specifically for
  staged membrane metal-recovery systems, with explicit out-of-distribution
  generalization testing across feed composition and fouling state.

## Case study description

Synthetic industrial wastewater feed (Cu²⁺ concentration 50–500 ppm) processed
through a 3-stage nanofiltration/reverse-osmosis membrane cascade. Dynamic
optimization determines time-varying transmembrane pressure and stage
bypass/recycle ratios to maximize recovered copper mass over a 24-hour
operating horizon subject to flux decline from fouling. Baseline: direct
collocation solved in Pyomo with IPOPT. Proposed: PINN surrogate substituted
for the DAE constraint block, solved with the same NLP solver.

## Key figures/tables planned

- **Figure 1**: Process flow diagram of the 3-stage membrane cascade with
  labeled decision variables and DAE state variables.
- **Figure 2**: PINN architecture diagram (inputs, physics-loss residual
  construction, outputs).
- **Figure 3**: Training/validation loss curves (data loss vs. physics loss,
  separately) over training epochs.
- **Figure 4**: Optimized trajectories (pressure, recovery, flux decline) —
  PINN-surrogate optimization vs. direct-collocation baseline, overlaid.
- **Table 1**: Solve time and optimality gap comparison across a matrix of
  feed compositions, at matched solver tolerance and time budget.
- **Table 2**: Out-of-distribution generalization test — recovered yield
  accuracy at feed compositions and fouling states outside the PINN training
  range.

## Page budget

Target ~28 pages double-spaced (Computers & Chemical Engineering typical
length for a full research article), 6 main figures, 3 tables, plus
supplementary material for full PINN hyperparameter tables and additional
sensitivity runs.

## Coauthors

Harshit Verma (PhD candidate, corresponding author, method development,
implementation, writing); PI/advisor (project supervision, funding, writing —
review and editing); collaborating experimentalist (wastewater feed
characterization data, if used for model validation).
