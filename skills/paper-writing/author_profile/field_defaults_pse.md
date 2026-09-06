# Field Defaults — Process Systems Engineering

This file is a living reference of this author's default conventions for the
PSE/ChemE optimization domain. It is meant to be edited: when you settle a new
convention, adopt a house style for a recurring venue, or find one of these
defaults doesn't fit a particular paper, update this file rather than treating
it as fixed policy. Every entry below is a starting default, not a rule
imposed on the user by the skill.

## Notation for optimization problems

- Decision variables: lowercase, subscripted by index set membership, e.g.
  \(x_{i}\) for a flow, \(y_{u}\) for a binary unit-selection variable.
  Reserve uppercase for parameters and sets (\(F\) for a fixed feed flow,
  \(\mathcal{I}\) for an index set) so a reader can distinguish "things the
  solver picks" from "things that are given" on sight.
- State the full problem once, near the top of the formulation section, in
  standard form:
  \[
  \min_{x} \; f(x) \quad \text{s.t.} \quad g(x) \le 0, \; h(x) = 0, \; x \in
  \mathcal{X}
  \]
  and then introduce each term. Don't scatter the objective and constraints
  across several paragraphs without ever showing the assembled problem.
- Every symbol used in an equation appears in a symbol table (or a nomenclature
  section) with its units. Build the table from the equations, not from
  memory, and re-check it against the equations at the integration stage (see
  `skills/paper-writing/SKILL.md`, Stage 4).
- State the problem class explicitly (LP, NLP, MILP, MINLP, dynamic
  optimization) the first time the formulation is introduced — this tells the
  reader what solver classes are even applicable before you name the one you
  used.

## DAE-constrained formulations

- State the DAE system in explicit index (or semi-explicit) form before
  describing the discretization: differential equations, algebraic equations,
  and boundary/initial conditions as separate, labeled equation blocks.
- Name the discretization method explicitly (orthogonal collocation on finite
  elements, backward Euler, a specific Runge-Kutta scheme) and the resulting
  transcribed NLP/MINLP size (number of collocation points, finite elements,
  resulting variable/constraint count) — this is often the actual driver of
  solve time and should be reported next to the solver configuration.
- Distinguish differential variables, algebraic variables, and control/decision
  variables notationally (e.g. \(z(t)\), \(y(t)\), \(u(t)\)) and hold that
  distinction consistently through the discretized formulation.

## PINN architecture and loss terms

- Describe the network architecture (layers, width, activation) and the
  physical domain it's trained over (spatial/temporal range, boundary
  geometry) before describing the loss.
- Name each loss term consistently throughout the paper and use the same
  symbol for it in every equation and every mention in prose:
  - **Data loss** (\(\mathcal{L}_{\text{data}}\)) — mismatch against observed
    or simulated data at sampled points.
  - **Physics/residual loss** (\(\mathcal{L}_{\text{phys}}\)) — the PDE/ODE
    residual evaluated at collocation points.
  - **Boundary/initial condition loss** (\(\mathcal{L}_{\text{bc}}\) /
    \(\mathcal{L}_{\text{ic}}\)) — mismatch against boundary or initial
    conditions.
  - State the total loss as an explicit weighted sum (\(\mathcal{L} =
    \lambda_{\text{data}} \mathcal{L}_{\text{data}} + \lambda_{\text{phys}}
    \mathcal{L}_{\text{phys}} + \dots\)) and report how the weights were chosen
    or scheduled (fixed, annealed, adaptively balanced) — this is routinely the
    detail a reader needs to reproduce your results and the detail most often
    left vague.
- Report the collocation point sampling scheme (random, grid, adaptive/
  residual-based refinement) and count, since this affects both training cost
  and reported accuracy.

## Reporting solver configuration reproducibly

Report, in the same place (methodology or case study setup, not scattered):

- Solver name and version (e.g. IPOPT 3.14.13, Gurobi 11.0, BARON 24.5).
- Modeling layer and version (Pyomo 6.7, GAMS 45).
- Key tolerances (feasibility, optimality, integer gap) and any deviation from
  solver defaults.
- Time limit imposed, and what happened at that limit (converged before it,
  hit it with a reported gap, hit it infeasible).
- Hardware (CPU model, core count, RAM) and whether the solve was single- or
  multi-threaded — required for any wall-clock comparison to be meaningful.
- Number of instances solved, and how many converged to the target tolerance
  versus timed out or were infeasible.

## Process flow diagrams and superstructures

- Every process flow diagram/superstructure figure needs a caption stating
  what varies across alternatives (which units are optional, which streams are
  candidate connections) — a superstructure figure without this is just a
  picture of a flowsheet, not a statement of the design space.
- Label streams with the same variable names used in the formulation (a stream
  labeled \(F_3\) in the figure should correspond to exactly \(F_3\) in the
  equations, not require the reader to infer the mapping).
- Distinguish, visually and in the caption, units/streams that are fixed in
  every solution from those that are subject to selection (e.g. binary
  existence variables) in the optimization.

## Target venues — page limits and quirks

These change over time; verify against the current author guidelines before
finalizing a page budget, but use these as working defaults:

- **AIChE Journal** — no strict page limit but reviewers expect a focused,
  well-scoped contribution; typically formatted in Wiley's double-column
  house style at final typesetting. Emphasizes rigor and generality of the
  contribution over incremental case studies.
- **Computers & Chemical Engineering (Elsevier)** — no hard page cap but
  submissions are expected to be as concise as the contribution allows;
  reviewers penalize padded derivations. Uses Elsevier's standard single- or
  double-column format depending on submission stage.
- **ESCAPE proceedings** — typically a hard limit around 6 pages including
  references, in the Computer-Aided Chemical Engineering (CACE) series
  template. This is the tightest venue in this list; plan the page budget
  allocation (Stage 2 of the paper-writing pipeline) with compression in mind
  from the start, not as an afterthought.
- **FOPAM proceedings** — similarly page-limited (verify the current call for
  the exact cap, historically in a similar 6-10 page range), and typically
  expects a clear connection to foundational/methodological framing rather
  than a narrow case study alone.
