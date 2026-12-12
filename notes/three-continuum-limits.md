# What survives refinement: the pion, the Yang--Mills gap and Newton's action

**Result, 12 December 2026.** A reciprocal three-body system gives
an exact lower bound on a trial reduced action $s$ if releasing the
two heavy supports must leave their coincident configuration stable
under all small perturbations of the clamped state.
The same condition is exactly a lower bound on the excitation energy
of the clamped rotor, $\Delta_{\rm rot}=s^2/I\ge2g^2/(3K)$.
Below that bound a small offset can grow to a fixed size in the
closed dynamics (§§6.1–6.2). Newton's axioms motivate including recoil.
They permit the displaced equilibria as well.

For four-dimensional pure $SU(3)$, follow one selected Wilson hierarchy
as $s$ decreases. With a fixed transmuted length its energy edge scales
as $s$. At fixed classical coupling in a specified position scheme
it collapses faster than every power of $s$ in fixed units. Both
statements allow the edge to be zero already. Stability against a
whole class of fixed-strength forces is equivalent to a quantitative
gap. For the stress trace, a force clipped at a fixed multiple of its
vacuum width has critical stiffness of order $s^{4p-1}$ when its
output scale is proportional to the $p$th power of that width.
The same exponent occurs for a single vacuum transition (§§6.3–6.5).
For the full linear force, (P19) gives the exact operator norm
estimate needed for stability.
The unresolved questions are what requires such stability and whether
the selected gauge generator has a strictly positive lower edge.

Two further Newton results sharpen the scope. Fixed-interval Kepler
localization and first-moment estimates recover classical trajectories
from Coulomb quantum evolution. Relativistic point-Coulomb action
thresholds depend on the selected operator domain, including at equality.
A coherent-stream record contrast additionally depends on coherence
between launch points and the record topology. Neither a chosen domain
nor a chosen coherent preparation supplies universal action necessity.

**The two main proof goals remain the pure $SU(3)$
mass gap and the necessity of a positive action scale in Newton's
comparison.** QCD with massless and with nonzero quark masses is an
orientation and a source of mechanisms, rather than a third full
construction programme. The two spectral-limit criteria in §5
distinguish a surviving excitation from one lost in the limit.

