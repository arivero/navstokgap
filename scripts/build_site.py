#!/usr/bin/env python3
"""Build the GitHub Pages site into docs/.

Renders every note in notes/ to docs/notes/<slug>.html with MathJax, writes
the landing page, the paper index, the claim ledger and the source index,
and rewrites cross-references so that links to files outside docs/ point at
the repository on GitHub. PDFs are linked, never copied.

Usage: python3 scripts/build_site.py   (or: make site)
       python3 scripts/build_site.py --opening-only   (or: make opening)

The opening-only mode rebuilds the visual home, detailed research map and
their CSS/JS assets from scripts/site/, retaining the other generated pages.
The diagrams are explanatory, not simulations. The mode also rebuilds the
sitemap and copies the public IndexNow ownership key, without notifying engines.
Check links with make check and inspect the opening at desktop/mobile widths,
including its keyboard-operated refinement slider and no-JavaScript fallback.
"""

import datetime
import html
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OUT_NOTES = DOCS / "notes"
OUT_SOURCES = DOCS / "sources"
REPO = "https://github.com/arivero/navstokgap"
BLOB = f"{REPO}/blob/main"
RAW = REPO.replace("github.com", "raw.githubusercontent.com") + "/main"
SITE_URL = "https://arivero.github.io/navstokgap/"

# Retired process pages route to their maintained scientific/navigation owner.
# No duplicate Markdown report or score table remains behind these URLs.
PAGE_REDIRECTS = {
    "notes/corpus-audit-2026-10-01.html": "maps/obstructions.html",
    "maps/programme-evolution.html": "maps/dependencies.html",
    "maps/site-audit.html": "research.html",
    "maps/navigation-test.html": "maps/dependencies.html",
    "maps/synthesis-opportunities.html": "maps/book-map.html",
}

# Former public note URLs remain usable after their content is consolidated.
# Values are the maintained note slug and its section anchor.
NOTE_REDIRECTS = {'abelian-misses-the-box': ('strong-coupling-uniform-gap',
                            'the-abelian-comparison-and-a-finite-volume-bound'),
 'action-floor-yang-mills-gap': ('low-dimensional-mass-gap',
                                 'conditional-orbit-area-bounds-and-state-counting'),
 'action-scale-dilation': ('action-unit-dimensional-selection',
                           'admitted-similarities-and-mechanical-dilation'),
 'action-scale-obstructions': ('action-unit-dimensional-selection',
                               'observables-and-the-admissible-class'),
 'additive-noise-marks': ('mark-cost-and-statistical-floor',
                          'quantum-probe-cost-and-body-independent-noise'),
 'agmon-global-not-local': ('ground-state-measure-transfer',
                            'an-all-path-lower-bound-and-the-global-tail'),
 'agmon-ground-state-suppression': ('ground-state-measure-transfer',
                                    'weighted-estimates-and-global-magnetic-tails'),
 'arrow-not-sling': ('planck-gap-paper', 'why-the-arrow-and-not-the-sling'),
 'block-apparatus-composition': ('causal-force-information',
                                 'shared-error-geometry-and-independently-budgeted-blocks'),
 'blocking-step-obstruction': ('blocking-criterion-monotone', 'blocking-norms-and-the-schur-issue'),
 'bound-orbit-action-observable': ('action-unit-dimensional-selection',
                                   'a-prepared-orbit-covariance-and-transport-response'),
 'bridge-crossover': ('telegraph-return-bridge', 'midpoint-crossover-observables'),
 'calibrated-canonical-ambiguity': ('calibration-tolerance-recovery',
                                    'calibration-constraints-reduce-to-receiver-rank'),
 'calibrated-displacement-ambiguity': ('calibration-tolerance-recovery',
                                       'calibration-constraints-reduce-to-receiver-rank'),
 'classical-cut-state': ('conservative-harmonic-receiver', 'what-information-survives-a-cut'),
 'classical-quantum-existence-conjecture': ('lipschitz-certificate-quantum-lift',
                                            'constructive-lifting-the-conjecture-and-its-quantifiers'),
 'classical-readout-refinement': ('autonomous-finite-readout',
                                  'impulsive-probes-and-actual-repeated-cut-refinement'),
 'clock-position-local-recovery': ('autonomous-finite-readout',
                                   'energy-assisted-local-recovery-and-its-global-obstruction'),
 'closed-orbit-force-action': ('action-unit-dimensional-selection',
                               'a-sharp-excitation-and-force-bound-for-all-closed-regular-orbits'),
 'composition-crossover-gap-checks': ('composition-universality',
                                      'observable-and-independent-composition'),
 'cone-time-refinement': ('cut-paradox-two-faces', 'exact-free-kernel-composition'),
 'confinement-scale-bands': ('mass-gap-conditional-theorem',
                             'numerical-orientation-and-its-limits'),
 'correlated-calibration-response': ('calibration-tolerance-recovery',
                                     'correlated-uncertainty-and-the-corrected-quadratic-response'),
 'cusp-history-records-continuity': ('newton-cusp-preparation-floor',
                                     'the-trajectory-state-completion'),
 'cut-point-consistency': ('quantum-blocks-construct-newton',
                           'projective-gaussian-preparation-and-raw-kinetic-action'),
 'dimension-ladder': ('halving-atlas', 'dimension-and-group-map'),
 'discrete-substrate-actors': ('ancient-cuts-provenance',
                               'modern-discrete-state-and-operator-comparisons'),
 'energy-constrained-apparatus-ambiguity': ('calibration-tolerance-recovery',
                                            'full-records-whole-shell-saturation-and-exact-energies'),
 'energy-depot-action-selection': ('necessity-unit-and-indeterminacy',
                                   'nonlinear-feedback-a-real-attractor-with-a-supplied-power-scale'),
 'final-clock-momentum-recovery': ('autonomous-finite-readout',
                                   'complete-records-replace-clock-preparation-data'),
 'finite-horizon-minimax': ('causal-force-information',
                            'two-records-complete-histories-and-all-finite-horizons'),
 'finite-precision-cut': ('causal-force-information',
                          'finite-precision-cuts-and-exact-canonical-area'),
 'fixed-coupling-calibration': ('autonomous-finite-readout',
                                'quiet-preparation-and-fixed-coupling-calibration'),
 'fixed-force-small-circles': ('action-unit-dimensional-selection',
                               'one-smooth-force-bounded-hamiltonian-has-zero-orbital-infimum'),
 'fixed-preparation-ambiguity': ('calibration-tolerance-recovery',
                                 'incomplete-records-and-preparation-width'),
 'flow-before-decimation': ('flow-conjugation-truncation', 'finite-lattice-invariances'),
 'flow-instability-large-field': ('flow-conjugation-truncation',
                                  'instability-of-the-full-background-generator'),
 'flow-jacobian-truncation-error': ('flow-conjugation-truncation',
                                    'exact-continuum-variation-and-its-gauge-convention'),
 'flowed-bound-free-field': ('finiteness-half-flowed-susceptibility',
                             'free-maxwell-susceptibility-and-derivative-calculation'),
 'full-apparatus-preparation-ambiguity': ('calibration-tolerance-recovery',
                                          'full-records-whole-shell-saturation-and-exact-energies'),
 'full-clock-phase-recovery': ('autonomous-finite-readout',
                               'complete-records-replace-clock-preparation-data'),
 'full-pointer-recovery': ('autonomous-finite-readout',
                           'complete-records-replace-clock-preparation-data'),
 'gapped-set-critical-coupling': ('mass-gap-obligations-lattice',
                                  'coupling-sets-finite-volume-and-spectral-limits'),
 'global-clock-speed-ambiguity': ('calibration-tolerance-recovery',
                                  'clock-fibres-and-local-versus-global-recovery'),
 'hamiltonian-finite-closure': ('classical-orientation-closure',
                                'no-finite-observable-enlargement-repairs-this-interaction'),
 'hamiltonian-moment-descent': ('classical-orientation-closure',
                                'a-complete-classical-interaction-fails-moment-descent'),
 'hidden-clock-ambiguity': ('calibration-tolerance-recovery',
                            'clock-fibres-and-local-versus-global-recovery'),
 'i003-double-limit-rigidity': ('cut-paradox-two-faces',
                                'internal-states-a-matrix-conjecture-and-readout-noise'),
 'indistinguishable-phase-bound': ('causal-force-information',
                                   'two-records-complete-histories-and-all-finite-horizons'),
 'intermediate-region-finite-verification': ('mass-gap-conditional-theorem',
                                             'what-a-finite-certificate-would-have-to-prove'),
 'ising-foundational-value': ('interacting-ising-gap',
                              'volume-coupling-global-mixing-and-physical-limits'),
 'ising-hermitian-transfer': ('interacting-ising-gap',
                              'the-square-root-gibbs-parent-and-its-local-terms'),
 'jacobi-kernels-distinguishability': ('action-unit-dimensional-selection',
                                       'observables-and-the-admissible-class'),
 'kogut-susskind-strong-coupling-explicit': ('strong-coupling-uniform-gap',
                                             'continuous-time-histories-and-the-corrected-overlap-criterion'),
 'large-field-entropy-count': ('large-field-action-lower-bound',
                               'a-constant-background-mode-count'),
 'lattice-truncation-uniform': ('flow-conjugation-truncation',
                                'one-lattice-step-coupling-cancellation-and-local-derivatives'),
 'magnetic-energy-identities': ('ground-state-measure-transfer',
                                'common-setting-and-magnetic-identities'),
 'mass-gap-position': ('mass-gap-obligations-lattice', 'existing-estimates-and-examined-routes'),
 'millennium-problem-definitions': ('comparison-and-bridges',
                                    'exact-targets-and-unlike-meanings-of-existence'),
 'minimax-composition': ('causal-force-information',
                         'independent-composition-and-discarded-record-labels'),
 'moment-hierarchy-upper-bounds': ('finiteness-half-flowed-susceptibility',
                                   'positive-spectral-measures-and-the-observable-channel'),
 'newton-continuity-time-scales': ('balaban-ode-lesson', 'the-conservative-arrival-criterion'),
 'newton-dimock-balaban-guide': ('groupoid-quantum-newton-states',
                                 'regulators-and-a-normalized-blocking-test'),
 'newton-mark-floor': ('mark-cost-and-statistical-floor',
                       'determinate-probes-and-the-historical-premise'),
 'newton-record-parallel-move': ('mark-cost-and-statistical-floor',
                                 'forgotten-gaussian-records-and-the-refinement-limit'),
 'ordered-beam-preparation': ('composition-universality', 'preparation-and-correlation-tests'),
 'passive-threshold-events': ('local-detector-coincidences',
                              'passive-thresholds-and-stored-readiness'),
 'physical-cut-speed': ('telegraph-return-bridge', 'mechanical-cuts-and-the-sharp-speed-benchmark'),
 'planck-gap-derivation': ('mark-cost-and-statistical-floor',
                           'geometry-and-the-independent-box-record-model'),
 'planck-gap-probabilistic': ('record-distance-path-length',
                              'single-shot-displacement-and-the-aperture-theorem'),
 'polyakov-average-gap-bound': ('lattice-gap-upper-bounds', 'spatial-polyakov-loop-trials'),
 'polygon-lift-phase': ('cut-measure-newton', 'weyl-lifting-and-polygon-phases'),
 'position-preparation-ambiguity': ('calibration-tolerance-recovery',
                                    'incomplete-records-and-preparation-width'),
 'principia-constant-force-action': ('newton-insertion-action',
                                     'the-source-geometry-and-three-different-areas'),
 'quantum-exclusion-premises': ('classical-orientation-closure',
                                'what-reconstruction-premises-add'),
 'radiation-noise-action-selection': ('necessity-unit-and-indeterminacy',
                                      'stable-regulated-radiation-balance-shape-and-free-amplitude'),
 'reachable-cut-composition': ('causal-force-information',
                               'endpoint-lens-causal-delay-and-exact-cut-composition'),
 'reasons-to-stop-as-research': ('mass-gap-openings',
                                 'correlation-inequalities-and-the-transfer-they-require'),
 'receding-centre-area-audit': ('newton-insertion-action',
                                'a-genuine-receding-centre-subtract-before-taking-the-limit'),
 'reciprocal-coupling-normalization': ('rotation-composition-universality',
                                       'reciprocal-mechanical-calibration'),
 'record-costs-disturbance': ('record-distance-path-length',
                              'general-disturbance-theorem-with-an-unknown-preparation'),
 'record-costs-recoil': ('record-distance-path-length',
                         'recoil-only-bound-for-arbitrary-probe-states'),
 'refinement-results': ('halving-atlas', 'remaining-proof-obligations'),
 'relativistic-kepler-threshold': ('action-unit-dimensional-selection',
                                   'singular-and-softened-relativistic-coulomb-cores'),
 'reversible-generator-constraints': ('classical-orientation-closure',
                                      'the-checked-first-order-generator-restriction'),
 'reversible-interaction-premise': ('classical-orientation-closure',
                                    'reversible-operational-interaction-the-source-theorem'),
 'schur-error-ultraviolet': ('weak-coupling-feshbach-reduction',
                             'a.-schur-error-and-the-ultraviolet-obstruction'),
 'sed-zeta-radiation-link': ('necessity-unit-and-indeterminacy',
                             'lorentz-invariant-spectral-form-and-conditional-planck-calibration'),
 'shared-record-budget': ('causal-force-information',
                          'shared-error-geometry-and-independently-budgeted-blocks'),
 'shared-resource-events': ('local-detector-coincidences',
                            'exclusive-shared-release-and-causal-timing'),
 'single-calibration-fibres': ('calibration-tolerance-recovery',
                               'one-uncertain-constraint-and-an-explicit-pulse-design'),
 'small-field-step-decay-and-threshold': ('small-field-step-gaussian',
                                          'hard-conditioning-and-soft-constraint-decay'),
 'spin-action-patching': ('rotation-composition-universality', 'global-spin-phases'),
 'stabilized-topology-action-scale': ('topological-sector-action-selection',
                                      'a-stabilized-three-dimensional-trial-family'),
 'static-composition-classics': ('ancient-cuts-provenance',
                                 'contacts-and-spatial-composition-across-traditions'),
 'stochastic-route-velocitas-ultima': ('composition-universality',
                                       'continuous-free-paths-and-ultimate-velocity'),
 'strong-coupling-target-box': ('strong-coupling-uniform-gap',
                                'bounded-local-perturbations-and-the-existential-target-region'),
 'strong-coupling-threshold-explicit': ('strong-coupling-uniform-gap',
                                        'time-discretized-comparison-and-its-missing-activity-bound'),
 'su3-constants': ('mass-gap-obligations-lattice', 'su3-group-factors'),
 'tangent-groupoid-trajectories': ('groupoid-quantum-newton-states',
                                   'geometric-zoom-and-kernel-composition'),
 'thermal-receiver-reliability': ('local-detector-coincidences',
                                  'thermal-retention-and-response-deadlines'),
 'thermodynamic-records-no-floor': ('necessity-unit-and-indeterminacy',
                                    'thermodynamic-information-costs-an-inequality-not-an-optimum'),
 'three-body-cut-memory': ('conservative-harmonic-receiver',
                           'a-third-body-exact-memory-and-recoverable-history'),
 'three-calibration-global-recovery': ('calibration-tolerance-recovery',
                                       'four-exact-supplied-constraints-give-a-global-inverse'),
 'two-calibration-branches': ('calibration-tolerance-recovery',
                              'calibration-constraints-reduce-to-receiver-rank'),
 'two-position-recovery': ('causal-force-information',
                           'two-records-complete-histories-and-all-finite-horizons'),
 'two-regulator-audit': ('groupoid-quantum-newton-states',
                         'regulators-and-a-normalized-blocking-test'),
 'typical-field-strength-window': ('flow-conjugation-truncation',
                                   'free-field-size-is-a-benchmark-not-a-supremum-bound'),
 'uv-halving-ir-confinement': ('halving-atlas',
                               'why-ultraviolet-refinement-bears-on-an-infrared-gap'),
 'what-would-unblock': ('mass-gap-openings', 'tools-and-source-scope')}

