# Compression Patterns

Concrete operations for cutting toward a page or word budget. Compression
should restructure, not delete — the goal is the same content in less space,
not less content. Apply `gate_mechanical.md` again after compressing; cutting
sentences is a common source of new inconsistencies (an orphaned symbol whose
only definition was in the sentence you just removed, a dangling
cross-reference).

## 1. Collapse enumerated lists into prose

Bulleted lists of short, parallel items read as padding when the items don't
need independent visual weight.

Before:
> The formulation includes the following constraints:
> - Mass balance around each membrane module
> - Pressure drop across each stage
> - Recovery rate lower bound
> - Maximum allowable feed pressure

After:
> The formulation enforces mass balance around each membrane module, a
> pressure-drop relation across each stage, a lower bound on recovery rate, and
> an upper bound on feed pressure.

Keep the list form only when items need to be independently referenced later
("constraint (iii) is relaxed in Section 4") or when parallel structure itself
carries meaning (e.g. an enumerated set of design alternatives).

## 2. Cut throat-clearing openers

Sentences that announce what's about to be said, rather than saying it, are
pure overhead.

Before:
> It is important to note that the choice of solver tolerance has a
> significant effect on reported optimality gaps.

After:
> Solver tolerance significantly affects reported optimality gaps.

## 3. Merge a result and its restated interpretation

A common pattern in draft prose is stating a number, then restating the same
number in words as if it were a separate observation.

Before:
> The optimized network achieved a 14% reduction in specific energy
> consumption relative to the baseline. This represents a substantial
> improvement in energy efficiency compared to the baseline configuration.

After:
> The optimized network reduced specific energy consumption by 14% relative to
> the baseline.

## 4. Replace derivation walk-throughs with an appendix pointer

A step-by-step algebraic derivation in the main text is rarely what a reader
needs to follow the paper's argument; the result and its role in the
formulation are what matter in-line.

Before:
> Starting from the mass balance in Eq. (3) and substituting the equilibrium
> relation in Eq. (4), then applying the steady-state assumption, we obtain
> after simplification...

After:
> Combining the mass balance (Eq. 3) with the equilibrium relation (Eq. 4)
> under steady-state operation yields Eq. (5) (full derivation in Appendix A).

## 5. Tighten table and figure captions to their single message

A caption that repeats the axis labels or restates the whole methodology adds
length without adding information; a caption should say what the reader is
meant to take away.

Before:
> Figure 3: Plot showing the trade-off between total cost and energy
> consumption for the optimized network, evaluated across a range of design
> parameters, generated using the case study data described in Section 4.

After:
> Figure 3: Cost and energy consumption trade off directly; the optimizer
> favors the low-energy region only when energy price exceeds $0.08/kWh.

## 6. Drop repeated definitions of standard terms after first use

Once a widely used tool or method is introduced (Pyomo, IPOPT, a standard
PINN loss structure), later mentions don't need to re-explain it.

Before:
> We implement the formulation in Pyomo, a Python-based algebraic modeling
> language for optimization, and solve it with IPOPT, an interior-point solver
> for large-scale nonlinear optimization... [Section 5] ...The case study
> model, again implemented in Pyomo (a Python-based algebraic modeling
> language), is solved using IPOPT (an interior-point NLP solver)...

After:
> [Section 3] We implement the formulation in Pyomo and solve it with IPOPT.
> [Section 5] The case study model is solved with the same Pyomo/IPOPT setup
> described in Section 3.

## 7. Fold a short qualifying sentence into the sentence it qualifies

Separate sentences that only exist to add a caveat to the previous sentence
can usually be absorbed as a clause.

Before:
> The method converges within 20 iterations on average. This was observed
> only for the well-scaled problem instances, however.

After:
> The method converges within 20 iterations on average for well-scaled problem
> instances.