The [Planck paper](planck-gap-paper.md) remains the developed Newton
component; the [Yang--Mills position](mass-gap-obligations-lattice.md#existing-estimates-and-examined-routes) and
[conditional theorem](mass-gap-conditional-theorem.md) remain the
technical map for pure gauge theory. Their results retain their stated
hypotheses. The October 2 localization, moment and selection additions
are written derivations and read source results, without independent
verification. This synthesis makes no literature novelty claim.

## 1. Compare physical quantities, with the regulators separate

Use $a$ for the spacetime lattice spacing, $L$ for spatial box size,
$m_q$ for a renormalized quark mass, and $\varepsilon=|\pi|$ for the
largest step of a Newtonian time partition. The selected pure-gauge
vacuum below uses the ordered limits in §2. Write $E_*$ for an energy
threshold, $M_*=E_*/c^2$ for a mass, and $\mu_*=E_*/(\hbar c)$ for an
inverse correlation length. This avoids the convention in older notes
where $m$ sometimes denotes an energy.

For an isotropic reflection-positive lattice theory, on a specified
physical channel, normalize the transfer matrix by its vacuum
eigenvalue and write

$$T_a=e^{-aH_a/(\hbar c)},\qquad
\delta_a=\frac{aE_*(a)}{\hbar c}=a\mu_*(a).$$

A continuum theory with $0<E_*<\infty$ therefore has
$\delta_a\to0$. A massless channel also has $\delta_a\to0$. Their
distinction is the limit of $\delta_a/a$, together with convergence of
the states and observables that detect it. A strong-coupling lattice gap
at fixed bare coupling does not specify that limit.

| Comparison | Quantity to retain in physical units | Required limiting structure |
| --- | --- | --- |
| Pure $SU(3)$ | $0<E_{\rm YM}<\infty$ | A nontrivial continuum theory; a gap above its vacuum |
| Two-flavour QCD, $m_q=0$ | $E_\pi=0$ with nonzero pion spectral weight | Conserved non-singlet axial current and a broken-symmetry vacuum |
| Two-flavour QCD, small $m_q>0$ | $E_\pi(m_q)>0$, tending to zero with $m_q$ | Controlled explicit symmetry breaking and the same physical scale |
| Newton comparison | $h_*>0$ in a specified class of physical records | A record algebra and cost surviving $\varepsilon\to0$ |

The first three rows use a quantum theory with $\hbar>0$ already in
its definition. The last main goal asks how that positive action
structure is justified. The pion supplies a useful check: positive
$\hbar$ and a dynamically generated strong-interaction scale can coexist
with zero energy gap.

## 2. Pure Yang--Mills: retain coercivity through the limit

The target is a nontrivial four-dimensional $SU(3)$ theory with the
Wightman or Osterwalder--Schrader properties, and physical Hamiltonian
$H$ satisfying

$$H\Omega=0,\qquad
E_{\rm YM}:=\inf\bigl(\operatorname{spec}H\setminus\{0\}\bigr)
\in(0,\infty).$$

One chooses a vacuum sector and proves the corresponding vacuum and
clustering properties. This target requires a gap above the vacuum;
it does not prescribe every point of the spectrum above the threshold.
The official statement explicitly couples existence, axioms and the gap
([Jaffe--Witten, §§4--6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf),
passage).

For the lattice route, fix a renormalized physical scale and tune
$g_0(a)$ toward zero. A sufficient spectral estimate has the form

$$H_{a,L}-E_{0,a,L}\ \ge\ E_-(1-P_{0,a,L}),\qquad E_->0,$$

uniformly along the trajectory in sufficiently small $a$ and arbitrarily
large $L$, on the gauge-invariant Hilbert space. To pass this estimate
to a continuum theory one still needs convergence of renormalized local
observables, positivity, covariance, regularity and nontriviality. An
upper estimate or a surviving finite-energy excitation prevents all
non-vacuum states from escaping to infinite energy.

A corresponding correlation route is a bound
$C_O(t)\le K_Oe^{-E_-t/\hbar}$ for positive Euclidean time
autocorrelations of a dense family of vacuum-subtracted local vectors.
The constants must survive the cutoff limit for their chosen
renormalizations. One rapidly decaying glueball correlator establishes
only a channel statement. Reflection positivity and reconstruction are
part of the route from correlations to the physical Hamiltonian; a
Langevin relaxation rate by itself is a different object.

The existing H1/H2 route aims to deliver
$E_-=(\hbar c/a_*)\min(\gamma_*,\gamma')$. It remains conditional on
the blocking and mixing estimates. For the assessed Wilson construction
in [T4](mass-gap-obligations-lattice.md#6-t4-existence) the order
is full cutoff removal at each fixed admitted period followed by
one common volume subsequence for the hierarchy and selection of a
vacuum. The earlier volume-first Hamiltonian route would need an
independent comparison of operators and limiting orders.

**Strong-coupling inputs, corrected 2026-10-02.** The Wilson transfer
matrix and the Kogut--Susskind Hamiltonian are distinct operators.
For Wilson, the [polymer proof](wilson-strong-coupling-explicit.md)
gives a volume-uniform rate
$4\log[1/(176(e^{6/g^2}-1))]$ in units $\hbar c/a$ at the sufficient
integer bound $g^2\ge1059$, on spatial tori with sides at least four.
Its exact sufficient KP condition, the strict margin for a positive
rate, and the linearized figure $1056$ are distinguished in that proof.
The [Dobrushin proof](dobrushin-uniqueness-wilson.md) gives another
Wilson criterion, $g^2>24/\log(19/18)$, with $g^2>444$ sufficient.
Neither sufficient criterion is a phase-transition threshold.

The former explicit KS volume-uniform threshold was withdrawn. Its
[corrected bound](strong-coupling-uniform-gap.md#continuous-time-histories-and-the-corrected-overlap-criterion) is
$$\Delta_{a,L}^{\rm KS}\ge
\left(\frac83g^2-\frac{12P}{g^2}\right)\frac{\hbar c}{a},
\qquad P=3(L/a)^3,$$
on the stated periodic cubic lattices, with $L/a\ge4$. Its volume
dependence prevents a uniform numerical threshold. The
[Yarotsky application](strong-coupling-uniform-gap.md) and
[perturbed target region](strong-coupling-uniform-gap.md#bounded-local-perturbations-and-the-existential-target-region) retain
existential volume-uniform statements. Their constants and perturbation
tolerances do not transfer automatically to Wilson. These fixed-cutoff
inputs leave arrival from the weak scaling trajectory and a physical
lower bound after reconstruction open.

## 3. The pion: preserve the symmetry that requires a soft channel

Take $SU(3)$ colour with two degenerate quarks, zero temperature, vacuum
angle zero, and no electromagnetism. This fixes what is meant by the
comparison with and without a quark mass. Additional flavours or
electromagnetism would change the statement.

**Massless case.** Conditional on a local relativistic continuum theory
and spontaneous breaking
$SU(2)_L\mathbin{\times}SU(2)_R\to SU(2)_V$, the Goldstone theorem
requires three massless modes with nonzero axial-current matrix elements.
These are the pion modes. The theorem's symmetry-breaking premise is a
dynamical obligation in QCD; the theorem does not establish it merely
from the presence of fermions
([Goldstone--Salam--Weinberg 1962](https://doi.org/10.1103/PhysRev.127.965),
abstract; [Leutwyler 1993, §§2--3](https://arxiv.org/pdf/hep-ph/9311274),
passage).

A possible order of limits for the per-flavour order parameter is

$$\Sigma_R=-\lim_{m_q\downarrow0}\lim_{L\to\infty}\lim_{a\to0}
\langle\bar u u\rangle_{R,a,L,m_q}>0,$$

with a positive mass selecting the vacuum and the physical scale held
fixed. The inner continuum limit is taken at fixed physical $L,m_q$.
An exactly symmetric finite-volume state has zero symmetry-breaking
expectation at zero source; it cannot select the required vacuum by
itself. Finite-volume zero modes and the infinite-volume order
parameter must be distinguished
([Damgaard--Fukaya 2009, introduction](https://arxiv.org/pdf/0812.2797),
passage). The displayed order is a proposed construction order, with
existence at each stage an obligation.

**Nonzero case.** At fixed small positive $m_q$, removing $a$ retains
explicit chiral breaking. In the conventional broken-phase low-energy
description, put $e_q=m_qc^2$ and let $B_E>0$ have energy units. Then

$$E_\pi^2=2B_Ee_q[1+r(e_q)],\qquad r(e_q)\longrightarrow0
\quad(e_q\downarrow0).$$

This is the leading chiral mass relation, conditional on the broken
phase and its controlled low-energy expansion; higher orders include
chiral logarithms. In particular, $a\to0$ at fixed $e_q>0$ is different
from $e_q\to0$
([Leutwyler, *Light Quark Masses*, eq. (1)](https://arxiv.org/pdf/hep-ph/9609467),
passage). We use this as a benchmark, without claiming a constructive
proof of massive QCD or a lower bound on every channel from this formula.

There is a sharper identity underneath the expansion. Define
$\mu_q=m_qc/\hbar$ and $\mu_\pi=E_\pi/(\hbar c)$, both inverse lengths.
Assume the renormalized non-singlet Ward identity in compatible
Euclidean conventions, away from contact insertions:

$$\partial_\alpha A^b_\alpha=2\mu_q P^b.$$

With pole amplitudes defined by
$\langle0|A^b_\alpha|\pi^d(k)\rangle=i\delta^{bd}{\cal F}_\pi k_\alpha$
and $\langle0|P^b|\pi^d\rangle=\delta^{bd}{\cal G}_\pi$, its
one-pion matrix element reads

$$\mu_\pi^2{\cal F}_\pi=2\mu_q{\cal G}_\pi.$$

The conventional continuation fixes the displayed phases. The equation
is exact once the current identity and the pion pole exist; deriving
the leading mass formula also uses the small-mass behaviour of the
residues. A pole with nonzero residue must survive the limit. An
unrenormalized divergent pseudoscalar susceptibility is insufficient:
contact terms and ultraviolet divergences need separate control.

At finite $a$ the regulator matters. A Ginsparg--Wilson Dirac operator
has an exact lattice non-singlet chiral symmetry
([Lüscher 1998](https://arxiv.org/abs/hep-lat/9802011), abstract).
Wilson fermions instead require critical-mass tuning and a restored,
renormalized Ward identity
([Bali et al. 2019, §2](https://doi.org/10.1140/epjc/s10052-019-7287-1),
passage). Exact lattice chirality alone supplies
neither spontaneous breaking nor a continuum construction.

For the final paper this comparison earns its place by testing the
mechanism. A proposed pure-gauge estimate cannot be carried unchanged
to chirally broken QCD if it gaps the pion channel. Colour gauge
symmetry and global axial flavour symmetry have different roles.
Supersymmetric cancellation of transverse zero-point energies, recorded
in [G07](low-dimensional-mass-gap.md), is a separate mechanism from QCD's
Goldstone pions. Nor does a massless pion imply a massless coloured gluon.

## 4. Newton: retain a record cost while the polygon error vanishes

Use $M$ for the body's mass, constant force $F$, horizontal speed $v$,
and comparison duration $T$. The specified Galileo comparison is

$$q_I(t)=(vt,0),\qquad q_F(t)=(vt,Ft^2/2M),$$
$$A(T)=\frac{vFT^3}{6M},\qquad
{\cal A}(T):=\frac{3F}{v}A(T)=\frac{F^2T^3}{2M}=T\Delta E.$$

For a partition $\pi$ of $[0,T]$, the action difference associated with
its inscribed chord segments is

$$K_\pi=\frac{F^2}{24M}\sum_j(\Delta t_j)^3,
\qquad 0\le K_\pi\le\frac{F^2T}{24M}\varepsilon^2\to0.$$

This follows by $(\Delta t_j)^3\le\varepsilon^2\Delta t_j$ and
$\sum_j\Delta t_j=T$. In the supplied quantum lift the phase difference
is $K_\pi/\hbar$, which also tends to zero at fixed $\hbar>0$.
The [polygon note](cut-measure-newton.md#weyl-lifting-and-polygon-phases) separately gives an ordering
phase $\Phi_\pi$ with

$$\hbar\Phi_\pi+4K_\pi=\frac{{\cal A}(T)}3.$$

Thus one geometric action defect vanishes while the ordering comparison
retains a finite action at fixed $T$. Reading that phase requires a
relative-phase experiment. Its derivation already assumes the Weyl
relations and positive $\hbar$.

One version of an action gap concerns the cost of a physical record.
For a fixed class $\mathfrak M_\varepsilon$ of calibrated marks, define

$$\kappa_\varepsilon
=\inf_{M_j\in\mathfrak M_\varepsilon}\delta_j\Delta_j,$$

where $\delta_j$ is reading error and $\Delta_j$ impulse uncertainty.
The class, available preparations, apparatus resources and meaning of
the uncertainty must be specified, with feasible informative records of
finite cost retained in the limit. A restricted theorem might establish
$\inf_{0<\varepsilon<\varepsilon_0}\kappa_\varepsilon\ge\kappa_*>0$.
The general-instrument formulation instead bounds the disturbance
functional defined in the [disturbance note](record-distance-path-length.md#general-disturbance-theorem-with-an-unknown-preparation).
These are distinct formulations of record cost; a single-mark product
does not by itself establish a universal protocol bound.

The linked record arguments prove such conditional bounds using quantum
kinematics or an assumed positive mark trade-off. The main necessity
goal is to supply independently justified physical premises that force
a positive scale and its universality, without placing that scale in
the premise. Identification with $h=2\pi\hbar$ is a further calibration
obligation. Newton's optical fits provide a candidate product $\Lambda p$;
the [historical argument](planck-gap-paper.md) distinguishes a conditional longitudinal phase count from transverse uncertainty, quantum kinematics and cross-colour universality.

Two refinement operations must stay separate: making more marks within
fixed $T$, and asking each shrinking cell to decide the force on its
own. The Gaussian result bounds the latter decision window; it permits
marks much denser than that window. A positive action cost is compatible
with continuous time and with convergence of the polygon. It is also
compatible with zero energy gap, as the quantum free particle illustrates.

### 4a. Coherence and the topology of the classical limit

**Gap thesis (user, 2026-10-01).** The proposed necessity claim is
that no classical zero branch is continuously reachable. The
[reachability proof](zero-branch-reachability.md) establishes scoped
tests of that claim. Its Theorem 1 gives a classical limit for Gaussian
preparations and marks. For coherent preparations, Theorem 2's
finite-path, nondegenerate stationary-phase setting gives a limit of
complete records only when the signed cross amplitudes at every
nonzero action difference cancel. Smeared records recover the classical
branch sum. The inertial fold and Kepler anomaly examples retain the
local crossing and winding hypotheses of Theorems 3--4; they establish
no universal persistence at all later times.

An independent coherence premise matters. Theorem 5 proves exactly
for quadratic forces that an incoherent mixture of coherent packets,
with both position and momentum widths tending to zero, recovers the
same classical swarm's branch-weighted coordinate density at every
fixed time and regular record value. Weak convergence also holds at
critical values. Determinate classical launch data alone therefore
do not select the coherent attachment. The fixed coherence-length
construction of §3c supplies a nonvanishing crossing-stream contrast
when coherence between the distinct launch points is retained as
$\hbar\to0$; that retention is a preparation premise.

The leading fringe visibility is a dimensionless contrast, not an
energy threshold or a generated action unit. Complete-record,
smearing, preparation and phase-constant limits must be specified
separately. Their noncommutation does not identify those limits with
the volume, cutoff and coupling limits in §2. A physical law that
selects and preserves the required coherence, and calibration of a
universal positive action scale, remain obligations.

### Singular completion is a separate comparison

The [Coulomb comparison](self-sufficiency-contrast.md) proves fixed-interval,
collision-free semiclassical recovery with a fixed smooth core and separately
controlled position/momentum moments. Its relativistic Dirac and
Klein–Gordon thresholds depend on operator domain, finite-energy and extension
selection. Alternative self-adjoint boundary data can admit every supplied
$\hbar>0$. These are families of chosen point-source theories, not a measured
universal action spectrum; critical Klein–Gordon evolution retains an unresolved
singular multiplier. The full estimates and primary domain statements belong
in that canonical proof rather than a second table here.

## 5. Two elementary criteria for carrying spectral information to a limit

These statements are standard consequences of the spectral theorem and
weak convergence of positive measures, included to state exactly what
the comparison needs. They are written derivations, with no numerical
test and no claim of novelty.

**Proposition 1 (a surviving lower bound).** Suppose renormalized,
vacuum-subtracted local vectors $O_n\Omega_n$ have finite positive
energy spectral measures $\nu_n$ converging weakly to $\nu$ in a
reconstructed limiting theory. If every $\nu_n$ is supported in
$[E_-,\infty)$ for one $E_->0$, then so is $\nu$.

*Proof.* Every nonnegative continuous test function compactly supported
in $[0,E_-)$ integrates to zero against every $\nu_n$, hence against
$\nu$. Such test functions exhaust the interval. If the statement holds
on a dense family of local vectors orthogonal to the vacuum, the
spectral projection of $H$ onto $(0,E_-)$ is zero. A nonzero limiting
measure supplies surviving finite-energy spectral content. $\square$

For positive autocorrelations
$C_n(t)=\int e^{-Et/\hbar}\,d\nu_n(E)$, a uniform physical decay rate
is another way to obtain the support condition. The normalization of
the observables and their nonzero limit are part of the hypotheses.

**Proposition 2 (a surviving zero threshold).** Suppose instead that
$\nu_n\Rightarrow\nu$, that $\nu(\{0\})=0$, and that for every
$\eta>0$ there is $w_\eta>0$ such that, for all sufficiently large $n$,

$$\nu_n([0,\eta/2])\ge w_\eta.$$

Then $\nu((0,\eta))>0$ for every $\eta>0$, and the channel's excited
energy threshold is zero.

*Proof.* The closed-set inequality for weak convergence gives

$$\nu([0,\eta/2])\ge\limsup_n\nu_n([0,\eta/2])\ge w_\eta.$$

Removing the zero atom leaves positive weight in $(0,\eta)$.
$\square$

The no-atom hypothesis distinguishes arbitrarily soft excitations from
an extra vacuum contribution. It belongs to a selected pure vacuum and
a connected observable. The chiral comparison suggests obtaining the
required surviving weight from an axial Ward identity and a nonzero
order parameter, with the Goldstone theorem supplying the continuum
implication.

**Why convergence of eigenvalues alone is too weak.** For $E_0>0$ let
$\mathrm d_x$ denote unit point mass at energy $x$, and set

$$\nu_n=(1-e^{-n})\mathrm d_{E_0}+e^{-n}\mathrm d_{E_0/n}.$$

Every $\nu_n$ has lowest energy $E_0/n\to0$, yet
$\nu_n\Rightarrow\mathrm d_{E_0}$. The soft state's observable weight
disappears. Conversely, a positive gap at each $n$ can collapse with
nonvanishing weight. These examples identify the estimates a continuum
argument must actually carry. Compact $U(1)$ gauge theory in three
dimensions realizes the collapse as a theorem: every lattice has a
positive Debye mass, and at fixed coupling the continuum limit is the
massless free field, so the uniform $E_-$ of Proposition 1 fails; the
[series/parallel note, §4](series-parallel-gauge-refinement.md) traces
the failure to the error density of one refinement step in physical
units.

For Newton the analogous surviving object is a calibrated record and
its information about the comparison. No spectral measure is supplied
by classical mechanics for this purpose. The useful transfer is the
proof discipline: compatible observable limits, nonvanishing response,
and a bound uniform over admitted refinements. Any stronger equivalence
requires a constructed mathematical map.

## 6. The mechanism worth developing across the two main goals

The [action-floor note G08](low-dimensional-mass-gap.md#conditional-orbit-area-bounds-and-state-counting) supplies one
concrete bridge. A transverse oscillator of frequency $\Omega(x)$ obeys

$$\frac{p_y^2}{2M}+\frac12M\Omega(x)^2y^2
\ \ge\ \frac12\hbar\Omega(x).$$

When $\Omega(x)$ grows along a classically escaping valley, this
all-state operator bound can confine that valley. Its force comes from
the action scale together with the non-abelian commutator potential.
The solved matrix models establish the mechanism in a specified
Hamiltonian; extension to four-dimensional gauge theory requires
uniform control of the additional modes and renormalization.

The pion comparison asks which flat directions an interaction is
allowed to lift. A broken exact global symmetry protects Goldstone
directions. Pure Yang--Mills has no corresponding axial flavour
symmetry. The absence of that protection makes lifting possible; the
positive bound still has to be proved. Finite quark mass then supplies
a controlled way to lift the protected direction, which is why both
pion cases are useful as orientation.

The candidate unifying question is therefore: **which structures enforce
an irreducible cost, which protect a soft direction, and which survive
the removal of the regulator?** Quantum kinematics supplies an action
unit to both QCD theories. Their different spectra depend on dynamics
and symmetry. A successful Newton necessity argument must explain the
action structure at the preceding level.

### 6.1 Can the centre of force stay fixed when the supports are released?

A freely orientable body pulls a heavy support through a spring. If
the relative displacement of the supports must stay small in the
lowest-energy state even after recoil is allowed, the reduced action
$s$ must be at least a calculable threshold. Below it
an arbitrarily small initial offset can grow to a fixed displacement.
The criterion concerns a displacement and stability in time. It
postulates neither an elementary impulse nor a minimum action.

**What comes from Newton.** In the Motte–Chittenden 1846 edition,
Definition II calibrates momentum, Law I gives inertial flight, Law II
composes directed changes of momentum and Law III pairs the impulses.
Corollary IV to the Laws protects the centre of mass of the isolated
assembly. In the Scholium Newton includes an obstacle between two
attracting bodies and tests the resulting system against Law I.
At the start of Book I, Section XI Newton explicitly questions
the physical existence of an immovable attracting centre and invokes
reciprocity. [Held text, pp. 73–74, 83–84, 87–88, 92–93 and 194](../docs/Newton_Principia_Motte1846.md#recoil-and-the-centre-of-force)
and the 1713 [Laws Scholium](https://www.newtonproject.ox.ac.uk/view/texts/diplomatic/NATP00081#par26)
and [Section XI](https://www.newtonproject.ox.ac.uk/view/texts/diplomatic/NATP00082#par396)
(reading: passages, editions distinguished in the companion).
These are reasons to put **both** bodies back
in the dynamics. Corollary IV says nothing about whether two internal
centres coincide. The ground-state requirement below is a modern
additional law being tested. The word action in Law III concerns the
mutual forces.

**A closed mechanical system.** In three dimensions let two supports
$O,B$ each have mass $M$, and a particle $A$ have mass $m$. Use an
ideal rigid separation $q_A-q_O=R n$, $n\in S^2$, $R>0$, and potential
$$
 \frac{k_0}2|q_B-q_O|^2+\frac{k}2|q_B-q_A|^2,
 \qquad k_0,k>0 .
$$
Each spring has zero natural length. The rod reaction is internal and
radial. Remove the free total centre of mass. With
$y=q_B-(M q_O+m q_A)/(M+m)$, put
$$
 \alpha_M=\frac m{M+m},\quad I_M=\frac{mM}{m+M}R^2,\quad
 \nu_M=\frac{M(M+m)}{2M+m},\quad K=k_0+k,\quad
 g_M=R(k-K\alpha_M).
$$
The two spring vectors are $y+\alpha_M Rn$ and
$y-(1-\alpha_M)Rn$. The diagonal Jacobi kinetic energy has terms
$\nu_M|\dot y|^2/2$ and $I_M|\dot n|^2/2$. In particular
$y-(q_B-q_O)=O(mR/M)$ uniformly. Dropping an additive constant,
the internal canonical Hamiltonian at trial action $s>0$ is
$$
 H_{M,s}=-\frac{s^2}{2\nu_M}\Delta_y+
          \frac{s^2}{2I_M}(-\Delta_{S^2})+
          \frac K2|y|^2-g_M y\cdot n .                          \tag{P1}
$$
Use the scalar Friedrichs realization on
$L^2(\mathbb R^3\times S^2,dy\,d\Omega)$, with the usual momentum
and spherical gradient form and $|y|\psi\in L^2$. The confining lower
bound $K|y|^2/4-g_M^2/K$ gives compact resolvent by local compactness
and tightness. Positivity improvement on the connected configuration
space makes the ground state simple. No angular momentum is
prescribed. All parameters except $M$ stay fixed in taking this limit.

**The proposed premise.** The closed assembly must retain a stable
centre when a support that was held fixed is released. Test every
sequence $M\to\infty$ of normalized initial states for which
$$
 \langle |y|^2\rangle_0\to0,\qquad
 \left\langle T_y+T_n\right\rangle_0\to0 ,
 \qquad
 \text{and require}\qquad
 \sup_{t\ge0}\langle|y|^2\rangle_t\to0.                           \tag{S}
$$
Here $T_y,T_n$ are the two nonnegative kinetic terms in (P1).
The rotor starts close in energy to its free ground at the clamped
centre. Use the same implication for classical initial data with
ordinary kinetic energies. There is no positive energy margin or
prescribed oscillation in this premise. It asks for stability on
the body's own dynamical time scales, including arbitrarily late
times. Testing a fixed time interval before sending $M$ to infinity
would lose the recoil.

We also test an equilibrium condition. Every sequence of states
within $o(1)$ of the released internal energy infimum must satisfy
$\langle|y|^2\rangle\to0$. This tests whether freezing the centre
and seeking minimum energy commute. In this example the two tests
select the same interval of actions. That coincidence requires proof.

**Threshold theorem.** Write $I=mR^2$, $g=kR$. For (P1) both tests
hold exactly for
$$
 s\ge s_c,\qquad s_c^2=\frac{2I g^2}{3K}
                   =\frac{2m k^2 R^4}{3(k_0+k)} .                \tag{P2}
$$
In the classical system it fails. For a fixed $n$, minimize over
$y$ to obtain $y=g_M n/K$ with all velocities zero. These are true
equilibria, since the orienting torque vanishes there. An isotropic
mixture gives $\langle y\rangle=0$ and
$\langle|y|^2\rangle\to(g/K)^2$. Even from rest at $y=0$, a fixed
orientation remains consistent and the exact trajectory is
$$
 y(t)=\frac{g_M}{K}\left(1-\cos(t\sqrt{K/\nu_M})\right)n .
$$
At every fixed time it tends to zero, but at half the support period
the displacement tends to $2g/K$. Total momentum is conserved in
both comparisons.

**Why every launch matters.** A stable-looking classical path exists
even in this same assembly. Let $n$ rotate uniformly in a plane at
frequency $\omega_M$ and take $y=A_M n$ with
$A_M=g_M/(K-\nu_M\omega_M^2)$. The angular torque is zero and
$\nu_M\ddot y=-Ky+g_M n$ holds exactly. Choose
$\omega_M=\omega_0(m/M)^{1/4}$ for fixed $\omega_0>0$.
Then $A_M=O(M^{-1/2})$ and both kinetic energies tend to zero.
This launch stays centred to vanishing error for all times. Even
the phase-space integral $\oint p\,dq=
2\pi(I_M+\nu_M A_M^2)\omega_M$ tends to zero, by integrating twice
the kinetic energy for one period. Selecting just this family would
miss the resting launch that disproves (S).

*Proof for positive action.* First minimize the light Hamiltonian at
fixed $y$ and write
$$
 U_s(y)=\frac K2|y|^2+
 \inf\sigma\left[\frac{s^2}{2I}(-\Delta_{S^2})-g y\cdot n\right].
$$
Use $U_{M,s}$ for the expression with $I_M,g_M$. It converges locally
uniformly to $U_s$ by the variational principle (on compact $y$ sets
the minimizing kinetic energies are uniformly bounded). The lower
bound by $U_{M,s}$ pointwise in $y$, and a product of the minimizing
angular wave at a fixed point with a narrow packet about that point,
give
$$
 \lim_{M\to\infty}\inf\sigma H_{M,s}=\min_y U_s(y).
$$
Take the packet width to zero after the mass limit, or use a width
proportional in fixed units to $\nu_M^{-1/4}$. The uniform quadratic
tail lower bound and compact convergence imply concentration of
near-minimizers on the minimum set. In detail the excess above
$\min U_{M,s}$ controls a fixed positive multiple of $|y|^2$ outside
a large ball and has a strictly positive lower bound on compact sets
away from the limiting minima. Consequently the premise is equivalent
to zero being the unique minimizing position.

For a normalized angular state put
$D=\langle-\Delta_{S^2}\rangle$ and $p=|\langle n\rangle|$.
The sharp inequality needed globally is
$$
 p^2\le\frac23D,\qquad\text{strict if }D>0 .                     \tag{P3}
$$
Rotate the mean to the polar axis. Multiplication by $\cos\theta$
from degree $j$ to $j+1$ at magnetic label $b$ has coefficient
$\sqrt{((j+1)^2-b^2)/((2j+1)(2j+3))}$, with the reverse coefficient
its adjoint. This follows from the [Ferrers recurrence](https://dlmf.nist.gov/14.10#E3)
and [normalized harmonics](https://dlmf.nist.gov/14.30#E1)
(reading: formulas). If $u_j$ is the norm in degree $j$, the Cauchy
inequality gives
$$
 p\le 2\sum_{j\ge0}\frac{(j+1)u_j u_{j+1}}{\sqrt{(2j+1)(2j+3)}}
 \le 2\sqrt D
 \left(\sum_{j\ge0}\frac{(j+1)u_j^2}{(j+2)(2j+1)(2j+3)}\right)^{1/2}.
$$
The weight is $1/6$ at zero and smaller thereafter. Approximation by
finite sums proves the form-domain claim. For the normalized state
proportional to $Y_{00}+tY_{10}$,
$p^2/D=2/[3(1+t^2)]$ for $t\ne0$, giving sharpness.

Minimizing over $y$ for a fixed angular state leaves
$s^2 D/(2I)-g^2p^2/(2K)$. Thus (P3) gives a unique minimizing
position at zero even at equality in (P2). Below the threshold the
two-harmonic trial has strictly negative energy for small nonzero
$t$. In that case $U_s(0)=0$ lies strictly above the minimum.
The optimizing trial may break rotational symmetry. An actual
finite-$M$ ground state can be rotation invariant and still concentrate
away from zero in radius. This proves the equilibrium criterion.
For $s\ge s_c$ the infimum tends to zero. The initial conditions of
(S) imply energy tending to zero since the coupling mean has modulus
at most $|g_M|\sqrt{\langle |y|^2\rangle_0}$. Energy conservation
makes the same concentration bound hold at any sequence of later
times. This proves (S) above and at threshold.

**Finite energy tolerance.** Suppose the greatest decrease of ground
energy when unlocking $y$ is allowed to be at most $W$ in the heavy
limit. With $z=t^2/(1+t^2)$, the same trial after minimization over
$y$ has energy $z(s^2-s_c^2+s_c^2z)/I$. Minimizing this quadratic
over $0\le z\le1$ proves
$$
 W\ge\frac{(s_c^2-s^2)_+^2}{4I s_c^2},\qquad
 s^2\ge s_c^2-2s_c\sqrt{IW}.
$$
Thus the exclusion survives a small allowed release energy.
For example $W<s_c^2/(4I)=g^2/(6K)$ suffices for a positive floor
in purely mechanical input units. The classical decrease $g^2/(2K)$
exceeds that tolerance. An isolated trajectory need not dissipate
this energy. The comparison is between variational minima.

### 6.2 Instability in time and a smooth central-force test

At $y=0$ the rotor ground is constant. The first excited angular
level lies $s^2/I$ higher and the matrix element of $n_3$ to $Y_{10}$
is $1/\sqrt3$. In particular the **clamped** energy gap satisfies
$$
 s\ge s_c\quad\Longleftrightarrow\quad
 \Delta_{\rm rot}=s^2/I\ge 2|\langle Y_{10},g n_3 Y_{00}\rangle|^2/K
                       =2g^2/(3K).
$$
The stiffness and the squared force matrix element supply the
comparison energy in mechanical units. In contrast the first
internal gap of the **released** assembly goes to zero at every
fixed $s>0$. To see this take a minimizer $y_M$ of $U_{M,s}$
and its angular ground wave. Holding this wave fixed, the scalar
energy as a function of $y$ is exactly
$\min U_{M,s}+K|y-y_M|^2/2$, since the joint trial minimizes at
$y_M$. Tensor it with two normalized smooth packets of disjoint
support in the ball of radius $l=(s^2/(K\nu_M))^{1/4}$ around
$y_M$, obtained from two fixed shapes in the unit ball with
gradient norms at most $C$. All cross terms vanish. The ground
lower bound and two-dimensional min–max give a gap at most
$(1+C^2)s\sqrt{K/\nu_M}/2$. Thus the choice of operator is essential
even in the example with an exact action threshold.

Simple-eigenvalue perturbation by the bounded
orientation multiplier gives
$$
 U_s(y)=\frac12\left(K-\frac{2I g^2}{3s^2}\right)|y|^2+O_s(|y|^4).
                                                                    \tag{P4}
$$
Rotations make the branch even. The negative curvature for $s<s_c$
has a real-time consequence in the same closed Hamiltonian. For
large $M$ introduce slow time $\sigma=t\sqrt{m/\nu_M}$ and
$\eta=s\sqrt{m/\nu_M}$. In this time Schrödinger evolution has
coefficient $i\eta\partial_\sigma$ and slow kinetic term
$-\eta^2\Delta_y/(2m)$. Here $s$ is held fixed and positive.

Start the limiting slow solution $mY''=-\nabla U_s(Y)$ at
$Y(0)=\delta e_3$, $Y'(0)=0$. There is a radius $r_*>0$ independent
of sufficiently small $\delta>0$ at which the motion arrives in
finite slow time. Indeed until arrival the radial acceleration is
at least $\lambda^2|Y|$ for any fixed
$0<\lambda^2<(2Ig^2/(3s^2)-K)/m$ on a sufficiently small ball.
Comparison with $\delta\cosh(\lambda\sigma)$ bounds the time by
$\lambda^{-1}\operatorname{arcosh}(r_*/\delta)$. The launch can have
arbitrarily small excess displacement and energy difference from the
centred branch. At each such launch there are exact states of (P1)
whose probability of $|y|>r_*/2$ tends to one at arrival as
$M\to\infty$. The limit is at each fixed $\delta$, with no uniform
long-time assertion as $\delta\to0$.

Here is the packet argument for this last claim. The light operator
$h_s(y)$, including the scalar spring term, has a smooth normalized
real positive ground vector $\phi(y)$ and a positive spectral
separation on a compact tube around the path, by simplicity,
continuity and compactness. Put $P=mY'$ and transport a normalized
Gaussian by the scalar Hamiltonian with the second Taylor polynomial
of $U_s$ along $Y$. Denote the packet by $w$. In fixed units its
position and momentum deviations are $O(\sqrt\eta)$ and its third
absolute position moment in norm is $O(\eta^{3/2})$. Indeed the
centred canonical pair evolves by the linear variation equation with
bounded coefficients on this finite interval. Products of three
centred positions on the packet reduce to products of three linear
forms on the initial width-$\sqrt\eta$ Gaussian.

With a smooth cutoff equal to one on a smaller tube use the approximate
wave
$$
 w(\sigma,y)\left[\phi(y)+\eta\,i
 (h_s(y)-U_s(y))^{-1}_{\perp}\,
          (P(\sigma)/m)\cdot\nabla_y\phi(y)\right].               \tag{P5}
$$
The derivative of the real normalized vector is orthogonal to it.
In the residual $i\eta\partial_\sigma-H_{M,s}$ the kinetic cross term
on $w\phi$ is $i\eta w (P/m)\cdot\nabla\phi+O(\eta^{3/2})$ in norm.
The complementary inverse in (P5) cancels this leading term. The
Taylor remainder costs $O(\eta^{3/2})$, and derivatives on the
correction, the Laplacian on $\phi$ and the changes of light coefficients
from finite $M$ cost $O_s(\eta^2)$. The latter use $M^{-1}=O_s(\eta^2)$
and bounded light graph norms on the tube. Cutoff derivatives meet
Gaussian tails. After normalization at the initial time, unitarity
and Duhamel give $O_{s,\delta}(\sqrt\eta)$ norm error. This proves
escape for the exact dynamics. To violate (S), first fix any
sequence $\delta_j\downarrow0$. At each $j$ choose $M_j$ sufficiently
large for the escape probability to exceed $1/2$. Take the masses
strictly increasing and also large enough that the initial mean
square is within $1/j$ in fixed units of $\delta_j^2$, the slow
kinetic energy is below $1/j$ and the angular kinetic energy is
within $1/j$ of that of $\phi(\delta_j e_3)$. These last limits at
fixed $\delta_j$ follow directly from the initial Gaussian in (P5),
with $P(0)=0$ and the uniform light graph bounds. The limiting
angular energy tends to zero by continuity at the constant ground
wave. The initial states satisfy both input conditions of (S),
yet at the corresponding physical arrival times the mean squares
are at least $r_*^2/8$. This proves necessity in (P2) without
interchanging a long-time and a large-mass limit.
For context, [Spohn and Teufel](https://arxiv.org/abs/math-ph/0104024)
(abstract) separate adiabatic decoupling from semiclassical transport.
[Hwang, Puebla and Plenio](https://arxiv.org/abs/1503.03090)
(abstract) study a soft oscillator coupled to a two-level system.
The calculation here retains the whole angular spectrum.

**Removing the rod.** Set $x=q_A-q_O\in\mathbb R^3$. Keep the two
springs and replace the constraint by the central pair potential
$V_{AO}(x)=\alpha(|x|^2-R^2)^2-k|x|^2/2$, $\alpha>0$.
In the heavy limit the $k|x|^2/2$ from the other spring cancels
the subtracted term. At fixed $y$ the light Hamiltonian, omitting
$K|y|^2/2$, is
$$
 h(y)=-\frac{s^2}{2m}\Delta_x+\alpha(|x|^2-R^2)^2-k y\cdot x.
$$
This is a smooth confining interaction including short-range repulsion.
The Jacobi kinetic coefficient tends to the one displayed. The
finite-$M$ changes are $O(1/M)$ in the coefficients of the kinetic,
quadratic and mixed terms. The quartic controls these potential
changes on compact $y$ sets. Young's inequality bounds the whole
potential below by $K|y|^2/4+c_1|x|^4-c_2$ with $c_1>0$ uniformly
at large $M$. The same minimum argument therefore applies.

Let $E_0,\phi$ be the simple ground energy and normalized positive
ground wave at $y=0$. Rotational invariance gives
$\langle x_3^2\rangle=\langle |x|^2\rangle/3$. Translating $\phi$
along axis 3 cannot decrease its energy. The second derivative of
that trial energy gives
$$
 0\le4\alpha\langle |x|^2-R^2+2x_3^2\rangle,\qquad
 \langle |x|^2\rangle\ge3R^2/5 .
$$
For $u=x_3\phi$, the ground-state form identity gives
$\langle u,(h(0)-E_0)u\rangle=s^2/(2m)$, by the product rule with
cutoffs tending to one. The polynomial confining potential gives
finite moments by exponential decay. By Cauchy–Schwarz on the
orthogonal complement,
$$
 2k^2\langle u,(h(0)-E_0)^{-1}_{\perp}u\rangle
 \ge\frac{4mk^2}{s^2}\langle x_3^2\rangle^2
 \ge\frac{4mk^2 R^4}{25s^2}.
$$
The left side is the reduction of the spring curvature by second-order
perturbation. Linear multiplication is relatively bounded with
arbitrarily small bound here, so the isolated ground branch is analytic
near zero. Thus a necessary condition even for local stability is
$$
                      s\ge \frac{2kR^2}{5}\sqrt{m/K}.             \tag{P6}
$$
Below this bound the escape proof (P5) works on a small tube as well.
The common graph domain for the quartic is $H^2\cap D(|x|^4)$.
In the squared graph norm, the cross term after integration
by parts is bounded below by the negative expectation of a polynomial
of degree at most two, absorbed by the squared potential and a constant.
Closure on smooth compactly supported functions and the usual
confining Schrödinger realization give the indicated graph estimates.
The isolated projection and reduced inverse are smooth in these norms.
For (S) replace the angular kinetic energy by the light excitation
$h(0)-E_0$ of the clamped smooth well. Its initial expectation in
the packet sequence tends to zero by the same graph continuity.
This proves a lower bound, without claiming (P6) is sufficient.

**A purely attractive escape.** Replace the final light potential at
zero by $k_1|x|^2/2$, with $k_1>k$ and $Kk_1>k^2$. This uses the
ordinary attractive $A,O$ spring of stiffness $k_1-k$. Completing
the square leaves curvature $K-k^2/k_1>0$ for every $s$, including
the classical model. The centre then stays stable without an action
floor. Also the rod model itself permits displaced ground states.
Laws I–III and centre-of-mass motion are respected throughout this
classical comparison. What selects the floor is requiring the
orientation-bearing assembly to keep its supports concentric after
release. This condition has a dynamical test and is not one of
Newton's axioms.

For a common canonical action the [short-time ordered coordinate
identity](rotation-composition-universality.md#response-on-an-arbitrary-drift-first-grid)
(reading: finite harmonic response) now gives a positive reading
$J_\pi\ge s_c T(1-5\omega^2T^2/24)/m'$ for a harmonic body of mass
$m'$ with $5\omega^2T^2<24$ in the same sector. Using this extension
to other bodies needs either the shared-action premise or the actual
[reciprocal coupling tests](lean-verification-quantum-newton.md#104-a-final-momentum-test-for-a-nonlinear-lipschitz-spring)
(reading: translated-packet conditions). Equation (P2) also rules
out imposing (S) on **every** rescaling of this assembly. At fixed
$m,k,k_0$ the threshold grows as $R^2$, so no finite universal $s$
would work for all radii. To infer a common floor one must identify
at least one physically required stable assembly, or a class with
bounded thresholds, independently of the desired action.

### 6.3 Varying Planck's constant on the four-dimensional Wilson theory

There are two different infima in the proposed identification. In a
family of theories with trial reduced action $s$ and physical Planck
constant $h_P=2\pi s$, let $\Delta(s)$ be the infimum of excitation
energies **within** a selected vacuum. Let $s_{\min}$ be the infimum
of the positive $s$ admitted by a common dynamical requirement
**across** the family. The classical branch must be tested separately.
We can compute how the first infimum scales, including a collapse
result independent of the unresolved sign of the edge. A stability
condition connecting the two infima is developed below.

**Which family?** Fix one pure $SU(3)$ Wilson history, an admitted
increasing sequence of periods, its common convergent subsequence and
one selected vacuum as in the
[existence statement and its review scope](mass-gap-obligations-lattice.md#6-t4-existence)
(reading: statements and normalization). Work in the reference
length unit of that hierarchy. Denote the dimensionless nonnegative
time generator by $D$ and its normalized vacuum by $\Omega$.
Write $d=\inf\sigma(D|_{\Omega^\perp})$. The vacuum line is the
kernel. The nonconstant centred stress-trace correlation proves the
complement is nonzero, so $0\le d<\infty$. Strict positivity is open.

Let $b>0$ be a fixed physical length, spanning a distance $r$ in
the hierarchy. One reference length then equals $b/r$ physically.
A physical Euclidean translation by length $u$ is
$\exp[-urD/b]$. Equivalently a duration $u/c$ uses the physical
Hamiltonian $H_{s,r}$ with zero vacuum energy, where
$$
 H_{s,r}=\frac{s c r}{b}D,\qquad
 \Delta(s,r)=\frac{s c r}{b}d,\qquad
 M_{\rm gap}(s,r)=\frac{s r}{b c}d .                             \tag{P7}
$$
This is a construction by dilation of the **same** solution.
On each row the physical lattice spacing and period are respectively
$a_N b/r$ and $R_j b/r$, with the same Wilson weights. At each fixed
$s,r$ take the full cutoff limit at fixed period, then the common
volume subsequence and the selected character. Only afterwards vary
$s,r$. No spectral limit of a finite-box first eigenvalue was used.

*Fixed transmuted inverse length.* Keep $r$ fixed as $s\downarrow0$.
Both the energy gap and the mass in mass units vanish linearly if
$d>0$, and are already zero if $d=0$. The inverse correlation
length $rd/b$ is unchanged. Every normalized spectral distribution
for a fixed vector is pushed forward by the same energy scaling.
It converges weakly to a point mass at zero. Time phases at a fixed
physical duration are unchanged because the generator there is
$H_{s,r}/s$. This is an exact family of assignments of physical units.
Its dimensionless coupling is fixed, so the corresponding classical
coupling squared grows like $1/s$.

*Fixed classical coupling at a physical length.* The Euclidean weight
contains the product $s g_{\rm cl}^2$ in four dimensions.
[November manuscript, p. 12 and §3.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=12)
(reading: semiclassical convention and Wilson density). At the bare
level $\beta=6/(s g_{\rm cl,bare}^2)$ in the usual fundamental
convention. Varying $s$ at fixed cutoff and fixed bare classical
coefficient changes the Wilson weight. That operation alone need not
stay on the matched history.

Instead fix the **renormalized** classical coefficient at length $b$.
Use the position-scheme measurement $g_X(r)$ of the chosen hierarchy.
The [measured coupling and its calibration](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/PerturbativeMatching/Measurement.lean#L18-L29)
and [one-loop convention](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/FormalConversion.lean#L12-L22)
(reading: definitions including the triangle in FrameCalibration)
give $2 b_X g_X(r)^2\log(1/r)\to1$ and eventual positivity.
In the defining representation the scalar product is
$-\operatorname{tr}(XY)/3$. Since
$\operatorname{tr}_{\rm ad}(\operatorname{ad} X\operatorname{ad} Y)
=6\operatorname{tr}(XY)$, $C_A=18$ in this metric. Thus
$b_X=11C_A/(48\pi^2)=6 b_0$, where $b_0=11/(16\pi^2)$.
Use $6 g_X^2$ for the squared coupling expressed with the standard
generator normalization. This constant conversion stays in the
position scheme. It asserts no identification with a conventional
subtraction scheme. [November manuscript, Theorem 71.1, p. 594](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=594)
(reading: selected history, measuring frames and scale law).

Fix $G>0$ with units inverse action and parameterize by small $r$:
$$
 s(r)=6g_X(r)^2/G,\qquad
 s(r)G\log(1/r)\longrightarrow\frac{8\pi^2}{11}.
                                                                    \tag{P8}
$$
This avoids assuming strict monotonicity or invertibility of a measured
coupling. At length $b$ every member has the same $G$. On this family
$s(r)\to0$, and (P7) gives
$$
 \Delta(s(r),r)=\frac{s(r)c}{b}\,d\,
   \exp\!\left[-\frac{8\pi^2/11+o(1)}{s(r)G}\right].              \tag{P9}
$$
Thus the edge in energy, mass **and inverse length** goes to zero
faster than every power of the dimensionless parameter $sG$ in fixed
units. For $d>0$ the log slope
$sG\log[sc/(b\Delta)]$ tends to $8\pi^2/11$.
The unknown $d$ survives as an exact prefactor of $r$ in (P7).
No perturbative approximation to the spectral gap is asserted.
One-loop running fixes the logarithmic scale, not a relative
$1+o(1)$ error on the exponential without its exponent correction.

These statements are about a specified route to $s=0$. They give
neither solution uniqueness nor a classical gauge field at $s=0$.
In particular, if $d>0$, positivity of the gap for each individual
member of this family admits arbitrarily small positive $s$. If
$d=0$, a positive action alone has failed to open that gap. To force
an excluded interval in $s$ one needs an additional requirement
uniform in physical units. Keeping a frequency threshold or an
energy threshold fixed makes different demands.

### 6.4 The spectral meaning of release of a support

Let $H\ge0$ have just the vacuum line at zero. Couple a scalar
displacement $y$ with stiffness $K>0$ to a bounded self-adjoint
force $F$ of vacuum mean zero. The internal Hamiltonian at fixed
displacement is $H-yF+Ky^2/2$. This gives the force exerted on the
support by differentiating the same interaction that perturbs the
internal state. The support may be taken as a relative degree of
freedom, with any free overall centre of mass removed. Giving it the
kinetic term $-s^2\partial_y^2/(2M)$ and sending $M\to\infty$ gives
the same energy infimum as minimizing over $y$: the lower bound is
pointwise in $y$, and a narrow packet times an arbitrarily accurate
internal trial vector gives the upper bound. No internal ground
eigenvector at nonzero $y$ is needed.

Call the centred state energetically stable if allowing displacement
does not lower the infimum below zero. This weaker form of the test
in §6.1 has an exact variational criterion. Minimize the quadratic
polynomial in $y$ for each normalized form-domain vector $\psi$:
$$
 |\langle F\rangle_\psi|^2\le 2K\langle H\rangle_\psi
                    \quad\text{for all such }\psi.                \tag{P10}
$$
A strict uniform margin implies concentration of the support for
near-minimizers. A violation supplies lower-energy states after
release. This energy comparison alone makes no claim about the time
needed to reach them. In particular a strict inequality for the
energy infimum is not itself a real-time decay theorem.

Put $v=F\Omega$. Applying (P10) to the normalized
$\Omega+t\chi$ with $\chi\perp\Omega$, varying its phase and letting
$t\to0$ gives the necessary bound
$$
 K\ge 2\sup_{\chi\perp\Omega}
      \frac{|\langle\chi,v\rangle|^2}{\langle\chi,H\chi\rangle}
   =2\|H^{-1/2}_{\perp}v\|^2 .                                  \tag{P11}
$$
The supremum is over nonzero form vectors. The equality includes
infinity by restricting to spectral intervals $[1/n,n]$ and then
exhausting. For $F=|v\rangle\langle\Omega|+|\Omega\rangle\langle v|$
this is also sufficient: write $\psi=z\Omega+\chi$ and use
$|\langle F\rangle|\le2|z||\langle v,\chi\rangle|$.
The [inverse-moment comparison](finiteness-half-flowed-susceptibility.md#variational-bound-and-intensive-susceptibility)
(reading: spectral bounds and countermodel) explains why one such
force can miss the bottom of the spectrum.

**All forces and the physical gap.** For the selected Wilson vacuum
let $\mathcal A$ be the unital norm-closed operator algebra with
adjoints generated by bounded insertions in positive Euclidean time
slabs of arbitrary finite width, including the empty slabs. Test all
centred self-adjoint $F\in\mathcal A$ with $\|F\|\le f$, for a fixed
force $f>0$. Then
$$
 \boxed{\text{(P10) for this force class}\quad\Longleftrightarrow\quad
            \Delta\ge 2f^2/K .}                                 \tag{P12}
$$
Here $\Delta$ is the energy gap of $H=H_{s,r}$ and the order of the
Wilson limits is that of (P7). For sufficiency, if
$\psi=z\Omega+\chi$, the difference of the two rank-one state
projections has eigenvalues $\pm\|\chi\|$ on their two-dimensional
span when independent. Thus $|\langle F\rangle_\psi|\le2f\|\chi\|$.
Apply $H\ge\Delta(1-|\Omega\rangle\langle\Omega|)$.

For necessity take a unit vector $v\perp\Omega$ in the centred span
of positive-time words. There is a bounded slab combination $A$ with
$A\Omega=v$. These vectors span densely in the vacuum complement.
For $u>0$ put $E_u=e^{-uD}$. The self-adjoint elements
$A E_u+E_u A^*$ converge strongly to
$|v\rangle\langle\Omega|+|\Omega\rangle\langle v|$ as $u\to\infty$,
using just the vacuum kernel and spectral calculus. Clip to $[-1,1]$
by continuous functional calculus. This preserves the strong limit
by uniform polynomial approximation on $[-2\|A\|,2\|A\|]$.
Subtract the vacuum mean $m_u$ of the clipped operator, divide by
$1+|m_u|$ and multiply by $f$. Since $m_u\to0$, (P10) passes to
the flip of strength $f$. Vary $v$ through the dense span in the
first inequality of (P11) to get $K\langle\chi,H\chi\rangle
\ge2f^2\|\chi\|^2$ on the complement, as required.
[November manuscript, Lemma 42.1, §44.1 and Theorem 46.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=378)
(reading: slab action and adjoints, passage to characters on p. 382,
ground uniqueness and density on pp. 389–391).

Equation (P12) is a reformulation of the full spectral obligation.
It does not independently justify stability for this class. The
force can range over increasingly long time slabs and arbitrary
spatial supports. Restricting to a fixed local coupling, or to a
single time slice, loses this proof. If $d>0$ and $r$ is fixed, the
admitted actions under this extra stability law are exactly
$s\ge 2bf^2/(Kcrd)$. On (P8) a fixed $f,K$ also excludes sufficiently
small $s$, without any monotonicity assumption. If the class permits
$f$ to shrink, the conclusion can change. A force in (P12) is an
added coupling to a gauge-invariant observable. The operator whose
gap appears there is still that of the unperturbed pure theory.

### 6.5 A test with one Wilson observable and fixed mechanical units

The force normalization in (P12) is consequential. We can calculate
the stability cost of a single stress-trace transition even if the
infrared edge is zero. We then test a bounded coupling without using
a vacuum projector.

**A finite positive-time insertion.** Use the centred Ward stress
trace $\Theta$ of the selected theory. Set $\ell_r=\log(1/r)$,
$0<r<1$, and $A=3\dim\mathfrak{su}(3)/\pi^4$. At one spatial
point its Euclidean two-point function satisfies
$C(r)\sim A r^{-8}\ell_r^{-2}$.
[Trace law](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L146-L197)
and [November manuscript, Proposition 92.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=750)
(reading: formal statement and separated trace calculation).
Let $I_r$ be the bounded insertion with this trace halfway through a
slab of width $r$, self-adjoint by reflection. Set
$$
 B_r=r^4\ell_r I_r,\qquad Y_r=B_r-E_r B_r E_r,\qquad
 v_r=Y_r\Omega=(1-E_r)B_r\Omega .
$$
Here $E_r=e^{-rD}$. Padding both sides removes zero energy on the
vacuum vector. The slabs have physical widths $b,3b$ under (P8).
They are operators on the reconstructed Hilbert space, with no
assertion of locality on a single time slice. Compare the
[time-averaged stress vector](mass-gap-obligations-lattice.md#a-physical-time-average-of-the-centered-stress-trace)
(reading: different smearing and normalization).

Let $d\mu_r(x)$ be the spectral measure of $rD$ on $B_r\Omega$.
Concatenating the slabs gives, for $t\ge0$,
$$
 \int e^{-tx}d\mu_r(x)=r^8\ell_r^2 C((1+t)r)
    \longrightarrow A(1+t)^{-8}.
$$
Hence $d\mu_r$ converges weakly to $A x^7 e^{-x}dx/7!$, by the
continuity theorem for Laplace transforms. The filter $(1-e^{-x})^2/x$
extends continuously by zero at the origin and is bounded. Thus
$$
\begin{aligned}
 \|v_r\|^2&\longrightarrow C_0=A(1-2\cdot2^{-8}+3^{-8}),\\
 \frac{s c}{b}\|H_{s,r}^{-1/2}v_r\|^2
   &\longrightarrow C_{-1}=\frac A7(1-2\cdot2^{-7}+3^{-7}).
\end{aligned}                                                       \tag{P13}
$$
In the second line use $H_{s,r}=(sc/b)rD$. Both constants are
strictly positive. For example, the normalized vector retains a
positive fraction in every window $[x_1sc/b,x_2sc/b]$ with
$0<x_1<x_2<\infty$. Its energy distribution collapses to zero at
fixed physical $b$ along (P8), while the energy in units $sc/b$
has a nontrivial limiting law. This probe is far above a possible
edge of order $scr/b$. It cannot prove the edge positive.

**A linear force and a family of continuous responses.** In length
units the Ward field has degree four. Converting to an energy density
multiplies by $sc$ and a force has the units of this density times
an area. Use $b^2$ for the area and take the difference of the two
padded readings. The resulting operator in force units is
$$
 X_r=b^2sc(r/b)^4(I_r-E_r I_r E_r)=\sigma_rY_r,\qquad
 \sigma_r=\frac{sc}{b^2\ell_r}\sim\frac{2b_0 Gc}{b^2}s^2 .        \tag{P14}
$$
The asymptotic uses (P8). This specifies a model interaction.
The trace is a scalar, so coupling to a scalar internal separation
is allowed. The units alone do not identify it with a force exerted
by Yang–Mills theory on an actual body.

First retain only vacuum transitions, $X_r^{\rm tr}=
|X_r\Omega\rangle\langle\Omega|+|\Omega\rangle\langle X_r\Omega|$.
This spectral selection is nonlocal. Use the same force scale $f_0>0$
and response law in every trial,
$$
 \varphi_p(z)=\operatorname{sgn}(z)\min(1,|z|^p),\qquad
 F_r=f_0\varphi_p(X_r^{\rm tr}/f_0),\qquad 0<p\le1.
$$
The function is dimensionless and continuous. The two nonzero
eigenvalues of $X_r^{\rm tr}$ are $\pm\sigma_r\|v_r\|$.
They eventually lie below the clipping scale in magnitude. Hence
$F_r$ is a flip with vacuum vector
$f_0^{1-p}\sigma_r^p\|v_r\|^{p-1}v_r$. By the exact criterion
(P11), the least stiffness that prevents energy lowering satisfies
$$
 K_{\rm crit}(r)\sim
 \frac{2b}{sc} f_0^{2-2p}\sigma_r^{2p} C_0^{p-1}C_{-1}.
                                                                    \tag{P15}
$$
For fixed classical coupling its power of $s$ is $4p-1$. Thus:

- A linear response ($p=1$) needs only order $s^3$ stiffness.
  Any fixed $K>0$ eventually suffices even as the energy gap vanishes.
- At $p=1/4$ the required stiffness tends to a finite positive
  value given by (P14)–(P15). The leading limit alone leaves equality
  to this value undecided at finite $r$.
- For $p<1/4$ any fixed stiffness fails for sufficiently small actions.
  The force itself tends to zero, but too slowly relative to the
  excitation scale. This is a genuine excluded interval for this
  stability requirement on the calibrated family.

At fixed $r$ with $v_r\ne0$, sending $s$ to zero in the same model
instead gives power $2p-1$. The physical normalization and the path
through theories are both needed to interpret an action threshold.

**Keeping the other transitions.** Replace the selected force by
$$
 \widehat F_r=f_0\big(\varphi_p(X_r/f_0)
       -\langle\Omega,\varphi_p(X_r/f_0)\Omega\rangle I\big).
$$
This bounded operator belongs to the slab algebra. The scalar term
balances the force at zero displacement. For $p<1/4$ the exclusion
still holds, without projecting out excited-to-excited transitions.
We prove the necessary bound only in this case.

Two estimates suffice. First $\langle v_r,rD v_r\rangle\le1024A$
eventually. Indeed $x(1-e^{-x})^2\le2e^{x/2}$ on $x\ge0$, and removing
a quarter of a slab on either side of the midpoint vector gives
$\int e^{x/2}d\mu_r(x)=r^8\ell_r^2 C(r/2)\to256A$ by the padding
identity. Second, for sufficiently small $r$,
$$
                    \langle\Omega,Y_r^4\Omega\rangle\le M_4<\infty.
                                                                    \tag{P16}
$$
This uses the **separated four-point** comparison in the November
manuscript, beyond the two-point input in (P13). Expand into sixteen
products. Their trace insertions are at distinct ordered times with
successive gaps $r,2r$ or $3r$. In the aligned measuring frame the
exact rescaled stress $r^4 T_{ab}$ has the three terms of (65.10).
Tracing kills the traceless free tensor, centering cancels the unit
and leaves $4d(1/r)$ times the centred scalar column, with
$d(1/r)=O(g_X(r)^2)$. The symbol $d(1/r)$ here is a frame coefficient,
unrelated to the spectral infimum $d$. Its order follows from the
Ward expansion and the even parity used in Proposition 92.1.
At each of the finite separated shapes the moments through degree
four of this column are bounded by Theorem 71.1, including the terms
from centering. Each $\ell_r g_X(r)^2$ is bounded. Summing the
sixteen absolute bounds proves (P16).
[November construction, (65.10), pp. 554–555](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=554),
[Theorem 71.1, pp. 594–595](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=594)
and [trace argument, pp. 750–752](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=751)
(reading: indicated passages). In particular we use neither
coincident-point moments nor an all-configuration real-time
four-point asymptotic.

Take $l^2=C_0/8$, $U^2\ge\max(l^2,8M_4/C_0)$. The vacuum spectral
law of $Y_r$ has second moment at least $C_0/2$ eventually. Its parts
$|Y_r|<l$ and $|Y_r|>U$ each contribute at most $C_0/8$ to that
moment. On the remaining interval the response is unclipped for
small $r$. Since $Y_r\Omega=v_r\perp\Omega$ and $z\varphi_p(z)\ge0$,
$$
 |\langle v_r,\widehat F_r\Omega\rangle|
 \ge f_0^{1-p}\sigma_r^p U^{p-1}C_0/4 .
$$
Use $\chi=v_r$ in (P11). Stability requires
$$
 K\ge \frac{2b}{1024 A sc}
          \left(f_0^{1-p}\sigma_r^p U^{p-1}C_0/4\right)^2 .       \tag{P17}
$$
This diverges for $0<p<1/4$. The same lower estimate for $p>1/4$
tends to zero and proves no stability. The sufficiency for the
linear coupling in (P15) uses the vacuum transition restriction.
No regularity principle here forces a body to have the large small-input
gain of $p<1/4$. The linear test is a counterexample to identifying
gap collapse by itself with instability of every fixed coupling.

**A two-sided bound without a vacuum projection.** There is another
way to specify a force with all transitions present and a controlled
upper cost. It changes the calibration, so it does not decide the
linear case of (P17). Clip the original midpoint insertion at a fixed
multiple of its vacuum root mean square, *before* taking the time
difference. With $m_2=\|B_r\Omega\|^2$, put
$$
 \begin{aligned}
 w_r&=\sigma_r\sqrt{m_2},\qquad Q_r=B_r/\sqrt{m_2},\qquad
 R_r=\operatorname{clip}_{[-J,J]}(Q_r),\\
 g_r&=f_0^{1-p}w_r^p,\qquad
 F_r^{\rm cap}=g_r(R_r-E_r R_r E_r).
 \end{aligned}
$$
This uses the vacuum only for one scalar calibration. It acts on the
full Hilbert space, and the same $J$ works for all sufficiently small
$r$. For $p=1$ the response is linear up to the moving cap $Jw_r$.
For $p=0$ the output scale is held fixed irrespective of the incoming
width. This latter rule has unbounded gain as $s$ decreases.

Let $K_{\rm cap}$ be the infimum of stiffnesses satisfying (P10) for
this force. With $c_0^2=C_0/(2A)$, for sufficiently large fixed $J$,
$$
 \frac{c_0^4}{4096}\,\frac{b g_r^2}{sc}
 \le K_{\rm cap}\le 8 J^2\frac{b g_r^2}{sc}.                    \tag{P18}
$$
For the upper bound, $\langle F_r^{\rm cap}\rangle_\psi$ is a
difference of two quadratic forms on $\psi,E_r\psi$. Thus its
magnitude is bounded by $2Jg_r\|(1-E_r)\psi\|$. By
$(1-e^{-x})^2\le x$ this gives (P10) at the displayed upper cost
on **every** form vector, without any gap input. For the lower bound,
the same separated comparison as in (P16) gives
$\langle Q_r^4\rangle_\Omega\le M$ eventually since $m_2\to A>0$.
Choose $J\ge2\sqrt M/c_0$. Then
$\|(R_r-Q_r)\Omega\|\le\sqrt M/J$.
Use $\chi=(1-E_r)Q_r\Omega=v_r/\sqrt{m_2}$. Its norm is at least
$c_0$ eventually by (P13) and
$\langle\chi,rD\chi\rangle\le2048$ by the estimate preceding (P16).
Thus $|\langle\chi,F_r^{\rm cap}\Omega\rangle|\ge g_r c_0^2/2$.
Equation (P11) gives (P18).

The exponent $4p-1$ is therefore sharp for this class of forces
on the selected Wilson theory. The requirement concerns **exact**
energetic stability at each trial action. Even when $0<p<1/4$ and
the required stiffness diverges, the energy gained by releasing a
support of fixed stiffness $K$ is at most
$\|F_r^{\rm cap}\|^2/(2K)\le2J^2 g_r^2/K\to0$. Allowing any fixed
positive energy tolerance eventually accepts these trials.

At $p=0$ there is a different result. Rotate $\chi$ by a scalar
phase to make its force matrix element with the vacuum real. Take
$\psi=(\Omega\pm\chi/\|\chi\|)/\sqrt2$, choosing the sign that
maximizes the absolute force mean. The larger absolute mean is at
least $f_0 c_0/2$, using
$|\langle\chi,F_r^{\rm cap}\Omega\rangle|
\ge f_0\|\chi\|(\|\chi\|-c_0/2)$.
The energy is at most $1024sc/(b c_0^2)$. Optimizing $y$ proves a
release gain at least
$$
 \frac{f_0^2 c_0^2}{8K}-\frac{1024sc}{b c_0^2}.
$$
A fixed small tolerance can then exclude $s\to0$, at the price of
the fixed output force normalization. The distinction between
these two limits is the physical content of the calibration test.

### 6.6 What would decide the full linear stress coupling?

Take the actual $X_r$ of (P14), without a projector, a cap or a
power response. The vacuum vector is still $\sigma_r v_r$, so (P15)
at $p=1$ gives a necessary lower bound of order $s^3$. For the
all-state test there is a sharp criterion in terms of **one operator
norm at a time**. Write $K_{\rm lin}(r)$ for the least stiffness
in (P10) with $F=X_r$. On the whole small-$r$ family (P8),
$$
 \begin{aligned}
 K_{\rm lin}(r)=O(1)&\quad\Longleftrightarrow\quad
                  r^4\|I_r\|=O(\sqrt{\ell_r}),\\
 K_{\rm lin}(r)\to0&\quad\Longleftrightarrow\quad
                  r^4\|I_r\|=o(\sqrt{\ell_r}).
 \end{aligned}                                                    \tag{P19}
$$
This criterion concerns the unperturbed selected theory. It does
not assume any mass gap. In particular a divergence of
$r^4\|I_r\|/\sqrt{\ell_r}$ along a sequence defeats uniform stability,
even though the vacuum-transition cost tends to zero.

*Proof.* Set $Z_r=r^4(I_r-I_{3r})$ and let $W_r$ be the supremum
of $|\langle Z_r\rangle_\psi|/\sqrt{\langle rD\rangle_\psi}$ over
unit form vectors of positive energy. The vacuum has zero numerator.
Since $X_r=sc Z_r/b^2$, (P10) gives
$$
 K_{\rm lin}(r)=\frac{sc}{2b^3}W_r^2,\qquad
 W_r\le 2 r^4\|I_r\| .
$$
The inequality follows by the quadratic-form difference argument
of (P18). For the converse use the exact placement rule
$E_t I_u E_t=I_{u+2t}$. With $t=r/3$,
$$
 t^4(I_r-I_{5r/3})=E_t Z_t E_t,\qquad
 \|E_t Z_t E_t\|\le W_t/\sqrt{2e}.
$$
Indeed, test the form on $E_t\psi$ and use
$\|(tD)^{1/2}E_t\|\le1/\sqrt{2e}$ and contractivity. The norm
follows by self-adjointness. Let $r_j=(5/3)^j r$ and stop at the
first $N$ with $r_N\ge r_0$ for a fixed sufficiently small
$r_0>0$. Telescoping gives
$$
 r^4\|I_r\|\le r^4\|I_{r_0}\|+
    \frac{81}{\sqrt{2e}}\sum_{j=0}^{N-1}(3/5)^{4j}W_{r_j/3}.
$$
Here $\|I_{r_N}\|\le\|I_{r_0}\|$ by padding. Since
$s(r)\ell_r$ tends to a finite positive constant, a bounded
stiffness gives $W_r=O(\sqrt{\ell_r})$ and a vanishing one gives
little-oh. The sum preserves both estimates by geometric summability
and $\ell_{r_j/3}\le\ell_r+\log 3$ (choose $r_0$ within the
bounded tail). This proves (P19). $\square$

On a fixed hierarchy with $r$ held fixed instead, the same finite
$W_r$ gives $K_{\rm lin}=O(s)$ directly. In the varying-$r$ case
the [short-slab estimate, Lemma 72.1, pp. 609–615](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=610)
(reading: (72.1)–(72.2), scale and terminal costs) gives a power
of the logarithm for bounded measuring-frame coefficients on the
chosen meshes. Even using the $O(1/\ell_r)$ trace coefficient at
comparable scales, a bound with an unspecified power does not certify
the required half power. An estimate on sparse meshes would also
need control of intermediate radii. One may equivalently bound
$\|I_r\psi\|^2$ relative to $\|\psi\|^2$ on the dense positive-time
word span. Both are given by separated correlations with the two
additional insertions and padding in the numerator. The constants
must work for all linear combinations there. A fourth vacuum moment
alone does not give that relative bound.

## 7. Consequence for STATE

The stability threshold and the classical displaced solution are
reached for the mechanical model. The action question is narrowed
to justifying a restriction on the allowed change of internal
configuration or binding energy when a centre is released. Newton's
conservation of the total motion permits both outcomes. A claim for
gravity would also have to treat forces that scale with the source
masses instead of the fixed springs in (P1).

The Wilson calculation determines the collapse law along (P8) and
the stiffness exponent for a vacuum transition and for the full
operator with a specified moving cap. It leaves the positive
physical gap where it was. The bound for all forces in (P12) is
equivalent to that gap estimate. The next sharper test is to bound
the midpoint stress slab by the square root of the logarithm in (P19),
including all excited-state matrix elements. The
coupling must be justified independently of the stability it is meant
to explain. Neither a physical value of $\hbar$ nor a universal lower
bound follows from the present hypotheses.