NOTE_FRAGMENT_REDIRECTS = {'action-unit-dimensional-selection': {'setting': ('action-unit-dimensional-selection',
                                                   'observables-and-the-admissible-class'),
                                       'strategic-consequence': ('action-unit-dimensional-selection',
                                                                 'consequence-for-state'),
                                       'the-recorded-countertests-and-bounds-under-the-two-criteria': ('action-unit-dimensional-selection',
                                                                                                       'one-smooth-force-bounded-hamiltonian-has-zero-orbital-infimum'),
                                       'the-relativistic-kepler-threshold-through-the-five-obligations': ('action-unit-dimensional-selection',
                                                                                                          'singular-and-softened-relativistic-coulomb-cores'),
                                       'theorem-a-a-universal-floor-is-a-multiple-of-an-action-product': ('action-unit-dimensional-selection',
                                                                                                          'dimensional-necessity-and-a-fixed-coulomb-unit'),
                                       'theorem-b-an-admitted-similarity-forces-floor-zero': ('action-unit-dimensional-selection',
                                                                                              'admitted-similarities-and-mechanical-dilation'),
                                       'which-classical-constants-supply-a-mass-independent-action-unit': ('action-unit-dimensional-selection',
                                                                                                           'dimensional-necessity-and-a-fixed-coulomb-unit')},
 'agmon-ground-state-suppression': {'a-lower-bound-over-all-paths-and-a-global-tail': ('ground-state-measure-transfer',
                                                                                       'an-all-path-lower-bound-and-the-global-tail'),
                                    'an-agmon-bound-for-the-kogutsusskind-ground-state-finite-volume-global-magnetic-energy-tails': ('ground-state-measure-transfer',
                                                                                                                                     'weighted-estimates-and-global-magnetic-tails'),
                                    'comparison-with-the-euclidean-weight': ('ground-state-measure-transfer',
                                                                             'exponential-comparison-and-its-global-threshold'),
                                    'consequence-for-state': ('ground-state-measure-transfer',
                                                              'consequence-for-state'),
                                    'scope-excited-states-and-the-missing-local-input': ('ground-state-measure-transfer',
                                                                                         'excited-states-and-finite-spectral-subspaces'),
                                    'setting-and-the-weighted-identity': ('ground-state-measure-transfer',
                                                                          'weighted-estimates-and-global-magnetic-tails')},
 'ancient-cuts-provenance': {'ancient-cuts-and-modern-readjustment-provenance': ('ancient-cuts-provenance',
                                                                                 'possible-divisions-cone-sections-and-the-arrow'),
                             'research-consequence': ('ancient-cuts-provenance',
                                                      'consequence-for-state'),
                             'what-the-sources-supply': ('ancient-cuts-provenance',
                                                         'possible-divisions-cone-sections-and-the-arrow'),
                             'what-we-borrowed-and-extended': ('ancient-cuts-provenance',
                                                               'refinement-elimination-and-physical-records')},
 'balaban-ode-lesson': {'local-existence-continuation-and-endpoint-caustics-are-different': ('balaban-ode-lesson',
                                                                                             'local-continuation-and-velocity-dependent-forces'),
                        'retain-an-intermediate-time-as-a-fluctuating-variable': ('balaban-newton-time-blocking',
                                                                                  'arbitrary-intermediate-times'),
                        'the-part-of-balabans-method-visible-here': ('newton-nonlinear-time-cell',
                                                                     'source-comparison-full-densities-and-locality'),
                        'what-a-nonlinear-time-block-actually-produces': ('newton-nonlinear-time-cell',
                                                                          'the-complete-one-vertex-weight')},
 'classical-orientation-closure': {'an-explicit-failure-of-hardys-subspace-requirement': ('classical-orientation-closure',
                                                                                          'what-reconstruction-premises-add'),
                                   'classical-composites-and-local-tomography': ('classical-orientation-closure',
                                                                                 'a-ball-of-local-states-and-a-minimal-composite'),
                                   'decision-and-action-scale-boundary': ('classical-orientation-closure',
                                                                          'consequence-for-state'),
                                   'one-orientation-and-its-allowed-experiments': ('classical-orientation-closure',
                                                                                   'a-ball-of-local-states-and-a-minimal-composite'),
                                   'where-purification-fails': ('classical-orientation-closure',
                                                                'what-reconstruction-premises-add')},
 'comparison-and-bridges': {'applying-the-comparison': ('comparison-and-bridges',
                                                        'consequence-for-state'),
                            'navierstokes-and-yangmills-comparison-and-bridges': ('comparison-and-bridges',
                                                                                  'exact-targets-and-unlike-meanings-of-existence')},
 'composition-universality': {'scope-source-chain-and-next-test': ('composition-universality',
                                                                   'consequence-for-state')},
 'confinement-scale-bands': {'b.-a-heuristic-meeting-scale-not-a-six-step-theorem': ('mass-gap-conditional-theorem',
                                                                                     'blocking-counts-and-an-area-law-countertest'),
                             'consequence-for-state': ('mass-gap-conditional-theorem',
                                                       'continuum-construction-spectral-weight-and-consequence-for-state'),
                             'the-confinement-scale-in-three-bands-with-published-numbers-and-the-verification-restated-gauge-invariantly': ('mass-gap-conditional-theorem',
                                                                                                                                             'numerical-orientation-and-its-limits'),
                             'three-bands-of-the-coupling': ('mass-gap-conditional-theorem',
                                                             'numerical-orientation-and-its-limits'),
                             'what-the-verification-costs-restated': ('mass-gap-conditional-theorem',
                                                                      'trial-boxes-and-the-costs-not-removed-by-symmetry'),
                             'what-this-changes': ('mass-gap-conditional-theorem',
                                                   'continuum-construction-spectral-weight-and-consequence-for-state')},
 'cut-measure-newton': {'a-floor-counts-the-cuts': ('cut-measure-newton', 'conditional-cut-counts'),
                        'b.-the-mark-mesh-from-the-path-measure-proposition-6': ('cut-measure-newton',
                                                                                 'full-path-gaussian-testing'),
                        'c.-mark-protocols-spend-exactly-the-cut-measure-proposition-7': ('cut-measure-newton',
                                                                                          'finite-grid-gaussian-mark-information'),
                        'the-rod-and-the-two-mohist-schedules': ('cut-measure-newton',
                                                                 'historical-cut-schedules'),
                        'the-weight-of-a-cut': ('cut-measure-newton',
                                                'gaussian-bridge-information')},
 'cut-paradox-two-faces': {'cone-source-trail-and-the-free-kernel-comparison': ('cut-paradox-two-faces',
                                                                                'exact-free-kernel-composition'),
                           'the-cut-paradox-in-two-signatures-sections-of-a-solid-and-instants-of-a-motion': ('cut-paradox-two-faces',
                                                                                                              'scalar-probability-kernels'),
                           'the-double-limit': ('cut-paradox-two-faces',
                                                'bounded-speed-fluctuations-and-the-double-limit'),
                           'the-euclidean-face': ('cut-paradox-two-faces',
                                                  'scalar-probability-kernels'),
                           'the-lorentzian-face': ('cut-paradox-two-faces',
                                                   'scalar-unitary-kernels'),
                           'the-matrix-boundary-and-a-specified-noisy-double-limit': ('cut-paradox-two-faces',
                                                                                      'internal-states-a-matrix-conjecture-and-readout-noise'),
                           'the-two-paradoxes-as-slicing-laws': ('ancient-cuts-provenance',
                                                                 'possible-divisions-cone-sections-and-the-arrow')},
 'finiteness-half-flowed-susceptibility': {'a.-free-ground-state': ('finiteness-half-flowed-susceptibility',
                                                                    'free-maxwell-susceptibility-and-derivative-calculation'),
                                           'b.-equal-time-flow': ('finiteness-half-flowed-susceptibility',
                                                                  'free-maxwell-susceptibility-and-derivative-calculation'),
                                           'c.-susceptibility': ('finiteness-half-flowed-susceptibility',
                                                                 'free-maxwell-susceptibility-and-derivative-calculation'),
                                           'd.-gradient-term': ('finiteness-half-flowed-susceptibility',
                                                                'free-maxwell-susceptibility-and-derivative-calculation'),
                                           'e.-the-bound-and-coupling-cancellation': ('finiteness-half-flowed-susceptibility',
                                                                                      'free-maxwell-susceptibility-and-derivative-calculation'),
                                           'f.-two-photon-sum-rule-check': ('finiteness-half-flowed-susceptibility',
                                                                            'free-maxwell-susceptibility-and-derivative-calculation'),
                                           'spectral-reading-and-two-checks': ('finiteness-half-flowed-susceptibility',
                                                                               'positive-spectral-measures-and-the-observable-channel'),
                                           'status': ('finiteness-half-flowed-susceptibility',
                                                      'consequence-for-state'),
                                           'the-continuum-bound': ('finiteness-half-flowed-susceptibility',
                                                                   'variational-bound-and-intensive-susceptibility'),
                                           'the-free-maxwell-check-and-the-coupling-correction': ('finiteness-half-flowed-susceptibility',
                                                                                                  'free-maxwell-susceptibility-and-derivative-calculation'),
                                           'what-must-be-smeared-and-the-hypothesis': ('finiteness-half-flowed-susceptibility',
                                                                                       'spatial-flow-and-the-continuum-hypothesis'),
                                           'zero-momentum-makes-the-bound-intensive': ('finiteness-half-flowed-susceptibility',
                                                                                       'zero-momentum-and-volume-cancellation')},
 'flow-conjugation-truncation': {'exact-invariances': ('flow-conjugation-truncation',
                                                       'finite-lattice-invariances'),
                                 'the-kinetic-term-and-the-free-example': ('flow-conjugation-truncation',
                                                                           'kinetic-metric-free-cancellation-and-lattice-derivatives'),
                                 'what-an-rg-step-must-add': ('flow-conjugation-truncation',
                                                              'effective-spectral-reductions')},
 'flow-jacobian-truncation-error': {'absolute-kernel-tails-not-hamiltonian-relative-errors': ('flow-conjugation-truncation',
                                                                                              'absolute-tails-and-the-missing-metric-comparison'),
                                    'action-descent-and-growing-perturbations': ('flow-conjugation-truncation',
                                                                                 'action-descent-and-growing-perturbations'),
                                    'consequence-for-state': ('flow-conjugation-truncation',
                                                              'consequence-for-state'),
                                    'free-field-size-is-a-benchmark-not-a-supremum-bound': ('flow-conjugation-truncation',
                                                                                            'free-field-size-is-a-benchmark-not-a-supremum-bound'),
                                    'instability-of-the-full-background-generator': ('flow-conjugation-truncation',
                                                                                     'instability-of-the-full-background-generator'),
                                    'the-charged-landau-mode': ('flow-conjugation-truncation',
                                                                'the-charged-landau-mode'),
                                    'the-gaussian-bound': ('flow-conjugation-truncation',
                                                           'auxiliary-gaussian-bound'),
                                    'the-linearized-flow-and-its-gauge-convention': ('flow-conjugation-truncation',
                                                                                     'exact-continuum-variation-and-its-gauge-convention'),
                                    'the-sufficient-small-field-budget-and-its-limits': ('flow-conjugation-truncation',
                                                                                         'a-sufficient-curvature-budget'),
                                    'what-action-monotonicity-controls': ('flow-conjugation-truncation',
                                                                          'action-monotonicity-and-curvature-norms')},
 'four-dimensional-composition': {'part-2-one-loop-contraction-after-common-subtraction-formal': ('four-dimensional-composition',
                                                                                                  'one-loop-contraction-after-common-subtraction-formal'),
                                  'part-3-the-uniform-iteration-requirement-conditional': ('four-dimensional-composition',
                                                                                           'uniform-iteration-requirements-conditional'),
                                  'round-10-the-first-generated-vertices-formal-unrefereed': ('four-dimensional-composition',
                                                                                              'the-first-generated-vertices-and-common-subtraction-formal')},
 'ground-state-measure-transfer': {'action-cost-at-a-block-scale-not-a-probability-theorem': ('ground-state-measure-transfer',
                                                                                              'action-cost-does-not-normalize-a-probability'),
                                   'ground-state-measure-transfer-the-slice-identity-is-exact-the-large-field-estimate-remains-open': ('ground-state-measure-transfer',
                                                                                                                                       'common-setting-and-magnetic-identities'),
                                   'the-transfer-matrix-and-the-two-limits': ('ground-state-measure-transfer',
                                                                              'slice-identities-and-the-temporal-limit'),
                                   'what-transfers-and-what-does-not': ('ground-state-measure-transfer',
                                                                        'local-probabilities-and-the-missing-normalized-comparison'),
                                   'where-this-leaves-the-route': ('ground-state-measure-transfer',
                                                                   'gaussian-benchmarks-and-kernel-tails-are-different-inputs')},
 'halving-atlas': {'b.-cuts-at-any-position-user-remarks-2026-09-2728': ('halving-atlas',
                                                                         'exact-operations-and-arbitrary-cuts'),
                   'open-cells': ('halving-atlas', 'remaining-proof-obligations'),
                   'the-atlas-by-dimension': ('halving-atlas', 'dimension-and-group-map'),
                   'the-atlas-for-12-by-group': ('halving-atlas', 'dimension-and-group-map'),
                   'the-operation': ('halving-atlas', 'exact-operations-and-arbitrary-cuts'),
                   'what-emerges-read-across-the-atlas': ('halving-atlas',
                                                          'why-ultraviolet-refinement-bears-on-an-infrared-gap')},
 'interacting-ising-gap': {'a-matching-eigenmode-and-susceptibility-c124': ('interacting-ising-gap',
                                                                            'exact-all-mode-gap'),
                           'all-size-lower-bound-by-a-written-coupling-proof': ('interacting-ising-gap',
                                                                                'exact-all-mode-gap'),
                           'evidence-and-strategic-consequence': ('interacting-ising-gap',
                                                                  'consequence-for-state'),
                           'model-law-clock-and-access': ('interacting-ising-gap',
                                                          'gibbs-law-refresh-convention-and-the-full-generator'),
                           'premises-retained-and-closing-limits': ('interacting-ising-gap',
                                                                    'volume-coupling-global-mixing-and-physical-limits')},
 'intermediate-region-finite-verification': {'b.-three-refinements-of-the-two-number-statement': ('mass-gap-conditional-theorem',
                                                                                                  'the-target-is-a-neighbourhood-of-interactions'),
                                             'consequence-for-state': ('mass-gap-conditional-theorem',
                                                                       'continuum-construction-spectral-weight-and-consequence-for-state'),
                                             'covering-an-interval-and-what-the-box-becomes': ('mass-gap-conditional-theorem',
                                                                                               'the-target-is-a-neighbourhood-of-interactions'),
                                             'the-finite-volume-criteria-and-what-they-imply': ('mass-gap-conditional-theorem',
                                                                                                'what-a-finite-certificate-would-have-to-prove'),
                                             'the-intermediate-region-as-a-finite-verification-complete-analyticity-the-transfer-matrix-and-the-two-numbers-whose-meeting-closes-the-proof': ('mass-gap-conditional-theorem',
                                                                                                                                                                                              'what-a-finite-certificate-would-have-to-prove'),
                                             'the-two-numbers': ('mass-gap-conditional-theorem',
                                                                 'the-target-is-a-neighbourhood-of-interactions'),
                                             'the-wilson-measure-as-a-spin-system': ('mass-gap-conditional-theorem',
                                                                                     'wilson-measures-and-retained-variables'),
                                             'what-this-changes-and-what-it-does-not': ('mass-gap-conditional-theorem',
                                                                                        'continuum-construction-spectral-weight-and-consequence-for-state')},
 'kogut-susskind-strong-coupling-explicit': {'consequence-for-state': ('strong-coupling-uniform-gap',
                                                                       'consequence-for-state'),
                                             'numerical-estimates-and-the-spectral-implication': ('strong-coupling-uniform-gap',
                                                                                                  'from-normalized-true-vacuum-correlations-to-a-gap'),
                                             'the-corrected-convergence-criterion': ('strong-coupling-uniform-gap',
                                                                                     'continuous-time-histories-and-the-corrected-overlap-criterion'),
                                             'the-expansion-and-the-finite-volume-result': ('strong-coupling-uniform-gap',
                                                                                            'physical-electric-loops-and-exact-finite-volume-bounds'),
                                             'what-remains-of-the-time-discretized-comparison': ('strong-coupling-uniform-gap',
                                                                                                 'time-discretized-comparison-and-its-missing-activity-bound'),
                                             'what-the-shape-counts-actually-establish': ('strong-coupling-uniform-gap',
                                                                                          'restricted-shape-counts-and-their-numerical-status')},
 'large-field-action-lower-bound': {'instability-and-the-block-constraint-are-separate-questions': ('large-field-action-lower-bound',
                                                                                                    'action-versus-model-count-the-norm-and-multiplicity-matter'),
                                    'the-bound-and-the-conditions-for-equality': ('large-field-action-lower-bound',
                                                                                  'the-bound-and-its-equality-conditions'),
                                    'the-constraint-in-the-action-variable': ('large-field-action-lower-bound',
                                                                              'continuum-action-cost-and-equality'),
                                    'what-the-ingredients-do-and-do-not-estimate': ('large-field-action-lower-bound',
                                                                                    'action-versus-model-count-the-norm-and-multiplicity-matter')},
 'large-field-operator-inequality': {'localization-the-ims-formula-on-the-configuration-manifold': ('large-field-operator-inequality',
                                                                                                    'ims-identity-and-a-conditional-lattice-coefficient'),
                                     'the-operator-inequality-the-chain-needs-and-its-cost': ('large-field-operator-inequality',
                                                                                              'the-local-energy-excess-target'),
                                     'the-sign-of-a-rare-perturbation': ('large-field-operator-inequality',
                                                                         'exact-perturbation-inequalities'),
                                     'what-the-gap-inequality-consumes': ('large-field-operator-inequality',
                                                                          'the-local-energy-excess-target'),
                                     'why-the-euclidean-framework-escapes-this': ('large-field-operator-inequality',
                                                                                  'consequence-for-state')},
 'lattice-gap-upper-bounds': {'functions-of-the-links-and-the-strong-coupling-order': ('lattice-gap-upper-bounds',
                                                                                       'link-functions-and-strong-coupling-order'),
                              'the-abelian-theory-the-gap-is-bounded-by-a-structure-factor': ('lattice-gap-upper-bounds',
                                                                                              'abelian-electric-trials-and-the-structure-factor'),
                              'the-finiteness-half-and-the-flowed-operator-target': ('lattice-gap-upper-bounds',
                                                                                     'spatial-polyakov-loop-trials'),
                              'the-inequality': ('lattice-gap-upper-bounds',
                                                 'the-feynmanbijl-inequality'),
                              'the-non-abelian-obstruction': ('lattice-gap-upper-bounds',
                                                              'semisimple-gauss-law-and-the-limits-of-the-dressing-argument')},
 'lieb-robinson-kogut-susskind': {'correlation-length-at-strong-coupling': ('lieb-robinson-kogut-susskind',
                                                                            'clustering-and-the-microscopic-range'),
                                  'the-velocity-at-weak-coupling-and-lattice-causality': ('lieb-robinson-kogut-susskind',
                                                                                          'weak-coupling-and-physical-causality'),
                                  'what-the-bound-supplies-and-what-openness-still-needs': ('lieb-robinson-kogut-susskind',
                                                                                            'gap-stability-is-a-separate-input')},
 'local-detector-coincidences': {'decision-and-the-remaining-physical-obligation': ('local-detector-coincidences',
                                                                                    'consequence-for-state'),
                                 'exact-bound-and-sharp-boundary': ('local-detector-coincidences',
                                                                    'covariance-bound-and-sharp-efficiency-cost'),
                                 'preparation-local-response-and-counted-gates': ('local-detector-coincidences',
                                                                                  'preparation-and-all-gate-probabilities'),
                                 'source-comparison-and-coverage': ('local-detector-coincidences',
                                                                    'source-evidence'),
                                 'three-explicit-ways-the-inference-can-fail': ('local-detector-coincidences',
                                                                                'how-the-independence-inference-fails')},
 'low-dimensional-mass-gap': {'correspondences-and-non-correspondences': ('low-dimensional-mass-gap',
                                                                          'consequence-for-state'),
                              'free-and-abelian-fields-have-no-gap-compact-abelian-gaps-are-supplied-scales': ('low-dimensional-mass-gap',
                                                                                                               'free-fields-compact-groups-and-the-exact-circle-theory'),
                              'strategic-consequence': ('low-dimensional-mass-gap',
                                                        'consequence-for-state'),
                              'the-commutative-no-floor-theorem-for-the-galileo-comparison': ('low-dimensional-mass-gap',
                                                                                              'consequence-for-state'),
                              'the-dictionary-and-what-it-decides-for-the-positive-action-question': ('low-dimensional-mass-gap',
                                                                                                      'consequence-for-state'),
                              'the-finite-volume-origin-and-the-uniformity-problem': ('low-dimensional-mass-gap',
                                                                                      'torus-truncation-and-the-uniformity-problem'),
                              'transmutation-without-a-gap-the-action-critical-case-in-mechanics': ('low-dimensional-mass-gap',
                                                                                                    'singular-quantum-mechanics-a-scale-is-not-a-completion-theorem'),
                              'two-dimensions-an-exactly-solvable-gap-that-is-too-large': ('low-dimensional-mass-gap',
                                                                                           'the-exact-two-dimensional-holonomy-spectrum'),
                              'two-floors-and-one-dimensional-theorem': ('action-unit-dimensional-selection',
                                                                         'dimensional-necessity-and-a-fixed-coulomb-unit'),
                              'what-the-analogy-transports-to-n02-labelled': ('low-dimensional-mass-gap',
                                                                              'consequence-for-state'),
                              'yangmills-quantum-mechanics-a-solved-gap-that-needs-two-commutators': ('low-dimensional-mass-gap',
                                                                                                      'quantum-confinement-of-bosonic-matrix-valleys')},
 'magnetic-energy-identities': {'an-exact-ground-state-sum-rule': ('ground-state-measure-transfer',
                                                                   'the-ground-state-sum-rule'),
                                'consequence-for-state': ('ground-state-measure-transfer',
                                                          'consequence-for-state'),
                                'global-comparisons-and-local-probability': ('ground-state-measure-transfer',
                                                                             'local-probabilities-and-the-missing-normalized-comparison'),
                                'pointwise-gibbs-domination-and-where-it-stops': ('ground-state-measure-transfer',
                                                                                  'exponential-comparison-and-its-global-threshold'),
                                'the-gradient-of-the-magnetic-energy': ('ground-state-measure-transfer',
                                                                        'the-gradient-estimate'),
                                'the-laplacian-of-the-magnetic-energy': ('ground-state-measure-transfer',
                                                                         'the-laplacian-identity'),
                                'the-structural-reason-stated-once': ('ground-state-measure-transfer',
                                                                      'local-probabilities-and-the-missing-normalized-comparison'),
                                'two-exact-identities-for-the-magnetic-energy-a-ground-state-sum-rule-and-why-pointwise-gibbs-domination-fails-as-agmon-does': ('ground-state-measure-transfer',
                                                                                                                                                                'common-setting-and-magnetic-identities')},
 'mark-cost-and-statistical-floor': {'gaussian-quantum-experiments-with-and-without-correlation': ('mark-cost-and-statistical-floor',
                                                                                                   'sharp-gaussian-invariant-tests-and-their-escape-routes'),
                                     'newtons-premise-is-robertsons-inequality-for-his-corpuscle': ('mark-cost-and-statistical-floor',
                                                                                                    'determinate-probes-and-the-historical-premise'),
                                     'the-single-paper-valid-for-both-audiences': ('mark-cost-and-statistical-floor',
                                                                                   'consequence-for-state'),
                                     'theorem-a-the-marks-error-and-its-recoil-are-conjugate': ('mark-cost-and-statistical-floor',
                                                                                                'quantum-probe-cost-and-body-independent-noise'),
                                     'theorem-b-the-same-proof-in-the-gaussian-statistical-model': ('mark-cost-and-statistical-floor',
                                                                                                    'sharp-gaussian-invariant-tests-and-their-escape-routes'),
                                     'what-was-actually-wrong-stated-exactly': ('mark-cost-and-statistical-floor',
                                                                                'geometry-and-the-independent-box-record-model')},
 'mass-gap-conditional-theorem': {'consequence-for-state': ('mass-gap-conditional-theorem',
                                                            'continuum-construction-spectral-weight-and-consequence-for-state'),
                                  'setting': ('mass-gap-conditional-theorem',
                                              'wilson-measures-and-retained-variables'),
                                  'the-hypotheses': ('mass-gap-conditional-theorem',
                                                     'multiscale-and-mixing-hypotheses'),
                                  'the-map-as-one-conditional-theorem-h1-and-h2-give-a-volume-uniform-lattice-gap-bound-and-continuum-existence-stays-a-separate-obligation': ('mass-gap-conditional-theorem',
                                                                                                                                                                               'wilson-measures-and-retained-variables'),
                                  'the-theorem': ('mass-gap-conditional-theorem',
                                                  'conditional-spectral-transfer'),
                                  'what-the-theorem-makes-visible': ('mass-gap-conditional-theorem',
                                                                     'continuum-construction-spectral-weight-and-consequence-for-state')},
 'mass-gap-openings': {'evidence-across-groups': ('mass-gap-openings',
                                                  'evidence-across-groups-and-lattice-actions'),
                       'the-openings': ('mass-gap-openings', 'four-scoped-mechanisms')},
 'millennium-problem-definitions': {'navierstokes-existence-and-smoothness': ('comparison-and-bridges',
                                                                              'navierstokes-admissibility-and-alternatives'),
                                    'the-two-millennium-problems': ('comparison-and-bridges',
                                                                    'exact-targets-and-unlike-meanings-of-existence'),
                                    'yangmills-quantum-existence-and-mass-gap': ('comparison-and-bridges',
                                                                                 'quantum-yangmills-existence-and-mass-gap')},
 'moment-hierarchy-upper-bounds': {'consequence-for-state': ('finiteness-half-flowed-susceptibility',
                                                             'consequence-for-state'),
                                   'free-field-check-of-the-monotonicity': ('finiteness-half-flowed-susceptibility',
                                                                            'free-maxwell-inverse-moment-checks'),
                                   'moments-of-the-flowed-correlator': ('finiteness-half-flowed-susceptibility',
                                                                        'positive-spectral-measures-and-the-observable-channel'),
                                   'the-first-improvement-and-what-it-costs': ('finiteness-half-flowed-susceptibility',
                                                                               'positive-spectral-measures-and-the-observable-channel'),
                                   'the-hierarchy': ('finiteness-half-flowed-susceptibility',
                                                     'positive-spectral-measures-and-the-observable-channel'),
                                   'why-the-upper-side-cannot-give-m0': ('finiteness-half-flowed-susceptibility',
                                                                         'inverse-moments-what-finiteness-does-and-does-not-imply')},
 'necessity-unit-and-indeterminacy': {'theorem-i-the-two-pointer-construction': ('necessity-unit-and-indeterminacy',
                                                                                 'a-prior-density-ceiling-does-not-close-under-classical-records'),
                                      'theorem-u-a-normalized-unit-from-radiation-thermodynamics': ('necessity-unit-and-indeterminacy',
                                                                                                    'a-normalized-radiation-action-unit'),
                                      'two-ingredients-and-the-bridge-between-them': ('necessity-unit-and-indeterminacy',
                                                                                      'a-normalized-radiation-action-unit'),
                                      'what-a-record-floor-principle-must-restrict': ('necessity-unit-and-indeterminacy',
                                                                                      'a-prior-density-ceiling-does-not-close-under-classical-records')},
 'newton-cusp-preparation-floor': {'a-classical-model-satisfies-all-three-premises': ('newton-cusp-preparation-floor',
                                                                                      'classical-witnesses-and-their-limits'),
                                   'a-precise-preparation-theorem': ('newton-cusp-preparation-floor',
                                                                     'reversible-instantaneous-preparations'),
                                   'a-supplied-positive-hbar-gives-a-complete-quantum-comparison': ('newton-cusp-preparation-floor',
                                                                                                    'quantum-dynamics-and-instruments-at-supplied-action')},
 'newton-insertion-action': {'close-the-inertial-and-falling-paths-with-specified-forces': ('newton-insertion-action',
                                                                                            'controlled-reunion-of-the-inertial-and-falling-arms'),
                             'research-consequence-and-next-decision': ('newton-insertion-action',
                                                                        'consequence-for-state'),
                             'the-precise-unresolved-planck-step': ('newton-insertion-action',
                                                                    'consequence-for-state'),
                             'the-same-closed-comparison-in-quantum-mechanics': ('newton-insertion-action',
                                                                                 'controlled-reunion-of-the-inertial-and-falling-arms'),
                             'which-newton-area-is-being-compared': ('newton-insertion-action',
                                                                     'the-source-geometry-and-three-different-areas')},
 'planck-gap-paper': {'the-junction-and-the-proposition-newtons-commitments-exclude': ('planck-gap-paper',
                                                                                       'the-junction-and-its-additional-physical-premises')},
 'polyakov-average-gap-bound': {'consequence-for-state': ('lattice-gap-upper-bounds',
                                                          'consequence-for-state'),
                                'infinite-volume-a-necessary-condition-for-the-mass-gap': ('lattice-gap-upper-bounds',
                                                                                           'infinite-volume-susceptibility-condition'),
                                'strong-coupling-the-bound-is-empty': ('lattice-gap-upper-bounds',
                                                                       'the-haar-strong-coupling-comparison'),
                                'the-operator-and-the-exact-bound': ('lattice-gap-upper-bounds',
                                                                     'the-averaged-holonomy-and-its-exact-bound'),
                                'weak-coupling-in-a-small-box': ('lattice-gap-upper-bounds',
                                                                 'conditional-small-volume-comparison')},
 'reasons-to-stop-as-research': {'consequence-for-state': ('mass-gap-openings',
                                                           'consequence-for-state'),
                                 'correlation-inequalities-what-would-actually-transfer': ('mass-gap-openings',
                                                                                           'correlation-inequalities-and-the-transfer-they-require'),
                                 'finite-certification-and-the-actual-interaction': ('mass-gap-openings',
                                                                                     'finite-certification-and-the-actual-interaction'),
                                 'tools-and-source-scope': ('mass-gap-openings',
                                                            'tools-and-source-scope')},
 'reciprocal-coupling-normalization': {'a-network-consistency-test': ('rotation-composition-universality',
                                                                      'connected-networks-and-the-cycle-test'),
                                       'decision-and-written-consistency-review': ('rotation-composition-universality',
                                                                                   'consequence-for-state'),
                                       'energy-exchange-and-the-remaining-action-freedom': ('rotation-composition-universality',
                                                                                            'exchange-currents-and-common-scaling'),
                                       'specify-the-response-before-choosing-masses': ('rotation-composition-universality',
                                                                                       'measured-response-and-reciprocal-completion')},
 'record-distance-path-length': {'the-bures-angle': ('record-distance-path-length',
                                                     'one-distance-lemma-and-the-exact-single-shot-constant'),
                                 'the-numbers': ('record-distance-path-length',
                                                 'consequence-for-state'),
                                 'theorem-k-the-aperture-bound-in-its-kick-form': ('record-distance-path-length',
                                                                                   'single-shot-displacement-and-the-aperture-theorem'),
                                 'theorem-m-one-accounting': ('record-distance-path-length',
                                                              'splitting-the-force-one-conditional-accounting'),
                                 'theorem-p-the-single-shot-constant-for-every-protocol': ('record-distance-path-length',
                                                                                           'one-distance-lemma-and-the-exact-single-shot-constant')},
 'refinement-composition-and-limit': {'3b-harmonic-polygons-a-finite-refinement-bound-from-a-different-norm': ('refinement-composition-and-limit',
                                                                                                               'b.-harmonic-polygons-a-finite-refinement-bound-from-a-different-norm'),
                                      'consequence-for-state-and-the-final-paper': ('refinement-composition-and-limit',
                                                                                    'consequence-for-state')},
 'rotation-composition-universality': {'comparison-with-the-two-composition-and-dimensional-results': ('rotation-composition-universality',
                                                                                                       'relation-to-fluctuation-composition-and-dimensional-selection'),
                                       'rotation-covariance-and-the-interaction-test': ('rotation-composition-universality',
                                                                                        'rotation-covariance-and-interaction-compatibility'),
                                       'the-constituent-algebra-and-what-rotation-must-mean': ('rotation-composition-universality',
                                                                                               'constituent-algebras-and-the-meaning-of-rotations'),
                                       'theorem-1-mechanical-closure-forces-a-shared-constant': ('rotation-composition-universality',
                                                                                                 'mechanical-closure-forces-a-shared-constant'),
                                       'what-happens-at-zero-and-what-spin-can-add': ('rotation-composition-universality',
                                                                                      'the-common-zero-branch-and-angular-representations')},
 'score-constrained-ensemble': {'assessment-a-representation-not-an-apparatus': ('score-constrained-ensemble',
                                                                                 'consequence-for-state')},
 'sed-closure-under-recording': {'1-the-common-field-its-damping-and-its-correlations': ('sed-closure-under-recording',
                                                                                         'the-regulated-common-bath-and-the-instrument-class'),
                                 '2-theorem-1-two-correlated-pointers-permit-arbitrarily-small-area': ('sed-closure-under-recording',
                                                                                                       'passive-retained-readings-defeat-a-prior-only-restriction'),
                                 '3-theorem-2-a-finite-duration-version-with-radiation-damping': ('sed-closure-under-recording',
                                                                                                  'passive-retained-readings-defeat-a-prior-only-restriction'),
                                 '4-a-recording-law-that-restores-closure': ('sed-closure-under-recording',
                                                                             'conditional-closure-for-complete-terminal-coordinates'),
                                 '5-constants-complementarity-and-the-newton-comparison': ('sed-closure-under-recording',
                                                                                           'conditional-closure-for-complete-terminal-coordinates'),
                                 '6-complete-records-the-continuity-and-noise-mechanisms-compared': ('sed-closure-under-recording',
                                                                                                     'complete-record-information-and-adaptive-likelihoods'),
                                 '61-continuity-must-concern-the-complete-apparatus-family': ('sed-closure-under-recording',
                                                                                              'complete-record-information-and-adaptive-likelihoods'),
                                 '62-the-noise-law-must-survive-side-observations-of-the-kick': ('sed-closure-under-recording',
                                                                                                 'monitoring-a-kick-must-include-its-physical-memory'),
                                 '63-ideas-supplied-by-the-current-lean-formalization': ('sed-closure-under-recording',
                                                                                         'complete-record-information-and-adaptive-likelihoods'),
                                 '64-mechanism-selected-and-the-next-lemma': ('sed-closure-under-recording',
                                                                              'complete-record-information-and-adaptive-likelihoods'),
                                 '7-adaptive-records-innovation-replacement-and-refinement': ('sed-closure-under-recording',
                                                                                              'complete-record-information-and-adaptive-likelihoods'),
                                 '71-an-exact-likelihood-identity-for-adaptive-recording': ('sed-closure-under-recording',
                                                                                            'complete-record-information-and-adaptive-likelihoods'),
                                 '72-a-side-record-spends-information-and-removes-innovation': ('sed-closure-under-recording',
                                                                                                'complete-record-information-and-adaptive-likelihoods'),
                                 '73-mechanical-refinement-in-the-complete-conditional-record-norm': ('sed-closure-under-recording',
                                                                                                      'complete-record-information-and-adaptive-likelihoods'),
                                 '74-next-mechanism-and-abandonment-test': ('sed-closure-under-recording',
                                                                            'complete-record-information-and-adaptive-likelihoods'),
                                 '8-hamiltonian-memory-terminal-records-and-blocking': ('sed-closure-under-recording',
                                                                                        'conditional-closure-for-complete-terminal-coordinates'),
                                 '81-a-monitor-that-disturbs-the-physical-stored-reading': ('sed-closure-under-recording',
                                                                                            'monitoring-a-kick-must-include-its-physical-memory'),
                                 '810-a-physical-adaptive-gain-controller-with-complete-record-closure': ('sed-closure-under-recording',
                                                                                                          'physical-adaptive-feedback-and-a-continuous-record'),
                                 '811-inserting-a-cell-into-a-physical-weighted-record-controller': ('sed-closure-under-recording',
                                                                                                     'physical-adaptive-feedback-and-a-continuous-record'),
                                 '812-a-continuous-bodyrecord-limit-from-finite-physical-refinements': ('sed-closure-under-recording',
                                                                                                        'physical-adaptive-feedback-and-a-continuous-record'),
                                 '813-posterior-closure-under-the-entire-limiting-record': ('sed-closure-under-recording',
                                                                                            'physical-adaptive-feedback-and-a-continuous-record'),
                                 '814-the-limiting-momentum-record-and-retained-controller-recoil': ('sed-closure-under-recording',
                                                                                                     'physical-adaptive-feedback-and-a-continuous-record'),
                                 '815-a-nonlinear-copy-isolates-the-missing-curvature-contribution': ('sed-closure-under-recording',
                                                                                                      'nonlinear-copies-defeat-the-classical-gaussian-extension'),
                                 '816-the-finite-generator-changes-conditional-momentum-not-the-record': ('sed-closure-under-recording',
                                                                                                          'the-supplied-quantum-curvature-correction-and-positivity-test'),
                                 '817-weak-nonlinear-recording-fails-under-every-subdivision': ('sed-closure-under-recording',
                                                                                                'nonlinear-copies-defeat-the-classical-gaussian-extension'),
                                 '818-the-score-correction-and-the-cost-of-an-unread-record': ('sed-closure-under-recording',
                                                                                               'the-supplied-quantum-curvature-correction-and-positivity-test'),
                                 '819-local-score-data-do-not-close-free-evolution': ('sed-closure-under-recording',
                                                                                      'local-phase-data-and-unread-energy'),
                                 '82-a-general-posterior-theorem-for-complete-terminal-coordinates': ('sed-closure-under-recording',
                                                                                                      'conditional-closure-for-complete-terminal-coordinates'),
                                 '820-positive-tails-restore-reconstruction-not-uniform-stability': ('sed-closure-under-recording',
                                                                                                     'local-phase-data-and-unread-energy'),
                                 '821-the-exact-energy-of-a-phase-bridge-and-its-cut-law': ('sed-closure-under-recording',
                                                                                            'local-phase-data-and-unread-energy'),
                                 '822-a-shared-score-sign-realizes-copying-but-fails-two-completion-tests': ('score-constrained-ensemble',
                                                                                                             'shared-score-preparations-and-canonical-records'),
                                 '823-a-stationary-switching-process-repairs-the-gaussian-marginal': ('score-constrained-ensemble',
                                                                                                      'the-gaussian-switching-specialization'),
                                 '83-what-survives-blocking-and-what-must-be-proved-across-depths': ('sed-closure-under-recording',
                                                                                                     'conditional-closure-for-complete-terminal-coordinates'),
                                 '84-two-physical-copies-at-distinct-times': ('sed-closure-under-recording',
                                                                              'physical-gaussian-composition-and-retained-relative-modes'),
                                 '85-one-effective-coarse-copy-and-the-joint-law-defect': ('sed-closure-under-recording',
                                                                                           'physical-gaussian-composition-and-retained-relative-modes'),
                                 '86-a-complete-record-information-budget-for-arbitrary-partitions': ('sed-closure-under-recording',
                                                                                                      'physical-gaussian-composition-and-retained-relative-modes'),
                                 '87-an-associative-descriptor-with-the-physical-kicks-retained': ('sed-closure-under-recording',
                                                                                                   'physical-gaussian-composition-and-retained-relative-modes'),
                                 '88-the-three-cell-relative-residue-and-the-necessary-coarse-data': ('sed-closure-under-recording',
                                                                                                      'physical-gaussian-composition-and-retained-relative-modes'),
                                 '89-a-partition-independent-limit-of-the-projected-terminal-channel': ('sed-closure-under-recording',
                                                                                                        'a-quantitative-projected-terminal-limit'),
                                 '9-consequence-for-state': ('sed-closure-under-recording',
                                                             'consequence-for-state'),
                                 'a-complete-record-information-budget-for-arbitrary-partitions': ('sed-closure-under-recording',
                                                                                                   'physical-gaussian-composition-and-retained-relative-modes'),
                                 'a-continuous-bodyrecord-limit-from-finite-physical-refinements': ('sed-closure-under-recording',
                                                                                                    'physical-adaptive-feedback-and-a-continuous-record'),
                                 'a-general-posterior-theorem-for-complete-terminal-coordinates': ('sed-closure-under-recording',
                                                                                                   'conditional-closure-for-complete-terminal-coordinates'),
                                 'a-monitor-that-disturbs-the-physical-stored-reading': ('sed-closure-under-recording',
                                                                                         'monitoring-a-kick-must-include-its-physical-memory'),
                                 'a-nonlinear-copy-isolates-the-missing-curvature-contribution': ('sed-closure-under-recording',
                                                                                                  'nonlinear-copies-defeat-the-classical-gaussian-extension'),
                                 'a-partition-independent-limit-of-the-projected-terminal-channel': ('sed-closure-under-recording',
                                                                                                     'a-quantitative-projected-terminal-limit'),
                                 'a-physical-adaptive-gain-controller-with-complete-record-closure': ('sed-closure-under-recording',
                                                                                                      'physical-adaptive-feedback-and-a-continuous-record'),
                                 'a-recording-law-that-restores-closure': ('sed-closure-under-recording',
                                                                           'conditional-closure-for-complete-terminal-coordinates'),
                                 'a-shared-score-sign-realizes-copying-but-fails-two-completion-tests': ('score-constrained-ensemble',
                                                                                                         'shared-score-preparations-and-canonical-records'),
                                 'a-side-record-spends-information-and-removes-innovation': ('sed-closure-under-recording',
                                                                                             'complete-record-information-and-adaptive-likelihoods'),
                                 'a-stationary-switching-process-repairs-the-gaussian-marginal': ('score-constrained-ensemble',
                                                                                                  'the-gaussian-switching-specialization'),
                                 'adaptive-records-innovation-replacement-and-refinement': ('sed-closure-under-recording',
                                                                                            'complete-record-information-and-adaptive-likelihoods'),
                                 'an-associative-descriptor-with-the-physical-kicks-retained': ('sed-closure-under-recording',
                                                                                                'physical-gaussian-composition-and-retained-relative-modes'),
                                 'an-exact-likelihood-identity-for-adaptive-recording': ('sed-closure-under-recording',
                                                                                         'complete-record-information-and-adaptive-likelihoods'),
                                 'complete-records-the-continuity-and-noise-mechanisms-compared': ('sed-closure-under-recording',
                                                                                                   'complete-record-information-and-adaptive-likelihoods'),
                                 'constants-complementarity-and-the-newton-comparison': ('sed-closure-under-recording',
                                                                                         'conditional-closure-for-complete-terminal-coordinates'),
                                 'continuity-must-concern-the-complete-apparatus-family': ('sed-closure-under-recording',
                                                                                           'complete-record-information-and-adaptive-likelihoods'),
                                 'hamiltonian-memory-terminal-records-and-blocking': ('sed-closure-under-recording',
                                                                                      'conditional-closure-for-complete-terminal-coordinates'),
                                 'ideas-supplied-by-the-current-lean-formalization': ('sed-closure-under-recording',
                                                                                      'complete-record-information-and-adaptive-likelihoods'),
                                 'inserting-a-cell-into-a-physical-weighted-record-controller': ('sed-closure-under-recording',
                                                                                                 'physical-adaptive-feedback-and-a-continuous-record'),
                                 'local-score-data-do-not-close-free-evolution': ('sed-closure-under-recording',
                                                                                  'local-phase-data-and-unread-energy'),
                                 'mechanical-refinement-in-the-complete-conditional-record-norm': ('sed-closure-under-recording',
                                                                                                   'complete-record-information-and-adaptive-likelihoods'),
                                 'mechanism-selected-and-the-next-lemma': ('sed-closure-under-recording',
                                                                           'complete-record-information-and-adaptive-likelihoods'),
                                 'next-mechanism-and-abandonment-test': ('sed-closure-under-recording',
                                                                         'complete-record-information-and-adaptive-likelihoods'),
                                 'one-effective-coarse-copy-and-the-joint-law-defect': ('sed-closure-under-recording',
                                                                                        'physical-gaussian-composition-and-retained-relative-modes'),
                                 'positive-tails-restore-reconstruction-not-uniform-stability': ('sed-closure-under-recording',
                                                                                                 'local-phase-data-and-unread-energy'),
                                 'posterior-closure-under-the-entire-limiting-record': ('sed-closure-under-recording',
                                                                                        'physical-adaptive-feedback-and-a-continuous-record'),
                                 'the-common-field-its-damping-and-its-correlations': ('sed-closure-under-recording',
                                                                                       'the-regulated-common-bath-and-the-instrument-class'),
                                 'the-exact-energy-of-a-phase-bridge-and-its-cut-law': ('sed-closure-under-recording',
                                                                                        'local-phase-data-and-unread-energy'),
                                 'the-finite-generator-changes-conditional-momentum-not-the-record': ('sed-closure-under-recording',
                                                                                                      'the-supplied-quantum-curvature-correction-and-positivity-test'),
                                 'the-limiting-momentum-record-and-retained-controller-recoil': ('sed-closure-under-recording',
                                                                                                 'physical-adaptive-feedback-and-a-continuous-record'),
                                 'the-noise-law-must-survive-side-observations-of-the-kick': ('sed-closure-under-recording',
                                                                                              'monitoring-a-kick-must-include-its-physical-memory'),
                                 'the-score-correction-and-the-cost-of-an-unread-record': ('sed-closure-under-recording',
                                                                                           'the-supplied-quantum-curvature-correction-and-positivity-test'),
                                 'the-three-cell-relative-residue-and-the-necessary-coarse-data': ('sed-closure-under-recording',
                                                                                                   'physical-gaussian-composition-and-retained-relative-modes'),
                                 'theorem-1-two-correlated-pointers-permit-arbitrarily-small-area': ('sed-closure-under-recording',
                                                                                                     'passive-retained-readings-defeat-a-prior-only-restriction'),
                                 'theorem-2-a-finite-duration-version-with-radiation-damping': ('sed-closure-under-recording',
                                                                                                'passive-retained-readings-defeat-a-prior-only-restriction'),
                                 'two-physical-copies-at-distinct-times': ('sed-closure-under-recording',
                                                                           'physical-gaussian-composition-and-retained-relative-modes'),
                                 'weak-nonlinear-recording-fails-under-every-subdivision': ('sed-closure-under-recording',
                                                                                            'nonlinear-copies-defeat-the-classical-gaussian-extension'),
                                 'what-survives-blocking-and-what-must-be-proved-across-depths': ('sed-closure-under-recording',
                                                                                                  'conditional-closure-for-complete-terminal-coordinates')},
 'small-field-step-decay-and-threshold': {'consequence-for-state': ('small-field-step-gaussian',
                                                                    'consequence-for-state'),
                                          'the-analytic-structure-route-set-up': ('small-field-step-gaussian',
                                                                                  'folded-symbol-and-the-unproved-analytic-strip'),
                                          'the-conclusion-for-the-weak-side': ('small-field-step-gaussian',
                                                                               'what-the-remainder-estimate-actually-says'),
                                          'the-shape-of-the-threshold': ('small-field-step-gaussian',
                                                                         'what-the-remainder-estimate-actually-says'),
                                          'what-the-literature-does-and-the-soft-constraint': ('small-field-step-gaussian',
                                                                                               'hard-conditioning-and-soft-constraint-decay')},
 'small-field-step-gaussian': {'conventions': ('small-field-step-gaussian',
                                               'conventions-and-gauge-compatible-averaging'),
                               'feynman-gauge-thirty-two-scalar-problems': ('small-field-step-gaussian',
                                                                            'exact-conditional-covariance-and-the-tube-gap'),
                               'the-averaging-and-its-intertwining-property': ('small-field-step-gaussian',
                                                                               'conventions-and-gauge-compatible-averaging'),
                               'the-block-poincaré-inequality': ('small-field-step-gaussian',
                                                                 'exact-conditional-covariance-and-the-tube-gap'),
                               'the-coarse-form-and-the-decay-problem': ('small-field-step-gaussian',
                                                                         'hard-conditioning-and-soft-constraint-decay'),
                               'what-part-2-needs-from-here': ('small-field-step-gaussian',
                                                               'what-the-remainder-estimate-actually-says')},
 'spin-action-patching': {'a-classical-action-defined-in-patches': ('rotation-composition-universality',
                                                                    'classical-patches-and-complete-dynamics'),
                          'consequence-for-the-programme': ('rotation-composition-universality',
                                                            'consequence-for-state'),
                          'source-boundary': ('rotation-composition-universality',
                                              'source-boundary-for-spin-patching'),
                          'the-added-phase-requirement': ('rotation-composition-universality',
                                                          'the-additional-phase-premise'),
                          'three-decisive-countertests': ('rotation-composition-universality',
                                                          'common-scaling-local-caps-and-coupled-spheres')},
 'static-composition-classics': {'a-static-entrance-to-the-quantum-question': ('ancient-cuts-provenance',
                                                                               'fixed-time-compatibility-and-calibration'),
                                 'before-the-arrow-can-the-parts-make-a-whole': ('ancient-cuts-provenance',
                                                                                 'contacts-and-spatial-composition-across-traditions'),
                                 'china-supplies-both-solid-dissection-and-actual-statics': ('ancient-cuts-provenance',
                                                                                             'contacts-and-spatial-composition-across-traditions'),
                                 'one-useful-map-four-different-problems': ('ancient-cuts-provenance',
                                                                            'contacts-and-spatial-composition-across-traditions'),
                                 'the-arrow-becomes-a-question-about-the-description': ('ancient-cuts-provenance',
                                                                                        'possible-divisions-cone-sections-and-the-arrow'),
                                 'the-strongest-pair-contacts-before-motion': ('ancient-cuts-provenance',
                                                                               'contacts-and-spatial-composition-across-traditions')},
 'strong-coupling-target-box': {'consequence-for-state': ('strong-coupling-uniform-gap',
                                                          'consequence-for-state'),
                                'the-existential-box-a-hypothesis-check-of-yarotskys-theorem': ('strong-coupling-uniform-gap',
                                                                                                'bounded-local-perturbations-and-the-existential-target-region'),
                                'the-formal-numbers': ('strong-coupling-uniform-gap',
                                                       'restricted-shape-counts-and-their-numerical-status'),
                                'the-perturbed-continuous-time-expansion-formal': ('strong-coupling-uniform-gap',
                                                                                   'continuous-time-histories-and-the-corrected-overlap-criterion'),
                                'what-the-box-asks-of-the-intermediate-region': ('strong-coupling-uniform-gap',
                                                                                 'exact-low-energy-reductions-and-the-physical-scale')},
 'strong-coupling-uniform-gap': {'hypothesis-check': ('strong-coupling-uniform-gap',
                                                      'hamiltonian-and-the-local-stability-theorem'),
                                 'the-hamiltonian-in-yarotskys-normalization': ('strong-coupling-uniform-gap',
                                                                                'hamiltonian-and-the-local-stability-theorem'),
                                 'what-the-theorem-does-and-does-not-give': ('strong-coupling-uniform-gap',
                                                                             'exact-low-energy-reductions-and-the-physical-scale')},
 'su2-midplane-small-field': {'assembly-of-the-kernel-estimate-claude-after-the-quota-stop': ('su2-midplane-small-field',
                                                                                              'assembly-of-the-kernel-estimate'),
                              'classical-verdict-and-consequence-for-state': ('su2-midplane-small-field',
                                                                              'classical-comparison-and-the-normalized-scope-boundary'),
                              'consequence-for-state-1': ('su2-midplane-small-field',
                                                          'consequence-for-state'),
                              'consequence-for-state-10': ('su2-midplane-small-field',
                                                           'consequence-for-state'),
                              'consequence-for-state-11': ('su2-midplane-small-field',
                                                           'consequence-for-state'),
                              'consequence-for-state-12': ('su2-midplane-small-field',
                                                           'consequence-for-state'),
                              'consequence-for-state-13': ('su2-midplane-small-field',
                                                           'consequence-for-state'),
                              'consequence-for-state-14': ('su2-midplane-small-field',
                                                           'consequence-for-state'),
                              'consequence-for-state-15': ('su2-midplane-small-field',
                                                           'consequence-for-state'),
                              'consequence-for-state-16': ('su2-midplane-small-field',
                                                           'consequence-for-state'),
                              'consequence-for-state-17': ('su2-midplane-small-field',
                                                           'consequence-for-state'),
                              'consequence-for-state-18': ('su2-midplane-small-field',
                                                           'consequence-for-state'),
                              'consequence-for-state-19': ('su2-midplane-small-field',
                                                           'consequence-for-state'),
                              'consequence-for-state-2': ('su2-midplane-small-field',
                                                          'consequence-for-state'),
                              'consequence-for-state-20': ('su2-midplane-small-field',
                                                           'consequence-for-state'),
                              'consequence-for-state-21': ('su2-midplane-small-field',
                                                           'consequence-for-state'),
                              'consequence-for-state-3': ('su2-midplane-small-field',
                                                          'consequence-for-state'),
                              'consequence-for-state-4': ('su2-midplane-small-field',
                                                          'consequence-for-state'),
                              'consequence-for-state-5': ('su2-midplane-small-field',
                                                          'consequence-for-state'),
                              'consequence-for-state-6': ('su2-midplane-small-field',
                                                          'consequence-for-state'),
                              'consequence-for-state-7': ('su2-midplane-small-field',
                                                          'consequence-for-state'),
                              'consequence-for-state-8': ('su2-midplane-small-field',
                                                          'consequence-for-state'),
                              'consequence-for-state-9': ('su2-midplane-small-field',
                                                          'consequence-for-state'),
                              'exact-gaussian-reference-gpt-6-astra-2026-09-28': ('su2-midplane-small-field',
                                                                                  'exact-gaussian-reference'),
                              'lemma-1-covariant-inverse-decay-a1-accept': ('su2-midplane-small-field',
                                                                            'lemma-1-covariant-inverse-decay'),
                              'lemma-2-heat-kernel-and-bridge-tail-a2-refine': ('su2-midplane-small-field',
                                                                                'lemma-2-heat-kernel-and-bridge-tail'),
                              'lemma-3-a-corrected-local-convexity-theorem-a3-refine': ('su2-midplane-small-field',
                                                                                        'lemma-3-local-convexity-with-its-support-assumptions'),
                              'next-step-and-consequence-for-state': ('su2-midplane-small-field',
                                                                      'short-path-classical-value-comparison'),
                              'part-3-consequence-for-state': ('su2-midplane-small-field',
                                                               'consequence-for-state'),
                              'part-b-quasi-local-response-and-the-obstruction-to-plaquette-telescoping': ('su2-midplane-small-field',
                                                                                                           'quasi-local-response-and-the-obstruction-to-plaquette-telescoping'),
                              'proposition-4-verdicts-and-the-corrected-conditional-implication': ('su2-midplane-small-field',
                                                                                                   'failure-of-the-original-normalized-comparison-and-the-surviving-implication'),
                              'round-11-a-tree-transported-flux-response': ('su2-midplane-small-field',
                                                                            'a-tree-transported-flux-response'),
                              'round-12-the-complete-classical-cubic-on-the-strip': ('su2-midplane-small-field',
                                                                                     'the-complete-classical-cubic-on-the-strip'),
                              'round-13-short-path-classical-value-comparison': ('su2-midplane-small-field',
                                                                                 'short-path-classical-value-comparison'),
                              'round-14-a-covariant-reference-and-its-flux-sectors': ('su2-midplane-small-field',
                                                                                      'a-covariant-reference-and-its-flux-sectors'),
                              'round-15-the-normalized-covariant-comparison': ('su2-midplane-small-field',
                                                                               'the-normalized-covariant-comparison'),
                              'round-16-unequal-layers-and-a-quasi-local-remainder': ('su2-midplane-small-field',
                                                                                      'unequal-layers-and-a-quasi-local-remainder'),
                              'round-17-claude-the-barrier-realization-and-local-barrier-cost': ('su2-midplane-small-field',
                                                                                                 'the-barrier-realization-and-local-barrier-cost'),
                              'round-17b-shrinking-chart-and-the-remaining-resolvent-term': ('su2-midplane-small-field',
                                                                                             'shrinking-chart-and-the-remaining-resolvent-term'),
                              'round-18-the-barrier-insertion-and-the-change-of-measure': ('su2-midplane-small-field',
                                                                                           'the-barrier-insertion-and-the-change-of-measure'),
                              'round-19-semigroup-representation-and-the-applicability-test': ('su2-midplane-small-field',
                                                                                               'semigroup-representation-and-the-applicability-test'),
                              'round-20-the-score-extensions-and-the-kernel-estimate': ('su2-midplane-small-field',
                                                                                        'the-score-extensions-and-the-kernel-estimate'),
                              'round-21-third-response-and-an-all-order-polymer-criterion': ('su2-midplane-small-field',
                                                                                             'third-response-and-an-all-order-polymer-criterion'),
                              'round-22-the-mixed-score-jets-and-the-barrier-source': ('su2-midplane-small-field',
                                                                                       'the-mixed-score-jets-and-the-barrier-source'),
                              'round-23-the-n-th-response-and-its-growth': ('su2-midplane-small-field',
                                                                            'the-n-th-response-and-its-growth'),
                              'round-24-small-field-and-large-field-polymers': ('su2-midplane-small-field',
                                                                                'small-field-and-large-field-polymers'),
                              'round-25-the-scale-choice-and-truncated-bad-set-correlations': ('su2-midplane-small-field',
                                                                                               'the-scale-choice-and-truncated-bad-set-correlations'),
                              'round-26-low-order-contact-cancellation': ('su2-midplane-small-field',
                                                                          'low-order-contact-cancellation'),
                              'round-9-cancellation-in-flux-response': ('su2-midplane-small-field',
                                                                        'cancellation-in-flux-response'),
                              'transcription-of-1215-to-su3-claude': ('su2-midplane-small-field',
                                                                      'su3-root-constants-and-the-conditional-transfer'),
                              'what-stays-open-for-the-weak-18-of-the-mid-plane-note-a5-refine': ('su2-midplane-small-field',
                                                                                                  'weak-comparison-tail-arithmetic-winding-and-size-conditions')},
 'su3-constants': {'consequence-for-state': ('mass-gap-obligations-lattice',
                                             't3-the-scaling-limit-as-one-asymptotic-statement'),
                   'group-data': ('mass-gap-obligations-lattice', 'su3-group-factors'),
                   'scope-and-consequence-for-state': ('mass-gap-obligations-lattice',
                                                       't3-the-scaling-limit-as-one-asymptotic-statement'),
                   'su3-constants-and-conditional-spectral-comparisons': ('mass-gap-obligations-lattice',
                                                                          'su3-group-factors'),
                   'the-proved-bounds-evaluated': ('mass-gap-obligations-lattice',
                                                   'su3-group-factors'),
                   'the-step-count': ('mass-gap-conditional-theorem',
                                      'blocking-counts-and-an-area-law-countertest'),
                   'two-features-specific-to-su3': ('mass-gap-obligations-lattice',
                                                    'su3-group-factors'),
                   'what-does-not-change': ('mass-gap-obligations-lattice',
                                            't3-the-scaling-limit-as-one-asymptotic-statement')},
 'sun-midpoint-centre': {'b.-fundamental-trisection-with-its-first-image-shells-round-5b-b1': ('sun-midpoint-centre',
                                                                                               'b.-fundamental-trisection-and-first-image-shells'),
                         'reductions-corollary-2-a2-accept-with-orientation-and-numbering-corrections': ('sun-midpoint-centre',
                                                                                                         'reductions-corollary-2'),
                         'su3-corollary-4-a4-accept-image-size-qualification-refined': ('sun-midpoint-centre',
                                                                                        'su3-corollary-4'),
                         'the-centre-corollary-3-a3-accept-geometric-scope-refined': ('sun-midpoint-centre',
                                                                                      'the-centre-corollary-3')},
 'thermal-receiver-reliability': {'a-receiver-with-a-specified-retention-requirement': ('local-detector-coincidences',
                                                                                        'retention-and-the-stipulated-rates'),
                                  'energy-action-and-the-limits-of-the-bound': ('local-detector-coincidences',
                                                                                'transduction-energy-and-action'),
                                  'exact-feasibility-and-the-optimal-residual-barrier': ('local-detector-coincidences',
                                                                                         'exact-feasibility-and-the-optimal-barrier'),
                                  'strategic-consequence-and-evidence-map': ('local-detector-coincidences',
                                                                             'source-evidence'),
                                  'what-becomes-of-preloading-and-a-slow-receiver': ('local-detector-coincidences',
                                                                                     'preloading-deadlines-and-the-prefactor-countermodel')},
 'three-continuum-limits': {'b.-kepler-completion-and-selection-dependent-thresholds': ('three-continuum-limits',
                                                                                        'singular-completion-is-a-separate-comparison'),
                            'work-toward-the-final-paper': ('three-continuum-limits',
                                                            'consequence-for-state')},
 'three-dimensional-gap-one-function': {'consequence-for-state': ('three-dimensional-gap-one-function',
                                                                  'construction-boundary-and-consequence-for-state'),
                                        'the-lattice-route-in-d3-and-the-strong-coupling-end': ('three-dimensional-gap-one-function',
                                                                                                'the-lattice-route-and-its-strong-coupling-end'),
                                        'the-small-x-end-from-the-constant-modes': ('three-dimensional-gap-one-function',
                                                                                    'constant-modes-an-exact-truncation-and-a-conditional-small-volume-use'),
                                        'units-and-the-one-variable-form': ('three-dimensional-gap-one-function',
                                                                            'physical-units-and-the-one-variable-form'),
                                        'what-is-in-hand-and-what-is-not': ('three-dimensional-gap-one-function',
                                                                            'construction-boundary-and-consequence-for-state')},
 'topological-sector-action-selection': {'decision-and-next-physical-construction': ('topological-sector-action-selection',
                                                                                     'the-remaining-common-normalization'),
                                         'field-action-and-admissible-sector': ('topological-sector-action-selection',
                                                                                'a-sector-energy-floor-with-actual-solutions-at-every-radius'),
                                         'source-and-review': ('topological-sector-action-selection',
                                                               'source-evidence-and-consequence-for-state'),
                                         'square-completion-and-an-explicit-shrinking-family': ('topological-sector-action-selection',
                                                                                                'a-sector-energy-floor-with-actual-solutions-at-every-radius'),
                                         'the-sector-energy-floor-is-not-a-frequency-gap': ('topological-sector-action-selection',
                                                                                            'a-sector-energy-floor-with-actual-solutions-at-every-radius'),
                                         'which-action-is-being-tested': ('topological-sector-action-selection',
                                                                          'which-action-and-which-time-are-tested')},
 'torus-valley-potential': {'saturation-and-the-centre-degenerate-minima': ('torus-valley-potential',
                                                                            'saturation-and-central-holonomies'),
                            'the-one-loop-potential-along-the-abelian-valley-of-the-torus-is-periodic-reproduces-c133s-linear-term-at-the-origin-and-saturates-at-order-1l': ('torus-valley-potential',
                                                                                                                                                                              'frequencies-in-a-constant-abelian-background')},
 'wilson-strong-coupling-explicit': {'convergence-the-kotecky--preiss-criterion-with-numbers': ('wilson-strong-coupling-explicit',
                                                                                                'convergence-the-koteckýpreiss-criterion-with-numbers')},
 'zero-branch-reachability': {'the-thesis-as-a-statement-about-limits': ('zero-branch-reachability',
                                                                         'parameter-preparation-and-topology'),
                              'what-the-thesis-is-and-what-it-needs': ('zero-branch-reachability',
                                                                       'consequence-for-state'),
                              'which-limits-of-newtons-construction-reach-the-zero-branch': ('zero-branch-reachability',
                                                                                             'consequence-for-state')}}

