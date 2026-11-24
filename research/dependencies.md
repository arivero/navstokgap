# Argument dependencies

[STATE](STATE.md) owns priorities; the [catalog](../notes/index.md) owns coverage.
Arrows below indicate mathematical input or reading order as specified, not an
implication between physical premises. Former names resolve to canonical notes.

Multiscale control connects the repository's three settings:
[gauge construction and spectral transfer](../notes/mass-gap-conditional-theorem.md),
[tangent-groupoid and refinement limits](../notes/groupoid-quantum-newton-states.md)
and [fluid scaling and concentration](../notes/comparison-and-bridges.md).
Each asks which estimates survive refinement; their states, clocks, regulators
and target operators require separate identifications.

| Question | Argument path | Dependency that remains explicit |
| --- | --- | --- |
| Uniqueness from one moving orbit | [Dyadic construction (D4)](../notes/balaban-ode-lesson.md#two-central-forces-with-the-same-positions-at-successive-half-times) | Outward acceleration enters the rest criterion. Allowing sign changes between nodes preserves every sampled derivative used in (D4) and changes uniqueness from rest. |
| Tangent departure at fixed launch | [Impulse-order construction](../notes/balaban-ode-lesson.md#which-orbit-the-polygons-select) → [nonnegative spherical source](../notes/balaban-ode-lesson.md#what-a-nonnegative-spherical-source-supplies) | The opposite classical limits use the same continuous inward force. The quantum part of (C7) additionally needs uniform transport on shrinking preparations. |
| Heat theorem in a fixed sector | [Quarter-period work identity](../notes/thermal-action-central-force.md#what-a-quarter-period-change-forces-on-every-newtonian-law) → [zero-angular-momentum exception](../notes/thermal-action-central-force.md#why-positive-angular-momentum-matters) | At fixed $J>0$ the work identity forces the energy marginal. A Gibbs law including an atom at rest evades the entropy exclusion at $J=0$. |
| Passivity and sharp energy | [Cyclic work at fixed integrals](../notes/self-sufficiency-contrast.md#which-stationary-trial-is-passive-at-the-same-integrals) → [classical sublevel mixture](../notes/self-sufficiency-contrast.md#a-passive-classical-countermodel-and-the-remaining-premise) | Prescribing mean energy leaves passive mixtures. The pure-shell result also requires the sharp energy. |
| Closure of a discretization | [Kick–drift counterexample and momentum grid](../notes/newton-neighbouring-motions.md#how-generally-does-a-discretization-define-a-renormalization-flow) | Blocking composes the full maps. Changing stiffness alone cannot reproduce two steps on the full state. |
| Classical initial-value construction | [Polygons and regularity](../notes/balaban-ode-lesson.md) | Stability/residual estimates; the logarithmic arrival test replaces a sufficient Lipschitz hypothesis only in its conservative family |
| Endpoint elimination | [Time blocking](../notes/balaban-newton-time-blocking.md) → [nonlinear cell](../notes/newton-nonlinear-time-cell.md) | Dirichlet contraction and normalized full conditional law; endpoint caustics differ from IVP failure |
| Quantum lift | [C1,1 certificate](../notes/lipschitz-certificate-quantum-lift.md) and [smooth construction](../notes/quantum-blocks-construct-newton.md) → [groupoid states](../notes/groupoid-quantum-newton-states.md) | Operator toolkit and supplied action; weaker and stronger regularity give different rates |
| Groupoid scaling | [Interacting kernels and normalized bridges](../notes/groupoid-quantum-newton-states.md#7-interacting-kernels-under-tangent-scaling), [well-resolving dilation](../notes/groupoid-quantum-newton-states.md#8-which-zoom-resolves-a-quantum-well), [clocked grating](../notes/groupoid-quantum-newton-states.md#9-action-calibration-with-a-clocked-grating) | Local kernel limits use specified dynamics. Absolute recoil calibration additionally uses a coherent grating, ruler, clock and inertial mass standard. |
| Cusp preparation floors | [Merger, history and continuity](../notes/newton-cusp-preparation-floor.md) → [Gaussian-sector construction](../notes/central-limit-canonical-gaussian-sector.md) → [meter/shear test](../notes/gaussian-meter-entropy-floor.md) | Different state spaces, weak/W2 closure, actual Gaussian transport, independent copying and selective instruments |
| Record geometry and bounds | [Cut energy](../notes/cut-measure-newton.md) → [mark model](../notes/mark-cost-and-statistical-floor.md); [general quantum resources](../notes/record-distance-path-length.md) | Gaussian availability and nuisance invariance differ from hybrid-state aperture and conjugate-disturbance hypotheses |
| Classical noise universality | [Composition](../notes/composition-universality.md) → [exact return bridge](../notes/telegraph-return-bridge.md) | Mass/preparation equivalence, microscopic clocks and additive force-noise law; zero remains allowed |
| Detector events | [Mechanical works](../notes/mechanical-interference-action.md) → [threshold/shared/local receivers](../notes/local-detector-coincidences.md); [CHSH](../notes/shared-readiness-chsh.md) | Conditional independence and fixed routing differ from independent settings with shared readiness |
| Complete classical apparatus | [Receiver mechanics](../notes/conservative-harmonic-receiver.md) → [autonomous readout](../notes/autonomous-finite-readout.md) → [calibration fibres](../notes/calibration-tolerance-recovery.md) | Actual hidden/controller state and calibrated access; no conversion of scalar reconstruction risks into covariance by definition |
| Force-limited information | [Reachable lenses and minimax](../notes/causal-force-information.md) | Specified force, delay, record precision and independent/shared/block budget geometry |
| Complete retained records | [Recording](../notes/sed-closure-under-recording.md) → [score-constrained action](../notes/score-constrained-ensemble.md) | Conditional terminal noise, conjugate recoil, path limits, nonlinear curvature and branch-dependent policies |
| Quantum/classical records | [Coherence countercase](../notes/zero-branch-reachability.md), [Coulomb completion](../notes/self-sufficiency-contrast.md) | Coherence, topology, singular-domain selection and fixed-interval localization remain separate |
| Gauge local step | [Series/parallel](../notes/series-parallel-gauge-refinement.md) → [compact-group characters](../notes/sun-midpoint-centre.md) and [SU2 matrix sectors](../notes/su2-midpoint-exact.md) → [order-t action](../notes/su2-midplane-order-t.md) → [retained-barrier estimates](../notes/su2-midplane-small-field.md) | Exact traces are not matrix entries; weak-strip (112)/(116) and quadratic (177) do not prove nonlinear (113), full recoupling or iteration |
| Four-dimensional running | [Gaussian coefficient](../notes/gaussian-blocking-coupling.md) → [one-step parallel matching](../notes/four-dimensional-parallel-log.md) → [generated-action composition](../notes/four-dimensional-composition.md) | Uniform subtracted cubic/quartic contractions, endpoint matching and remainder sum are open |
| Physical gauge spectrum | [Lattice and limit obligations](../notes/mass-gap-obligations-lattice.md) with [Wilson](../notes/wilson-strong-coupling-explicit.md), [Dobrushin](../notes/dobrushin-uniqueness-wilson.md) and [KS](../notes/strong-coupling-uniform-gap.md) inputs | Operators, physical units, volume/cutoff order, nontriviality and observable weight must match |
| Solved gauge models | [Matrix, classical area and singular comparisons](../notes/low-dimensional-mass-gap.md) → [3D field limit](../notes/three-dimensional-gap-one-function.md) | A classical sublevel bound is not a quantum gap; invariant sectors, nonzero modes and physical limits remain separate |
| Small-volume transfer | [Feshbach](../notes/weak-coupling-feshbach-reduction.md) → [torus valley](../notes/torus-valley-potential.md) | Renormalized H1/H2 complement/Schur control, centre sector and physical observable algebra; H3 is not ground energy or one-patch spacing |
| Gauge vacuum probabilities | [Magnetic identities, Agmon and slice transfer](../notes/ground-state-measure-transfer.md) → [action cost](../notes/large-field-action-lower-bound.md) and [operator comparison](../notes/large-field-operator-inequality.md) | An extensive global tail differs from a normalized local event and a signed Hamiltonian inequality |

The [gauge atlas](../notes/halving-atlas.md) gives the dimension/group map;
[three continuum limits](../notes/three-continuum-limits.md) retains the distinct
pion Ward identity and physical spectral criteria. The
[obstruction map](obstructions.md) identifies failed routes and countermodels
that constrain every proposed extension. Source reading and mathematical proof
status are recorded in each canonical treatment.