CSS = """
:root{--bg:#fbfaf7;--fg:#22201c;--muted:#6b6459;--rule:#e2ddd2;--accent:#7a3b12;
--card:#fff;--code:#f2efe8}
@media(prefers-color-scheme:dark){:root{--bg:#16150f;--fg:#e9e4d9;--muted:#9c948a;
--rule:#332f26;--accent:#d99a5b;--card:#1e1c15;--code:#211f18}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--fg);
font:17px/1.65 Charter,Georgia,"Iowan Old Style",serif}
.wrap{max-width:46rem;margin:0 auto;padding:0 1rem 5rem}
header.site{border-bottom:1px solid var(--rule);margin-bottom:2rem;
padding:1.6rem 0 1.1rem}
header.site a.home{color:var(--fg);text-decoration:none;font-weight:600;
letter-spacing:-.01em}
nav.site{margin-top:.5rem;font-size:.86rem;color:var(--muted)}
nav.site a{color:var(--muted);text-decoration:none;margin-right:1.1rem}
nav.site a:hover{color:var(--accent)}
h1{font-size:1.85rem;line-height:1.22;letter-spacing:-.015em;margin:.2rem 0 1rem}
h2{font-size:1.28rem;margin:2.6rem 0 .5rem;letter-spacing:-.01em}
h3{font-size:1.05rem;margin:1.8rem 0 .4rem}
a{color:var(--accent)}
p,li{overflow-wrap:break-word}
.lede{font-size:1.06rem;color:var(--muted)}
.track{border-top:1px solid var(--rule);padding-top:1.1rem;margin-top:2.4rem}
.track p.blurb{color:var(--muted);font-size:.95rem;margin:.1rem 0 1rem}
ul.notes{list-style:none;padding:0;margin:0}
ul.notes li{padding:.42rem 0;border-bottom:1px solid var(--rule)}
ul.notes li:last-child{border-bottom:0}
ul.notes a{text-decoration:none;font-weight:600}
ul.notes a:hover{text-decoration:underline}
ul.notes .pdf{float:right;font-size:.76rem;color:var(--muted);
text-decoration:none;font-weight:400;margin-left:.6rem}
ul.notes .pdf:hover{color:var(--accent)}
.hl{background:var(--card);border:1px solid var(--rule);border-radius:9px;
padding:.9rem 1.1rem;margin:.9rem 0}
.hl h3{margin:0 0 .3rem;font-size:1rem}
.hl h3 a{text-decoration:none}
.hl p{margin:0;font-size:.93rem;color:var(--muted)}
table{border-collapse:collapse;width:100%;font-size:.9rem;margin:1rem 0;
display:block;overflow-x:auto}
th,td{border-bottom:1px solid var(--rule);padding:.42rem .5rem;text-align:left;
vertical-align:top}
th{font-weight:600}
code{background:var(--code);padding:.08em .32em;border-radius:3px;
font:.87em/1.5 ui-monospace,SFMono-Regular,Menlo,monospace}
pre{background:var(--code);padding:.85rem 1rem;border-radius:7px;overflow-x:auto}
pre code{background:none;padding:0}
blockquote{margin:1rem 0;padding:.1rem 0 .1rem 1rem;
border-left:3px solid var(--rule);color:var(--muted)}
footer.site{border-top:1px solid var(--rule);margin-top:3.5rem;padding-top:1rem;
font-size:.83rem;color:var(--muted)}
footer.site p{margin:.5rem 0}
footer.site strong{color:var(--fg)}
.meta{font-size:.85rem;color:var(--muted);margin:-.5rem 0 1.5rem}
mjx-container{overflow-x:auto;overflow-y:hidden;max-width:100%}
@media(max-width:640px){body{font-size:16px}h1{font-size:1.5rem}
ul.notes .pdf{float:none;display:block;margin:.1rem 0 0}}
"""

MATHJAX = """<script>window.MathJax={tex:{inlineMath:[['$','$'],['\\\\(','\\\\)']],
displayMath:[['$$','$$'],['\\\\[','\\\\]']],tags:'none'},
options:{skipHtmlTags:['script','noscript','style','textarea','pre','code']}};</script>
<script id="MathJax-script" async
src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>"""

NAV = """<header class="site"><div class="wrap">
<a class="home" href="{root}index.html">navstokgap</a>
<nav class="site">
<a href="{root}index.html">Research map</a>
<a href="{root}archive.html">Note archive</a>
<a href="{root}tutorial.html">Tutorial</a>
<a href="{root}papers.html">Papers</a>
<a href="{root}ledger.html">Claim ledger</a>
<a href="{root}sources.html">Sources</a>
<a href="%s">Repository</a>
<a href="%s/issues">Issues</a>
</nav></div></header>""" % (REPO, REPO)

FOOT = """<footer class="site"><div class="wrap">
<p><strong>Comments, corrections and questions are welcome as repository
issues.</strong> Open one at <a href="{repo}/issues">{repo}/issues</a>, or go
straight to <a href="{repo}/issues/new">a new issue</a>. Corrections to a
quoted source, a dating or a proof are especially wanted: every note names the
premises it uses, so a disputed premise can be pointed at directly.</p>
<p>Research repository <a href="{repo}">arivero/navstokgap</a>. Pages generated
by <code>scripts/build_site.py</code>; every note is also the Markdown source
in <code>notes/</code>; selected manuscripts have a typeset PDF in
<code>out/papers/</code>. Notes are
working research, not peer-reviewed publications, and each states its own
status.</p>
</div></footer>""".replace("{repo}", REPO)


def page(title, body, root="", extra_meta="", *, navigation=NAV,
         footer=FOOT, body_class="", include_math=True):
    body_attrs = f' class="{html.escape(body_class, quote=True)}"' if body_class else ""
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>{extra_meta}
<style>{CSS}</style>
{MATHJAX if include_math else ""}
</head><body{body_attrs}>
{navigation.format(root=root)}
<main class="wrap">
{body}
</main>
{footer}
</body></html>
"""


def build_opening():
    """Render the visitor introduction and preserve the detailed research map."""
    source = ROOT / "scripts/site"
    assets = DOCS / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    for name in ("opening.css", "opening.js"):
        (assets / name).write_text((source / name).read_text(encoding="utf-8"), encoding="utf-8")
    navigation = '''<a class="skip-link" href="#introduction">Skip to introduction</a>
<header class="site"><div class="wrap">
<a class="home" href="index.html" aria-label="navstokgap home">navstokgap<span aria-hidden="true"> /</span></a>
<nav class="site" aria-label="Main navigation">
<a href="research.html">Research map</a><a href="archive.html">Notes</a>
<a href="https://github.com/arivero/navstokgap">GitHub ↗</a>
</nav></div></header>'''
    footer = '''<footer class="site"><div class="wrap">
<p>navstokgap · An open mathematical-physics research project.</p>
<p>Working notes state their assumptions and proof status.
<a href="https://github.com/arivero/navstokgap/issues">Questions and corrections welcome ↗</a>
· <a href="sitemap.xml">Site map</a></p>
</div></footer>'''
    meta = '''<meta name="description" content="A visual introduction to two open questions: whether physics requires a positive action scale, and how a Yang–Mills mass gap could survive the continuum limit.">
<meta name="theme-color" content="#f7f5ef">
<link rel="canonical" href="https://arivero.github.io/navstokgap/">
<meta property="og:type" content="website">
<meta property="og:title" content="What survives refinement? — navstokgap">
<meta property="og:description" content="Explore Newton’s action question and the Yang–Mills mass gap through interactive refinement sketches.">
<meta property="og:url" content="https://arivero.github.io/navstokgap/">
<link rel="sitemap" type="application/xml" href="sitemap.xml">
<link rel="stylesheet" href="assets/opening.css">'''
    (DOCS / "index.html").write_text(page(
        "What survives refinement? — navstokgap",
        (source / "home.html").read_text(encoding="utf-8"),
        extra_meta=meta, navigation=navigation, footer=footer,
        body_class="landing", include_math=False), encoding="utf-8")
    (DOCS / "research.html").write_text(page(
        "Detailed research map — navstokgap",
        (source / "research.html").read_text(encoding="utf-8")), encoding="utf-8")
    # Merge into the manifest so a partial build retains source/archive coverage.
    manifest = DOCS / ".site-manifest"
    generated = {line for line in manifest.read_text().splitlines()
                 if line and not line.startswith("#")} if manifest.exists() else set()
    generated.update({"docs/index.html", "docs/research.html",
                      "docs/assets/opening.css", "docs/assets/opening.js"})
    write_search_files(generated)
    manifest.write_text("# Generated by scripts/build_site.py; not retrieved sources.\n"
                        + "\n".join(sorted(generated)) + "\n", encoding="utf-8")


def write_search_files(generated):
    """Publish a crawl inventory and ownership file; no automatic submissions."""
    key = (ROOT / "scripts/site/indexnow-key.txt").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"[a-zA-Z0-9-]{8,128}", key):
        raise ValueError("Invalid public IndexNow ownership key")
    key_file = DOCS / f"{key}.txt"
    key_file.write_text(key + "\n", encoding="utf-8")
    redirects = ({f"docs/notes/{slug}.html" for slug in NOTE_REDIRECTS}
                 | {f"docs/{path}" for path in PAGE_REDIRECTS})
    paths = sorted(name.removeprefix("docs/") for name in generated
                   if name.startswith("docs/") and name.endswith(".html")
                   and name not in redirects)
    urls = [SITE_URL if name == "index.html" else SITE_URL + name for name in paths]
    # Omit lastmod rather than report a clone/build date as a content update.
    body = "\n".join("  <url><loc>" + html.escape(url) + "</loc></url>" for url in urls)
    (DOCS / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + body + "\n</urlset>\n", encoding="utf-8")
    generated.update({"docs/sitemap.xml", key_file.relative_to(ROOT).as_posix()})


def note_title(path):
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


SUP = str.maketrans("0123456789+-n", "\u2070\u00b9\u00b2\u00b3\u2074"
                    "\u2075\u2076\u2077\u2078\u2079\u207a\u207b\u207f")
SUB = str.maketrans("0123456789aeijnx", "\u2080\u2081\u2082\u2083\u2084"
                    "\u2085\u2086\u2087\u2088\u2089\u2090\u2091\u1d62"
                    "\u2c7c\u2099\u2093")
GREEK = {"hbar": "\u210f", "tau": "\u03c4", "Delta": "\u0394",
         "delta": "\u03b4", "kappa": "\u03ba", "epsilon": "\u03b5",
         "alpha": "\u03b1", "beta": "\u03b2", "gamma": "\u03b3",
         "lambda": "\u03bb", "mu": "\u03bc", "nu": "\u03bd", "pi": "\u03c0",
         "sigma": "\u03c3", "chi": "\u03c7", "phi": "\u03c6",
         "varphi": "\u03c6", "theta": "\u03b8", "Lambda": "\u039b",
         "Phi": "\u03a6", "Sigma": "\u03a3", "Omega": "\u03a9",
         "ell": "\u2113", "infty": "\u221e", "propto": "\u221d",
         "ge": " \u2265 ", "le": " \u2264 ", "neq": " \u2260 ",
         "to": " \u2192 ", "times": "\u00d7", "cdot": "\u00b7",
         "gtrsim": " \u2273 ", "in": " \u2208 ", "sim": "~", "pm": "\u00b1",
         "nabla": "\u2207", "partial": "\u2202", "sqrt": "\u221a",
         "mathbb": "", "mathcal": "", "operatorname": "", "text": "",
         "frac": "", "left": "", "right": "", "quad": " ", "qquad": " ",
         ",": " ", ";": " ", "!": "", "\\": " "}


FUNCS = {"log", "ln", "exp", "sin", "cos", "tan", "max", "min", "inf",
         "sup", "dim", "det", "tr", "lim", "arccos", "arcsin", "arctan",
         "deg", "Var", "Re", "Im"}


def _script(m, table):
    body = m.group(1) or m.group(2)
    try:
        return body.translate(table) if all(
            ord(c) in table for c in body) else body
    except Exception:
        return body


def strip_math(s):
    """Readable plain-text form of a title, for list entries and <title>."""
    s = re.sub(r"\$([^$]*)\$", lambda m: m.group(1), s)
    s = re.sub(r"\\([a-zA-Z]+|[,;!\\])",
               lambda m: GREEK.get(m.group(1),
                                   m.group(1) if m.group(1) in FUNCS else " "), s)
    s = re.sub(r"\^\{([^}]*)\}|\^(.)", lambda m: _script(m, SUP), s)
    s = re.sub(r"_\{([^}]*)\}|_(.)", lambda m: _script(m, SUB), s)
    s = s.replace("--", "\u2013").replace(">", " > ").replace("<", " < ")
    s = re.sub(r"[{}$^_]", "", s)
    s = s.replace("\u0394 E", "\u0394E")
    s = re.sub(r"\s+([,.;:)])", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


LINK = re.compile(r"\]\(([^)\s]+?)(#[^)\s]*)?\)")


def rewrite_links(md, slug_set, note_prefix=""):
    """Point note-to-note links at the built pages and everything else at GitHub.

    note_prefix is the path from the page being written to docs/notes/: empty
    for a page inside docs/notes/, "notes/" for a page at the docs/ root.
    """
    def sub(m):
        target, frag = m.group(1), m.group(2) or ""
        if target.startswith("#"):
            return "](" + re.sub(r"^#\d+-", "#", target) + ")"
        if target.startswith(("http://", "https://", "//", "mailto:")):
            return m.group(0)
        # GitHub retains a heading's initial section number; Pandoc's default
        # HTML identifier drops it. Preserve external/source fragments above.
        note_frag = re.sub(r"^#\d+-", "#", frag)
        if target.endswith((".svg", ".png")):
            path = target[3:] if target.startswith("../") else f"notes/{target}"
            return f"]({RAW}/{path})"
        if target.startswith("../"):
            rel = target[3:]
            if rel.startswith("notes/"):
                stem = Path(rel).stem
                if stem in slug_set:
                    return f"]({note_prefix}{stem}.html{note_frag})"
            return f"]({BLOB}/{rel})"
        stem = Path(target).stem
        if target.endswith(".md") and stem in slug_set:
            return f"]({note_prefix}{stem}.html{note_frag})"
        return f"]({BLOB}/notes/{target})"
    return LINK.sub(sub, md)


def pandoc(md_text):
    r = subprocess.run(
        ["pandoc", "--from=markdown+tex_math_dollars+pipe_tables",
         "--to=html5", "--mathjax"],
        input=md_text, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"pandoc failed: {r.stderr[:400]}")
    return r.stdout


class SourceAnchors(HTMLParser):
    """Read retained HTML anchors without changing archived source bytes."""

    def __init__(self, text):
        super().__init__()
        self.ids = set()
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        anchor = attrs.get("id") or (attrs.get("name") if tag == "a" else None)
        if anchor:
            self.ids.add(anchor)


def restore_source_links(body, source):
    """Route identifiers lost in a transcription to the held original HTML.

    The Markdown extraction discarded original footnote/Bekker identifiers.
    Use only anchors actually present in the checksum-registered original;
    retain valid companion anchors and leave unknown targets for the checker.
    """
    original = source.with_suffix(".html")
    if not original.is_file():
        return body
    rendered_ids = SourceAnchors(body).ids | {"top"}
    original_ids = SourceAnchors(original.read_text(encoding="utf-8")).ids

    def restore(match):
        fragment = match.group(1)
        anchor = unquote(html.unescape(fragment))
        if anchor not in rendered_ids and anchor in original_ids:
            return f'href="../classics/{original.name}#{fragment}"'
        return match.group(0)

    return re.sub(r'href="#([^\"]+)"', restore, body)


def source_link(target, fragment, source, output, companion_stems):
    """Resolve companion/index links relative to their real Markdown source."""
    local = (source.parent / unquote(target)).resolve()
    if not local.is_relative_to(ROOT):
        raise ValueError(f"Source link escapes the repository: {source}: {target}")
    rel = local.relative_to(ROOT)
    if local.parent == ROOT / "notes" and local.suffix == ".md":
        stem = local.stem
        anchor = fragment.removeprefix("#")
        if anchor in NOTE_FRAGMENT_REDIRECTS.get(stem, {}):
            stem, anchor = NOTE_FRAGMENT_REDIRECTS[stem][anchor]
        elif stem in NOTE_REDIRECTS:
            stem, anchor = NOTE_REDIRECTS[stem]
        destination = OUT_NOTES / f"{stem}.html"
        suffix = "#" + re.sub(r"^\d+-", "", anchor) if anchor else ""
        return os.path.relpath(destination, output.parent) + suffix
    if local == DOCS / "classics/README.md":
        return os.path.relpath(DOCS / "sources.html", output.parent) + fragment
    if local.parent == DOCS / "classics" and local.suffix == ".md" and local.stem in companion_stems:
        return os.path.relpath(OUT_SOURCES / f"{local.stem}.html", output.parent) + fragment
    if local.is_relative_to(DOCS) and local.suffix != ".md":
        return os.path.relpath(local, output.parent) + fragment
    return f"{BLOB}/{rel.as_posix()}{fragment}"


def last_edited_date():
    """Date of the most recent git commit (YYYY-MM-DD); today's date if git fails."""
    try:
        r = subprocess.run(["git", "log", "-1", "--format=%cs"], cwd=ROOT,
                            capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.strip()
    except Exception:
        pass
    return datetime.date.today().isoformat()


def main():
    notes = sorted(ROOT.glob("notes/*.md"))
    slugs = {p.stem for p in notes}
    titles = {p.stem: note_title(p) for p in notes}
    pdfs = {p.stem for p in ROOT.glob("out/papers/*.pdf")}
    OUT_NOTES.mkdir(parents=True, exist_ok=True)

    # 1. One page per note.
    for p in notes:
        md = p.read_text(encoding="utf-8")
        md = md.split("\n", 1)[1] if md.startswith("# ") else md
        body = pandoc(rewrite_links(md, slugs))
        fragment_map = NOTE_FRAGMENT_REDIRECTS.get(p.stem, {})
        if fragment_map:
            destinations = {}
            for old, (target, anchor) in fragment_map.items():
                # Same-page aliases work without JavaScript and keep old links at
                # the actual argument. Moved sections use the existing redirect.
                if f'id="{html.escape(old, quote=True)}"' in body:
                    continue
                alias = f'<span id="{html.escape(old, quote=True)}"></span>'
                if target == p.stem:
                    marker = re.compile(r'(<[^>]+\bid="' + re.escape(html.escape(anchor, quote=True)) + r'"[^>]*>)')
                    body, count = marker.subn(lambda m: alias + m.group(1), body, count=1)
                    if count != 1:
                        raise ValueError(f"Missing same-page fragment target: {p.stem}#{anchor}")
                else:
                    destination = f"{target}.html#{anchor}"
                    destinations[old] = destination
                    body += alias + f'<p class="meta">Moved section: <a href="{destination}">{html.escape(target)}</a>.</p>'
            if destinations:
                body += ('<script>const formerFragments=' + json.dumps(destinations)
                         + ';const formerHash=decodeURIComponent(location.hash.slice(1));'
                         + 'if(formerFragments[formerHash])location.replace(formerFragments[formerHash]);</script>')
        plain = strip_math(titles[p.stem])
        links = [f'<a href="{BLOB}/notes/{p.name}">Markdown source</a>']
        if p.stem in pdfs:
            links.append(f'<a href="{BLOB}/out/papers/{p.stem}.pdf">PDF</a>')
        head = (f"<h1>{pandoc(titles[p.stem]).strip()[3:-4]}</h1>"
                f'<p class="meta">{" &middot; ".join(links)}</p>')
        (OUT_NOTES / f"{p.stem}.html").write_text(
            page(plain, head + body, root="../"), encoding="utf-8")

    for source, fragments in NOTE_FRAGMENT_REDIRECTS.items():
        if source not in slugs and source not in NOTE_REDIRECTS:
            raise ValueError(f"Missing fragment redirect source: {source}")
        for old, (target, anchor) in fragments.items():
            target_html = (OUT_NOTES / f"{target}.html").read_text(encoding="utf-8")
            if f'id="{html.escape(anchor, quote=True)}"' not in target_html:
                raise ValueError(f"Missing fragment redirect target: {source}#{old} -> {target}#{anchor}")

    # Keep former note links navigable without retaining duplicate note sources.
    for old, (target, anchor) in NOTE_REDIRECTS.items():
        if old in slugs or target not in slugs:
            raise ValueError(f"Invalid consolidated-note redirect: {old} -> {target}")
        target_html = (OUT_NOTES / f"{target}.html").read_text(encoding="utf-8")
        if f'id="{html.escape(anchor, quote=True)}"' not in target_html:
            raise ValueError(f"Missing consolidated-note anchor: {target}#{anchor}")
        destination = f"{target}.html#{anchor}"
        meta = (f'<meta http-equiv="refresh" content="0; url={destination}">'
                f'<link rel="canonical" href="{SITE_URL}notes/{target}.html">')
        old_fragments = NOTE_FRAGMENT_REDIRECTS.get(old, {})
        if old_fragments:
            targets = {key: f"{dest}.html#{section}"
                       for key, (dest, section) in old_fragments.items()}
            meta = ('<script>const movedFragments=' + json.dumps(targets)
                    + ';const movedHash=decodeURIComponent(location.hash.slice(1));'
                    + 'if(movedFragments[movedHash])location.replace(movedFragments[movedHash]);</script>') + meta
        body = (f'<h1>Note consolidated</h1><p>This material is now part of '
                f'<a href="{destination}">{html.escape(titles[target])}</a>. '
                'The original source remains in repository history.</p>')
        (OUT_NOTES / f"{old}.html").write_text(
            page("Consolidated note — navstokgap", body, root="../", extra_meta=meta),
            encoding="utf-8")

    # 2. Curated research map; complete coverage belongs to the archive.
    build_opening()

    catalog = json.loads((ROOT / "research/note-index.json").read_text())["notes"]
    groups = {}
    for entry in catalog:
        groups.setdefault(entry["thematic_area"], []).append(entry)
    parts = ["<h1>Complete note archive</h1>",
             '<p class="lede">Every maintained scientific note appears once. '
             'Priority measures current retrieval importance, not proof quality '
             'or novelty. Source notes govern later corrections.</p>',
             '<p><a href="notes/index.html">Greppable catalog</a> · '
             '<a href="maps/dependencies.html">Dependency paths</a> · '
             '<a href="maps/obstructions.html">Obstruction map</a></p>',
             '<label for="note-search">Filter titles, summaries, keywords and status</label> '
             '<input id="note-search" type="search" style="width:100%;padding:.5rem" '
             'placeholder="e.g. covariance, moving saddle, obstruction">']
    for area, entries in sorted(groups.items()):
        parts.append(f'<section class="track"><h2>{html.escape(area)}</h2><ul class="notes">')
        for e in sorted(entries, key=lambda x: (-x["retrieval_priority"], x["path"])):
            slug = Path(e["path"]).stem
            correction = ""
            for rel in e["relations"]:
                if rel["type"] in {"is_superseded_by", "corrects", "supersedes"}:
                    target = Path(rel["target"]).stem
                    correction += (f' <a href="notes/{target}.html">'
                                   f'{html.escape(rel["type"].replace("_", " "))}: '
                                   f'{html.escape(target)}</a>.')
            pdf = (f'<a class="pdf" href="{BLOB}/out/papers/{slug}.pdf">PDF</a>'
                   if slug in pdfs else "")
            keys = html.escape("; ".join(e["keys"]))
            parts.append(f'<li data-note="{slug}" data-keys="{keys}">{pdf}'
                         f'<a href="notes/{slug}.html">{html.escape(strip_math(e["title"]))}</a>'
                         f'<p class="meta">Priority {e["retrieval_priority"]} · '
                         f'{html.escape(e["status"])} · {html.escape(e["proof_status"])}</p>'
                         f'<p>{html.escape(e["summary"])}{correction}</p>'
                         f'<p class="meta">Scope: {html.escape(e["limitations"])}</p></li>')
        parts.append('</ul></section>')
    parts.append(r"""<script>
const search = document.getElementById('note-search');
search.addEventListener('input', () => {
  const q = search.value.toLocaleLowerCase().trim().split(/\s+/).filter(Boolean);
  document.querySelectorAll('[data-note]').forEach(row => {
    const text = (row.textContent + ' ' + row.dataset.keys).toLocaleLowerCase();
    row.hidden = !q.every(word => text.includes(word));
  });
});
</script>""")
    (DOCS / "archive.html").write_text(page(
        "Complete note archive — navstokgap", "".join(parts)), encoding="utf-8")

    # Human-facing infrastructure maps; source notes are unchanged.
    out_maps = DOCS / "maps"
    out_maps.mkdir(parents=True, exist_ok=True)
    maps = ["dependencies", "book-map", "obstructions", "notation-and-scales",
            "refinement-correspondences", "pdf-audit"]
    for slug in maps:
        source = ROOT / "research" / f"{slug}.md"
        def map_link(m):
            target, frag = m.group(1), m.group(2) or ""
            if target.startswith(("http://", "https://", "//", "mailto:", "#")):
                return m.group(0)
            resolved = (source.parent / target).resolve()
            try:
                rel = resolved.relative_to(ROOT)
            except ValueError:
                return f"]({BLOB}/{target}{frag})"
            if rel.parent == Path("notes"):
                note_frag = re.sub(r"^#\d+-", "#", frag)
                return f"](../notes/{rel.stem}.html{note_frag})"
            if rel.parent == Path("research") and rel.stem in maps:
                return f"]({rel.stem}.html{frag})"
            return f"]({BLOB}/{rel.as_posix()}{frag})"
        title = note_title(source)
        body = pandoc(LINK.sub(map_link, source.read_text()))
        (out_maps / f"{slug}.html").write_text(
            page(strip_math(title), body, root="../"), encoding="utf-8")

    # 3. PDF manuscripts grouped by role, retaining every file.
    manuscripts = json.loads((ROOT / "research/pdf-catalog.json").read_text())["manuscripts"]
    parts = ["<h1>Manuscripts and PDFs</h1>",
             '<p class="lede">Major syntheses, technical notes, working drafts '
             'and historical snapshots have different roles. These are research '
             'manuscripts; a PDF does not imply peer-reviewed publication.</p>',
             '<p>Source notes govern current assumptions and corrections. '
             '<a href="maps/pdf-audit.html">Version and orphan audit</a> · '
             '<a href="archive.html">Complete note archive</a></p>']
    categories = ["current synthesis", "current technical manuscript", "working manuscript",
                  "older version", "historical research snapshot", "orphan manuscript"]
    for category in categories:
        entries = [e for e in manuscripts if e["classification"] == category]
        if not entries:
            continue
        parts.append(f'<h2>{html.escape(category.capitalize())}</h2><ul class="notes">')
        for e in sorted(entries, key=lambda x: x["slug"]):
            slug = e["slug"]
            note = (f' <a href="notes/{slug}.html">Current source note</a>.'
                    if slug in slugs else "")
            redirect = (f' <a href="notes/{e["current_replacement"]}.html">Later treatment</a>.'
                        if e.get("current_replacement") else "")
            parts.append(f'<li><a href="{BLOB}/out/papers/{slug}.pdf">'
                         f'{html.escape(strip_math(e["title"]))}</a>'
                         f' <a href="{BLOB}/{e["tex"]}">TeX source</a>.{note}{redirect}'
                         f'<p>{html.escape(e["assessment"])}</p></li>')
        parts.append('</ul>')
    (DOCS / "papers.html").write_text(page(
        "Manuscripts and PDFs — navstokgap", "".join(parts)), encoding="utf-8")

    # 4. Claim ledger and source index.
    led = (ROOT / "claims/LEDGER.md").read_text(encoding="utf-8")
    led = led.split("\n", 1)[1] if led.startswith("# ") else led
    (DOCS / "ledger.html").write_text(page(
        "Claim ledger — navstokgap",
        "<h1>Claim ledger</h1>"
        '<p class="lede">Stable older claim IDs, chiefly through September 16. '
        'Later results and corrections live in the source notes. Use the '
        '<a href="maps/dependencies.html">current dependency graph</a> and '
        '<a href="archive.html">catalog</a> to continue research. The '
        '<a href="notes/record-costs-disturbance.html">general disturbance bounds</a> '
        'retain resource hypotheses; the '
        '<a href="notes/planck-gap-probabilistic.html">prepared-packet counterexample</a> '
        'limits preparation-independent floor claims.</p>' + pandoc(rewrite_links(led, slugs, "notes/"))),
        encoding="utf-8")

    # 5. One page per source companion, then the source index.
    OUT_SOURCES.mkdir(parents=True, exist_ok=True)
    comps = sorted(q for q in (DOCS / "classics").glob("*.md")
                   if q.name != "README.md")
    comp_stems = {q.stem for q in comps}

    def src_links(md, source):
        """Inside a companion: classics files are served, notes are built."""
        def sub(m):
            target, frag = m.group(1), m.group(2) or ""
            if target.startswith(("http://", "https://", "//", "mailto:", "#")):
                return m.group(0)
            destination = source_link(target, frag, source,
                                      OUT_SOURCES / f"{source.stem}.html", comp_stems)
            return f"]({destination})"
        return LINK.sub(sub, md)

    for q in comps:
        md = q.read_text(encoding="utf-8")
        title = next((l[2:].strip() for l in md.splitlines()
                      if l.startswith("# ")), q.stem)
        md = md.split("\n", 1)[1] if md.startswith("# ") else md
        head = (f"<h1>{pandoc(title).strip()[3:-4]}</h1>"
                f'<p class="meta"><a href="{BLOB}/docs/classics/{q.name}">'
                f"Companion source</a></p>")
        body = restore_source_links(pandoc(src_links(md, q)), q)
        (OUT_SOURCES / f"{q.stem}.html").write_text(
            page(strip_math(title), head + body, root="../"),
            encoding="utf-8")

    src = (ROOT / "docs/classics/README.md").read_text(encoding="utf-8")
    src = src.split("\n", 1)[1] if src.startswith("# ") else src

    def idx_links(m):
        target, frag = m.group(1), m.group(2) or ""
        if target.startswith(("http", "//", "#")):
            return m.group(0)
        destination = source_link(target, frag, DOCS / "classics/README.md",
                                  DOCS / "sources.html", comp_stems)
        return f"]({destination})"

    src = LINK.sub(idx_links, src)
    (DOCS / "sources.html").write_text(page(
        "Sources \u2014 navstokgap",
        "<h1>Primary sources</h1><p class=\"lede\">Pre-1901 originals and "
        "lawful transcriptions, each with a companion recording route, "
        "metadata, extraction, rights, passage anchors and reading coverage. "
        f"The {len(comps)} companions are readable here; each links to the "
        "stored text, whose byte identity is registered in "
        "<code>docs/SHA256SUMS</code>. Companions state what a source "
        "supplies to the research and where its dating or attribution is "
        "contested.</p>"
        f'<p>Modern literature and current announcement companions are in the '
        f'<a href="{BLOB}/docs/README.md">full source catalog</a>.</p>'
        + pandoc(src)), encoding="utf-8")

    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    # Slide tutorial: a hand-written page kept in scripts/site/, copied as is.
    tut_src = ROOT / "scripts" / "site" / "tutorial.html"
    if tut_src.exists():
        (DOCS / "tutorial.html").write_text(
            tut_src.read_text(encoding="utf-8"), encoding="utf-8")

    # Remove retired generated pages before writing the manifest and sitemap.
    stale = [q for q in OUT_NOTES.glob("*.html")
             if q.stem not in slugs and q.stem not in NOTE_REDIRECTS
             and q.relative_to(DOCS).as_posix() not in PAGE_REDIRECTS]
    for q in stale:
        q.unlink()

    for old, destination in PAGE_REDIRECTS.items():
        target = DOCS / destination
        if not target.is_file():
            raise ValueError(f"Missing retired-page destination: {old} -> {destination}")
        output = DOCS / old
        relative = os.path.relpath(target, output.parent)
        meta = (f'<meta http-equiv="refresh" content="0; url={relative}">'
                f'<link rel="canonical" href="{SITE_URL}{destination}">')
        body = ('<h1>Maintained argument</h1><p>The completed process record '
                'has been retired. Current proofs and dependencies are at '
                f'<a href="{relative}">the maintained treatment</a>. '
                'Earlier versions remain in repository history.</p>')
        output.write_text(page("Maintained argument — navstokgap", body,
                               root="../", extra_meta=meta), encoding="utf-8")

    # Declare every generated file, so that check_repository.py can skip them
    # while keeping the source-companion and checksum rules for real sources.
    generated = sorted(
        p.relative_to(ROOT).as_posix()
        for p in [DOCS / "index.html", DOCS / "research.html",
                  DOCS / "assets/opening.css", DOCS / "assets/opening.js",
                  DOCS / "archive.html", DOCS / "papers.html",
                  DOCS / "ledger.html", DOCS / "sources.html",
                  DOCS / ".nojekyll"]
                  + ([DOCS / "tutorial.html"] if (DOCS / "tutorial.html").exists() else []) + list(OUT_NOTES.glob("*.html"))
                  + list(OUT_SOURCES.glob("*.html")) + list(out_maps.glob("*.html")))
    # llms.txt (llmstxt.org convention): LLM.md with absolute links, served at the site root.
    llm_src = ROOT / "LLM.md"
    if llm_src.exists():
        import re as _re
        _gh = "https://github.com/arivero/navstokgap/blob/main/"
        _txt = llm_src.read_text(encoding="utf-8")
        _txt = _re.sub(r"\]\((?!https?://|#)([^)]+)\)", lambda m: "](" + _gh + m.group(1) + ")", _txt)
        (DOCS / "llms.txt").write_text(_txt, encoding="utf-8")
        generated.append("docs/llms.txt")
    generated = set(generated)
    write_search_files(generated)
    (DOCS / ".site-manifest").write_text(
        "# Generated by scripts/build_site.py; not retrieved sources.\n"
        + "\n".join(sorted(generated)) + "\n", encoding="utf-8")

    print(f"site: {len(notes)} notes, {len(comps)} sources, {len(pdfs)} papers, "
          f"{len(catalog)} catalog entries, {len(maps)} maps, "
          f"{len(stale)} stale removed -> docs/")


if __name__ == "__main__":
    if sys.argv[1:] == ["--opening-only"]:
        build_opening()
        print("site: visual opening, research map and assets -> docs/")
    elif sys.argv[1:]:
        sys.exit("usage: build_site.py [--opening-only]")
    else:
        sys.exit(main())
