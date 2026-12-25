# Gauge spectral limits: finite lattices, coupling sets and the continuum target


The November pure-gauge construction (T4) fixes one four-dimensional
Wilson history per compact matrix gauge group with simple Lie algebra.
It removes the cutoff at fixed physical volume and extracts one
infinite-volume subsequence for the whole hierarchy from each strictly
increasing sequence of allowed volumes. A selected vacuum sector gives
a Wightman theory with the field content and verification scope in §6.
Uniqueness across limits and the physical mass gap remain open.
For a source on just one spatial slice, §4b gives two constructions
and a sufficient bound on the change of a single transfer trace.
That scalar estimate remains open on the Wilson history.

T1 gives a unique physical vacuum and positive gap on each finite
Kogut--Susskind (KS) lattice. T2 gives an existential volume-uniform
strong-coupling bound for KS. T2′ asks for a positive full-link volume
liminf at every fixed bare coupling. T3 asks for finite positive
physical gap scaling and spectral transfer along the Wilson history
into the selected vacuum. The lattice energy unit is $\hbar c/a$.
A tensor pole gives a continuum upper bound. The same tensor
correlators can coexist with a smaller gap, including zero (§4b).

## 1. The finite-lattice Hamiltonian

Let $G$ be a compact connected simple Lie group with Lie algebra basis
$T^a$ normalized by $\operatorname{tr}T^aT^b=\tfrac12\delta^{ab}$ in a
fixed faithful representation (for $SU(N)$ the fundamental). Let
$\Lambda=(a\mathbb Z/N_sa\mathbb Z)^3$ be the periodic spatial lattice with
spacing $a$, side $L=N_sa$, link set $\mathcal E$ and plaquette set
$\mathcal P$; $|\mathcal E|=3N_s^3$, $|\mathcal P|=3N_s^3$. The Hilbert space
is $\mathcal H=L^2(G^{\mathcal E},\mathrm{Haar}^{\otimes\mathcal E})$. On
the copy of $G$ attached to a link $\ell$, the electric field components
$E^a_\ell$ are $-i$ times the left-invariant vector fields, and
$\sum_a(E^a_\ell)^2=-\Delta_\ell$ is the Laplace--Beltrami operator of the
bi-invariant metric, whose eigenvalues on the Peter--Weyl blocks are the
quadratic Casimirs $C_2(R)$ with multiplicity $(\dim R)^2$. The
Kogut--Susskind Hamiltonian (Phys. Rev. D 11 (1975) 395, metadata) in the
convention used here is

$$H=\frac{\hbar c}{a}\Big[\frac{g^2}{2}\sum_{\ell\in\mathcal E}(-\Delta_\ell)
+\frac{2}{g^2}\sum_{p\in\mathcal P}\big(N-\operatorname{Re}\operatorname{tr}U_p\big)\Big]
=\frac{\hbar c}{a}\,\big[g^2K+g^{-2}V\big],$$

Here the plaquette trace constant $N$ is the faithful representation dimension (the colour $N$ for $SU(N)$), distinct from the number $N_s$ of sites per side. The scaled operators are $K=\tfrac12\sum_\ell(-\Delta_\ell)$ and $V=2\sum_p(N-\operatorname{Re}\operatorname{tr}U_p)$.
With $g$ dimensionless, $U_p$ the ordered product of the four link
variables around $p$, and $K$, $V$ the dimensionless electric and magnetic
operators. Other conventions rescale $g^2$ by a fixed number. The
dimensionless spectrum of $aH/(\hbar c)$ depends on $g$, $N_s$ and $G$ only:

$$\Delta_{a,L}=\frac{\hbar c}{a}\,\delta(g;N_s,G).$$

Gauge transformations $\gamma:\Lambda\to G$ act by
$(\mathcal V_\gamma\psi)(U)=\psi(\gamma_xU_\ell\gamma_y^{-1})$ for
$\ell=(x,y)$; they are unitary, commute with $H$ (the Laplacian is
bi-invariant and $\operatorname{tr}U_p$ is conjugation invariant) and
preserve positivity of functions. The physical space $\mathcal H_{\rm phys}$
is the joint fixed space (Gauss's law).

### SU(3) group factors

In this normalization $N=3$, $\dim SU(3)=8$,
$C_2(R_{\rm f})=4/3$, $C_2(\mathrm{adj})=3$ and
$Z(SU(3))=\mathbb Z_3$. The fundamental trace has
$\operatorname{tr}1=3$, so each magnetic plaquette term satisfies
$\|w_p\|\le12\hbar c/(ag^2)$. The
[strong-coupling proof](strong-coupling-uniform-gap.md),
[variational upper bounds](lattice-gap-upper-bounds.md),
[locality estimate](lieb-robinson-kogut-susskind.md) and
[vacuum identities](ground-state-measure-transfer.md) give their
specializations beside the corresponding hypotheses and proofs.
The [blocking comparison](blocking-criterion-monotone.md),
[central holonomies](torus-valley-potential.md#4-saturation-and-central-holonomies)
and [free colour-species cancellation](finiteness-half-flowed-susceptibility.md#the-bound-and-coupling-cancellation)
retain different geometries, sectors and approximation assumptions.

## 2. T1: every finite lattice has a gap above a unique physical ground state

**Theorem 1.** For every $a>0$, $N_s\ge2$, $g>0$ and $G$ as above:

1. $H$ is self-adjoint, bounded below, and has compact resolvent; its
   spectrum is a sequence $E_0\lt E_1\lt \cdots\to\infty$ of eigenvalues of
   finite multiplicity.
2. $E_0$ is simple with a strictly positive eigenfunction $\psi_0$, so
   $\Delta_{a,L}=E_1-E_0\gt 0$.
3. $\psi_0\in\mathcal H_{\rm phys}$, $\mathcal H_{\rm phys}$ reduces $H$,
   and the physical gap satisfies $\Delta^{\rm phys} _{a,L}\ge\Delta_{a,L}\gt 0$.

*Proof.* (1) $-\Delta_\ell$ is essentially self-adjoint on
$C^\infty(G)$, nonnegative, with compact resolvent, since $G$ is a compact
manifold and Peter--Weyl gives the eigenvalues $C_2(R)$ with finite
multiplicities and $C_2(R)\to\infty$ along any enumeration of irreducible
representations. $K=\tfrac12\sum_\ell(-\Delta_\ell)$ acts on the finite tensor
product with eigenvalues $\tfrac12\sum_\ell C_2(R_\ell)$; for each bound $E$ only
finitely many assignments $\ell\mapsto R_\ell$ have $\sum_\ell C_2(R_\ell)\le E$,
so $K$ has compact resolvent. $V$ is multiplication by a continuous
function with $0\le V\le4N|\mathcal P|$, hence bounded, and a bounded
perturbation of an operator with compact resolvent has compact resolvent
by the resolvent identity
$(H-z)^{-1}=(H_0-z)^{-1}[1+(g^{-2}V)(H_0-z)^{-1}]^{-1}$ for $z$ far in the
negative axis. Discreteness with finite multiplicities and
$E_n\to\infty$ follow, and $E_0$ is an eigenvalue.

(2) The heat kernel of $-\Delta$ on a compact connected Riemannian manifold
is strictly positive for $t>0$ (standard, from the strong maximum
principle or the Peter--Weyl expansion; metadata level), so the kernel of
$e^{-tK}$ on $G^{\mathcal E}$, a product of strictly positive kernels, is
strictly positive. With Brownian motion $X_t$ on $G^{\mathcal E}$ generated
by $-K$ (time rescaled by $g^2\hbar c/a$), the Feynman--Kac formula gives

$$(e^{-tH}\psi)(U)=\mathbb E^U\Big[\exp\Big(-\frac{\hbar c}{ag^2}\int_0^tV(X_s)\,ds\Big)\psi(X_t)\Big],$$

valid because $V$ is bounded and continuous. For $\psi\ge0$, $\psi\ne0$,
the weight is at least $e^{-t\hbar c\cdot4N|\mathcal P|/(ag^2)}>0$ and the law
of $X_t$ has a strictly positive density, so $(e^{-tH}\psi)(U)>0$ for
every $U$: $e^{-tH}$ is positivity improving. Reed--Simon IV, Theorem
XIII.44 (metadata; number corroborated as in B78) then gives that $E_0$ is
simple with $\psi_0>0$ almost everywhere, and $E_1>E_0$ because $E_1$ is
the next eigenvalue of a discrete spectrum.

(3) $\mathcal V_\gamma\psi_0$ is a normalized eigenfunction for $E_0$,
hence $\mathcal V_\gamma\psi_0=c(\gamma)\psi_0$ with $|c|=1$; both
functions are positive, so $c(\gamma)=1$ and $\psi_0\in\mathcal H_{\rm phys}$.
The projection $P=\int\prod_x d\gamma_x\,\mathcal V_\gamma$ onto
$\mathcal H_{\rm phys}$ commutes with $(H-z)^{-1}$, so $\mathcal H_{\rm phys}$
reduces $H$ and the restricted operator has compact resolvent, ground
state $\psi_0$, and next eigenvalue at least $E_1$. $\square$

Theorem 1 defines the object whose limits the conjecture is about. It
proves nothing about those limits: $\Delta_{a,L}$ is $\hbar c/a$ times a
number that may tend to zero as $N_s\to\infty$ or as $g\to0$.

## 3. T2: strong coupling, and why volume uniformity is the whole difficulty

At $g\to\infty$ the operator $g^2K$ dominates. Its ground state is the
constant function, with eigenvalue $0$, and its excitations are link
representations. Gauge invariance excludes a single excited link: the
lowest physical excitation of $K$ for a periodic $SU(N)$ lattice with
side at least four is a four-link plaquette loop in the fundamental representation,
with electric energy $4\cdot\tfrac12C_2(R_{\min})\,g^2\hbar c/a=2C_2(R_{\min})g^2\hbar c/a$;
for $SU(N)$, $C_2(\text{fund})=(N^2-1)/(2N)$. So the unperturbed physical
gap is

$$\gamma_{\rm phys}(g)=2C_2(R_{\min})\,g^2\,\frac{\hbar c}{a},$$

uniform in the side length under this restriction. At shorter periodic
sides winding cycles can be shorter; nonabelian networks can also branch.

**The naive bound fails.** The magnetic term satisfies
$0\le g^{-2}V\le4N|\mathcal P|g^{-2}$ in operator norm, so positivity and min–max give $\Delta^{\rm phys}\ge\gamma_{\rm phys}-\Vert g^{-2}V\Vert \hbar c/a =(2C_2g^2-4N|\mathcal P|g^{-2})\hbar c/a$, positive only when
$g^4\gt 2N|\mathcal P|/C_2$. The bound is extensive in the volume and useless
as $N_s\to\infty$. Volume uniformity therefore requires using that $V$ is a
sum of $|\mathcal P|$ terms each of norm at most $4N g^{-2}$ and each
acting on four links: locality, not smallness of the norm.

**What is established.** Osterwalder and Seiler (Ann. Phys. 110 (1978)
440; abstract, B78) prove for the Euclidean lattice theory with any
compact gauge group, at sufficiently strong coupling, reflection
positivity, the existence of the infinite-volume limit and Wilson's
confinement bound by a cluster expansion; exponential clustering of
gauge-invariant correlations uniform in the volume, that is a mass gap of
the transfer matrix in units of $1/a$, is the standard consequence of the
same expansion (not read at section level). Hamiltonian versions rest on
gap-stability theorems for local perturbations of commuting,
frustration-free Hamiltonians (Yarotsky, Commun. Math. Phys. 261 (2005)
799; Bravyi--Hastings--Michalakis, J. Math. Phys. 51 (2010) 093512; both
metadata): $g^2K$ is a sum of commuting link terms with a product ground
state and a uniform local gap, and $g^{-2}V$ is a sum of bounded local
terms. Yarotsky permits the infinite-dimensional local spaces and the relevant
bounded perturbation. The full hypothesis check, with existential
constants, is in [the strong-coupling note](strong-coupling-uniform-gap.md).
The finite-volume physical loop estimate above does not itself give a
volume-uniform threshold.

## 4. Coupling sets, finite volume and spectral limits

Define, for the Kogut--Susskind Hamiltonian of
this note, with gauge group
$G$, lattice spacing $a$ and $N_s$ sites per side,

$$c(g)=\liminf_{N_s\to\infty}\delta(g;N_s,G),\qquad
\mathcal G=\{g>0:\ c(g)>0\},\qquad
\Delta_{a,L}=\frac{\hbar c}{a}\delta(g;N_s,G),\quad L=aN_s.$$

Here $c(g)$ is a dimensionless lower-gap function; the constant $c$ in
$\hbar c/a$ is the speed of light. The volume limit is taken at fixed
$a$ and $g$. To retain the obligations map's convention, $\delta$ is
the gap on the **full link Hilbert space**. Its restriction to the
Gauss-law space has a gap $\delta^{\rm phys}\ge\delta$; closing of
$\delta$ need not even close $\delta^{\rm phys}$. An analogous gapped
set can be defined using $\delta^{\rm phys}$, but the two sets have not
been identified here.

T1 gives positivity at every finite volume and T2 gives
$[g_0(G),\infty)\subset\mathcal G$. T2′ asks whether $c(g)\gt 0$ at
every fixed bare $g\gt 0$, equivalently $\mathcal G=(0,\infty)$.
The Wilson construction in §6 fixes a cutoff trajectory and supplies
its own bare couplings, which may depend on both cutoff and volume.
For that history one can ask for lower bounds on its physical Wilson
transfer gap as the allowed volumes grow at a fixed cutoff. A
fixed-coupling volume liminf along the history requires that
the coupling be held fixed for the volumes in question. The KS
question ranges over all fixed bare couplings on the full link space
and would require a separate operator and sector comparison.

Proposition 1 proves finite-volume continuity.
Proposition 2 identifies the slowest temporal correlation decay with
the spectral threshold **assuming a specified limiting vacuum theory**;
it does not identify that threshold with $c(g)$. Global openness and
closedness of $\mathcal G$ remain open. If openness is established,
closedness and the known nonemptiness would imply T2′ by connectedness.
This is a sufficient route to a lattice statement, not an equivalence
with the continuum mass-gap conjecture or with phase-transition absence.

### 4a. Finite-volume continuity

**Proposition 1.** For fixed $a$, $N_s\ge2$ and a nontrivial compact connected Lie group $G$,
the map $g\mapsto\delta(g;N_s,G)$ is continuous and strictly positive
on $(0,\infty)$, and locally piecewise real-analytic. The same holds
for the physical gap.

*Proof.* Write

$$h(g):=\frac{aH(g)}{\hbar c}=\frac{g^2}{2}K_0+\frac{2}{g^2}V_0,$$

with $K_0=\sum_\ell(-\Delta_\ell)\ge0$ having compact resolvent and
$V_0=\sum_p(N-\operatorname{Re}\operatorname{tr}U_p)$ bounded, with
$0\le V_0\le2N|\mathcal P|$ for $SU(N)$ in the fundamental
representation. For a general compact connected group, use the fixed
faithful representation and replace $N$ by its dimension. In a complex
neighbourhood of any $g>0$, this is a holomorphic family of type (A)
on the common domain $D(K_0)$. For real $g$ it is self-adjoint with compact
resolvent. The local analytic eigenvalue-branch theorem for a
self-adjoint analytic family (Kato/Rellich analytic perturbation theory,
standard theorem used here) supplies finitely many real-analytic
branches in an isolated spectral cluster. The ground branch is simple
by T1. In a neighbourhood of each $g$, the first excited eigenvalue is
the minimum of the finitely many branches in its cluster, hence
continuous. Distinct analytic branches have isolated crossings locally;
identically coincident branches do not affect this conclusion. Thus
the gap is locally piecewise analytic and continuous. T1 supplies its
strict positivity. The gauge projection reduces both $K_0$ and $V_0$, so
the same argument applies on the fixed physical subspace. $\square$

**Correction (2026-10-02).** The original min--max explanation did not
prove continuity: an infimum over subspaces of continuous functions
need not be continuous. The analytic-branch argument above replaces it;
no simplicity of the first excited eigenvalue is assumed.

Finite-volume positivity supplies no positive volume-uniform lower
bound. In particular $c(g)$ need not be continuous, and no regularity of
$\mathcal G$ follows just from Proposition 1.

### 4b. Spectral limits and surviving weight

If $c(g)=0$, then $\delta(g;N_s,G)\to0$ along a subsequence of volumes.
To diagnose the corresponding correlation length at fixed lattice
spacing and coupling, assume a limiting vacuum representation of
the local gauge-invariant observable algebra, with cyclic vacuum
$\Omega$, nonnegative dimensionless Hamiltonian $h_\infty$, and
$\ker h_\infty=\mathbb C\Omega$. The physical time generator is
$H_\infty=(\hbar c/a)h_\infty$. Existence of this representation and
convergence of the relevant correlators are extra hypotheses here.

For each bounded local gauge-invariant observable $A$, set
$A_0=A-\langle\Omega,A\Omega\rangle I$ and define its finite positive
spectral measure and temporal connected autocorrelation by

$$\mu_A(B)=\langle A_0\Omega,\mathbf1_B(h_\infty)A_0\Omega\rangle,
\qquad C_A(s)=\int_{[0,\infty)}e^{-s\lambda}\,d\mu_A(\lambda),
\quad s=\frac{ct_E}{a}.$$

For $\mu_A\ne0$ define $r_A=\inf\operatorname{supp}\mu_A$ and

$$r=\inf_{A:\mu_A\ne0}r_A,\qquad \xi_t=\frac{a}{r},$$

with $\xi_t=\infty$ when $r=0$. This takes the **slowest rate over all
local gauge-invariant observables**, rather than the rate of an
arbitrarily chosen observable. It is a temporal correlation length;
no equality with a spatial correlation length at fixed Hamiltonian
lattice spacing is asserted.

**Proposition 2 (conditional replacement).** In the vacuum
representation just specified, with a nonzero excited subspace,

$$m_{\rm lat}:=\inf\sigma(h_\infty|_{\Omega^\perp})=r,
\qquad \Delta_\infty=\frac{\hbar c}{a}m_{\rm lat}
=\frac{\hbar c}{\xi_t}.$$

For every nonzero $\mu_A$,
$-\lim_{s\to\infty}s^{-1}\log C_A(s)=r_A$.
These assertions concern the assumed limit theory; they make no claim
that $m_{\rm lat}=c(g)$.

*Proof.* Positivity of the spectral measure gives
$C_A(s)\le\mu_A([0,\infty))e^{-sr_A}$. For every $\varepsilon>0$,
the definition of support gives positive weight
$w_\varepsilon=\mu_A([r_A,r_A+\varepsilon])>0$, whence
$C_A(s)\ge w_\varepsilon e^{-s(r_A+\varepsilon)}$.
Taking logarithms, then $s\to\infty$ and
$\varepsilon\downarrow0$, proves the rate formula. Centered local
vectors are dense in $\Omega^\perp$ by cyclicity of $\Omega$ for the
local algebra. All their spectral supports lie above $m_{\rm lat}$,
so $r\ge m_{\rm lat}$. For every $\varepsilon>0$ the spectral projection
on $[m_{\rm lat},m_{\rm lat}+\varepsilon)$ in $\Omega^\perp$ is nonzero.
Density implies that it has nonzero action on some centered local
vector. That vector has $r_A<m_{\rm lat}+\varepsilon$, proving the
reverse inequality after $\varepsilon\downarrow0$. The physical-unit
identity follows from the definition of $H_\infty$. $\square$

An infimum of rates equal to zero need not be attained by a single
observable: $\xi_t=\infty$ need not mean that *one* observable has
slower-than-exponential decay. It can mean that there is no common
positive exponential rate for the entire local algebra.

#### What a tensor pole determines

Take the infinite-volume vacuum Hamiltonian $H$ generating physical time
translations, with the vacuum energy subtracted. For a unique vacuum
$\Omega$, write $\Delta=\inf\sigma(H|_{\Omega^\perp})$ in energy units.
A physical stable tensor particle of rest mass $M$ puts $Mc^2$ in the
energy spectrum (momenta arbitrarily close to zero suffice). This gives
$\Delta\le Mc^2$. A fitted Regge trajectory would first have to establish
such spectral weight. The definition of the four-dimensional pure gauge
problem uses an interval free of positive-energy spectrum in the *whole*
vacuum representation. Continuous spectrum above the interval is allowed.
The authors list isolation of a one-particle state and confinement as
further problems. [Jaffe and Witten, §§4–5](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
(reading: passage).

**Same tensor observations, different gaps (6.1 Sol Max, 2026-11-18).**
Let $H_T$ be the free massive spin-two Fock Hamiltonian on $\mathbb R^3$
with mass $M\gt 0$. Use any tensor-field sources belonging to this theory.
Adjoin a decoupled free scalar of mass $0\le\mu\le M$ and set

$$
 H=H_T\otimes I+I\otimes H_\mu,\qquad
 \Omega=\Omega_T\otimes\Omega_\mu,\qquad A=A_T\otimes I .
$$

The vacuum expectations of *all* products of translated tensor sources
are identical to their values in the original theory. In particular the
tensor particle pole, its residue and the spectral measure of every
such centered source are unchanged. Yet $\Delta=\mu c^2$ by the
free dispersion $E_\mu(p)=\sqrt{c^2|p|^2+\mu^2c^4}$ and additivity
of Fock energies. For $\mu=0$, one-scalar packets supported at
$0\lt |p|\lt \eta/c$ have energy below any prescribed $\eta\gt 0$. Taking
$\mu=M$ and $\mu=0$ gives an explicit gapped and gapless pair.
The same tensor-factor identity preserves scattering amplitudes of an
interacting first factor whenever it has such amplitudes. The free
example needs no assumption that a confining Yang–Mills theory exists.
The specified sources act only on the tensor factor. Other spin-two
observables, including operators made from the scalar, need not agree.
For the free massive spin-two field see [Fierz and Pauli (1939)](https://doi.org/10.1098/rspa.1939.0140)
(reading: metadata).

Thus an actual tensor mass supplies the sharp upper bound given above
from those observations alone. To obtain a lower bound $\delta>0$ for
pure Yang–Mills one needs control reaching a dense set of physical
states, for example $\mathbf1_{(0,\delta)}(H)A_0\Omega=0$ for every
member of a cyclic local algebra as in Proposition 2. The spectator
example tests the inference from selected observations. It makes no
claim of a massless scalar in pure Yang–Mills.

The [twisted-box comparison](torus-valley-potential.md#twisted-boundary-comparison)
gives a finite-volume instance of the same spectral restriction.
The winding Polyakov loop accesses a charged electric-flux sector.
A neutral local insertion from the vacuum has zero projection there
by the centre selection rule.

**The hadronic and holographic comparisons.** In high-energy small-angle
hadron scattering, the soft Pomeron describes leading exchange with
vacuum quantum numbers. In units $\hbar=c=1$, the phenomenological
line $\alpha_P(t)\simeq1.08+(0.25\,\mathrm{GeV}^{-2})t$ reaches spin
two at $\sqrt t\simeq1.92\,\mathrm{GeV}$ if continued to positive $t$.
The $f_2(1270)$ is on a mesonic trajectory. Meyer and Teper compare
the leading pure-glue trajectory with the soft fit and discuss mixing
with the mesonic trajectory in hadronic data. At their chosen scale
Chen et al. find $1.710(50)(80)\,\mathrm{GeV}$ for the scalar and
$2.390(30)(120)\,\mathrm{GeV}$ for the tensor in pure $SU(3)$.
The extrapolated scattering fit and the lattice tensor mass are
different measurements. Neither supplies the common lower spectral
bound. [Meyer and Teper, Eq. (2) and Fig. 1](https://arxiv.org/pdf/hep-ph/0409183)
and [Chen et al., Table XXI](https://arxiv.org/pdf/hep-lat/0510074)
(reading: passages).

In Witten's compactified large-$N$ construction a normalizable tensor
fluctuation of the higher-dimensional metric gives a massive
boundary $2^{++}$ mode. Its mass is computed at strong coupling in a
background with a compactification scale and additional Kaluza–Klein
modes. A Regge singularity in the scattering amplitude requires the
Regge limit of an exchange kernel. A single tensor eigenvalue supplies
neither that kernel nor a lower bound in continuum pure $SU(3)$.
[Witten, §4](https://arxiv.org/pdf/hep-th/9803131),
[Brower, Mathur and Tan, §§1–2](https://arxiv.org/pdf/hep-th/0003115)
and [Brower, Polchinski, Strassler and Tan, §1](https://arxiv.org/pdf/hep-th/0603115)
(reading: passages).

#### Spectral transfer to a selected Wilson vacuum

Fix a history from §6, one extracted sequence of physical periods
$L_j$, and a selected vacuum $\Omega_\omega$. Let $H_\omega$ generate
physical time translations with vacuum energy zero. The Wightman
spectrum condition puts the joint translation spectrum in the
forward cone. On the zero-energy subspace the momentum is therefore
zero, so those vectors are invariant under all translations.
Uniqueness of the translation-invariant vector up to scalars in this
sector gives $\ker H_\omega=\mathbb C\Omega_\omega$.

Let $k$ index the cutoff at fixed $L_j$. Use the physical Wilson
transfer Hamiltonian $H^{\rm W} _{j,k}$ of §5 with vacuum
$\Omega_{j,k}$ and vacuum energy zero. For each smeared local
gauge-invariant observable $A$ in a family with
$\operatorname{span}\lbrace \psi_{\omega,A}\rbrace $ dense in
$\Omega_\omega^\perp$, let $A_{j,k}$ be its matched, renormalized
lattice insertion. Assume the insertions act on the respective
vacua, and set

$$
\begin{aligned}
\psi_{j,k,A}&=A_{j,k}\Omega_{j,k}
  -\langle\Omega_{j,k},A_{j,k}\Omega_{j,k}\rangle\Omega_{j,k},\\
\psi_{\omega,A}&=A\Omega_\omega
  -\langle\Omega_\omega,A\Omega_\omega\rangle\Omega_\omega,\\
\nu_{j,k,A}(B)&=\langle\psi_{j,k,A},
  \mathbf 1_B(H^{\rm W}_{j,k})\psi_{j,k,A}\rangle,\\
\nu_{\omega,A}(B)&=\langle\psi_{\omega,A},
  \mathbf 1_B(H_\omega)\psi_{\omega,A}\rangle .
\end{aligned}
$$

These finite positive measures are on physical energies $[0,\infty)$.
Assume weak convergence of $\nu_{j,k,A}$ to $\nu_{j,A}$ as $k\to\infty$
at fixed $j$, and of $\nu_{j,A}$ to $\nu_{\omega,A}$ as $j\to\infty$.
This requires matching physical time, the vacuum subtraction and the
insertions. In particular the Wilson correlations on a periodic
Euclidean torus and their limiting phase average in §6 must be related
to transfer-vacuum measures and to the selected sector.

The Wightman construction in §6 supplies the limiting Hilbert space,
vacuum and time generator. In an Osterwalder--Schrader approach these
would come from reconstruction, with the positive-time observables
represented as vectors in the reconstructed space. Density of the
particular matched centered vectors in the selected vacuum complement
is needed in either approach.

**Lower bound.** Suppose one energy $E_->0$, independent of the
observable and regulators, gives $\nu_{j,k,A}([0,E_-))=0$ for every
matched $A$ for all sufficiently large $j$ and then all sufficiently
large $k$ at that $j$. Each nonnegative continuous
test supported in $[0,E_-)$ has zero integral against these measures.
Taking the two limits gives zero against $\nu_{\omega,A}$. Such tests
exhaust the relatively open interval $[0,E_-)$, so

$$
\|\mathbf 1_{[0,E_-)}(H_\omega)\psi_{\omega,A}\|^2
  =\nu_{\omega,A}([0,E_-))=0.
$$

The projection is bounded and the centered vectors have dense span
in $\Omega_\omega^\perp$. It vanishes on that subspace, hence
$\Delta_\omega:=\inf\sigma(H_\omega| _{\Omega_\omega^\perp})\ge E_-$.
For example, if the physical Wilson gaps have a finite iterated limit
$E_{\ast}\gt 0$, then every $E_-\lt E_{\ast}$ eventually bounds the physical gaps
from below in this order. Under the measure convergence just assumed,
letting $E_-\uparrow E_{\ast}$ gives $\Delta_\omega\ge E_{\ast}$.

**Identification of the edge.** Suppose the lower bound
$\Delta_\omega\ge E_{\ast}$ holds for some $E_{\ast}\ge0$. For every $\eta\gt 0$ let
$I_\eta=[\max(0,E_{\ast}-\eta/2),E_{\ast}+\eta/2]$. It suffices that for each
$\eta$ there is a matched observable $A$ and a weight $w_\eta\gt 0$ with

$$
\liminf_{j\to\infty}\liminf_{k\to\infty}
  \nu_{j,k,A}(I_\eta)\ge w_\eta .
$$

The closed-set inequality first gives
$\nu_{j,A}(I_\eta)\ge\limsup_k\nu_{j,k,A}(I_\eta)$ and then
$\nu_{\omega,A}(I_\eta)\ge\limsup_j\nu_{j,A}(I_\eta)\ge w_\eta$.
Thus there is excited-sector spectral weight below $E_{\ast}+\eta$.
At $E_{\ast}=0$ the weight in $I_\eta$ is at positive energies because the
centered measure has no vacuum atom. Letting $\eta\downarrow0$ proves
$\Delta_\omega=E_{\ast}$. Conversely, if $\Delta_\omega=E_{\ast}$, the excited
spectral projection onto every neighbourhood of $E_{\ast}$ is nonzero and
must act nontrivially on some member of the dense family. For the
relative interior $J_\eta$ of $I_\eta$ choose such an $A$ with
$\nu_{\omega,A}(J_\eta)\gt 0$. The two open-set inequalities give

$$
\liminf_j\liminf_k\nu_{j,k,A}(I_\eta)
 \ge \liminf_j\nu_{j,A}(J_\eta)
 \ge \nu_{\omega,A}(J_\eta)>0.
$$

See [three continuum limits, §5](three-continuum-limits.md#5-two-elementary-criteria-for-carrying-spectral-information-to-a-limit)
(reading: passage).

**Why the original implication fails.** Even convergence of an
observable's spectral measures does not preserve their lowest support
points. In a fixed energy unit, with $\mathrm d_x$ denoting unit
point mass at $x$, consider

$$\mu_n=(1-e^{-n})\mathrm d_1+e^{-n}\mathrm d_{1/n},
\qquad n\ge2.
$$

The threshold is $1/n\to0$. For every bounded continuous $f$,

$$
\left|\int f\,d\mu_n-f(1)\right|
 =e^{-n}|f(1/n)-f(1)|\le2e^{-n}\|f\|_\infty\longrightarrow0 .
$$

The limiting edge is one. In any fixed window about zero excluding
one, the soft mode has weight $e^{-n}\to0$, so the edge-identification
hypothesis fails even with weak convergence and known lowest energies.
The example concerns abstract spectral measures. For the assessed
Wilson history the measure matching, density of matched vectors and
weight estimates remain open.

**Correction (2026-10-02): phase interpretation.** Vacuum coexistence
with small finite-volume tunnelling splittings and a gapless local
phase are possible scenarios, not an exhaustive consequence of
$c(g)=0$. Distinct infinite-volume ground states may persist throughout
a symmetry-broken interval, with a positive excitation gap in each
selected vacuum representation. A massless phase can likewise occupy
an interval. Neither every degeneracy nor every gapless coupling is
an isolated first- or second-order transition; neither an exponential
volume law for tunnelling nor transition order was proved by the
original argument.

**Corollary 3 (original equivalence withdrawn, 2026-10-02).** There is
no proved equivalence here between $\mathcal G=(0,\infty)$ and absence
of bulk phase transitions. T2′ means only the all-coupling lower-bound
property defined in the lead. Identifying it with phase behaviour needs
a limit theory, a specified vacuum/sector and spectral comparison.

*Precision, 2026-09-23, corrected 2026-10-02.* The
[openings note, §1](mass-gap-openings.md) (reading: passage) records
Wilson-action numerical evidence for first-order bulk transitions for
$SU(N\ge5)$, with source
[Rindlisbacher--Rummukainen--Salami](https://arxiv.org/abs/2306.14319).
It does not prove a hole in the $\mathcal G$ of this KS Hamiltonian:
the Euclidean Wilson operator differs, and the spectral comparison is
missing. Such intermediate-coupling lattice phenomena do not by
themselves obstruct a continuum limit along $g\to0$. T2′ asks for
positivity even at couplings outside a weak-coupling trajectory. T3
additionally needs scaling and physical spectral matching.

#### A fixed-time test on the Wilson correlations

Fix the pure $SU(3)$ Wilson family and one volume refinement in §6.
Use Euclidean time in length units, so the reflection semigroup is
$T(t)=\exp(-tH/(\hbar c))$ with $H$ the physical energy generator.
For a finite linear combination $F$ of separated positive-time words
in the matched local fields, write $\Theta$ for the reflected adjoint
and $\tau_t$ for translation forward by $t$. Use the unselected
Wilson limit $S$ to form, at fixed $s\gt 0$,

$$
D_s(F,t)=S((\Theta F)\tau_t F)-S((\Theta F)\tau_{t+s}F),\qquad t\ge0 .
$$

Compactly supported smearing away from coincidences is also allowed.
Every term can be evaluated with separated insertions. Let
$D_{s;j,k}$ denote the same difference with the matched lattice
insertions, cutoff $k$ at physical period $L_j$. Each evaluation
uses the same microscopic labels and the indicated physical positions,
approximated on the lattice. Take $k\to\infty$ first, then $j\to\infty$
on the chosen refinement. The separated point limits (or the tested
limits for smearing) give convergence to $D_s$ for each fixed $F,t,s$.
[Fixed-period returns and the continuum interface](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/FiniteVolume.lean)
(reading: definitions and proof interface).

**Proposition.** For one $s,\ell\gt 0$ and $0\lt q\lt 1$, a sufficient
estimate for a physical gap of at least $-(\hbar c/\ell)\log q$ in
every selected character of this hierarchy is

$$
\limsup_{j\to\infty}\limsup_{k\to\infty}
\operatorname{Re}\big[D_{s;j,k}(F,\ell)-qD_{s;j,k}(F,0)\big]\le0
$$

for all $F$ in a linear word span dense in the unselected reflection
Hilbert space. The lengths $s,\ell$ and the factor $q$ are common to
the span, including linear combinations involving different words.
The lattice estimate can have additive errors that vanish in the
stated order separately for each $F$.

*Proof.* The reflection vector $\psi_F$ obeys

$$
D_s(F,t)=\langle \xi_F,T(t)\xi_F\rangle,\qquad
\xi_F=(1-T(s))^{1/2}\psi_F.
$$

The filter annihilates the entire kernel of $H$. Since it is bounded
and self-adjoint, its range on the dense word span is dense in
$(\ker H)^\perp$. The limiting inequality bounds the quadratic form
of $T(\ell)$ by $q$ on that subspace. Spectral calculus then
excludes positive energies below $-(\hbar c/\ell)\log q$.

To pass to every character, use the ground-space compression from
§§42 and 44 of the November manuscript. Let $X_F$ map the ground
space into the reflection Hilbert space by insertion of $F$.
For $t\ge0$, the ground-algebra element for
$(\Theta F)\tau_t F$ is $X_F^{\ast}T(t)X_F$. The preceding inequality is
equivalently

$$
0\le (q-T(\ell))(1-T(s)).
$$

Compress it by $X_F$. The result is a linear combination of four
whole-word elements in the commutative ground algebra, hence its
evaluation under any character is nonnegative. This gives the
same inequality for every positive-time word in that character.
The filter argument in the character Hilbert space gives the claimed
gap. Theorem 46.1 identifies its ground space with the vacuum line
and identifies its time generator with the relativistic one.
[November manuscript, §§42, 44 and 46](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf)
(reading: passages at pp. 377–383 and 389–392). $\square$

This test uses the four finite-separation moments already covered by
the cutoff and volume limits. It bypasses matching lattice
transfer-vacuum spectral measures and makes a ground-state subtraction
at finite cutoff unnecessary. It gives a lower bound. Identification
of the exact edge still calls for a surviving excited-state probe.
The manuscript's locality and cone argument gives $O(u^2)$ weight
in $0<H/(\hbar c)\le u$ for each compact real-time word, with its
own constant, and a corresponding $O(t^{-2})$ heat bound uniform in
the character. Those estimates allow weights down to zero. For example,
the positive measure $\lambda\,d\lambda$ on $0<\lambda<1$, in
reference units, has both bounds and its multiplication Hamiltonian
has zero gap. The open estimate is a *relative* contraction with
one $q<1$ on the actual Wilson words.

#### The reference-scale covariance and the stress-trace test

Fix $s=\ell=a_{\rm ref}$, the physical length of the reference block
from §6, and use the unselected pure $SU(3)$ hierarchy. At finite
cutoff and period, let $U$ be the fine links, $V$ the reference links,
and $\mathcal B$ the composition of the normalized block kernels on
this row. For a microscopic insertion $G$ write

$$
 Z_G(V)=\mathcal B(\rho_{\rm fine}G)(V),\qquad
 Z_0(V)=\mathcal B\rho_{\rm fine}(V),\qquad
 f_G(V)=Z_G(V)/Z_0(V).
$$

Here $\rho_{\rm fine}$ is the normalized fine Wilson density. The
reference law $\mu_0(dV)=Z_0(V)dV$ has unit mass. The noisy block in
§7.1 has a strictly positive Haar density at each finite row. Thus
the ratios are the exact conditional readings for the joint law of
$U,V$. For two insertions $G,J$, the exact decomposition is

$$
 \operatorname{Cov}_{\rm fine}(G,J)=
 \underbrace{\operatorname{Cov}_{\mu_0}(f_G,f_J)}_{A(G,J)}
 +\underbrace{\int
 \left(\frac{Z_{GJ}}{Z_0}-\frac{Z_G Z_J}{Z_0^2}\right)
 \,d\mu_0}_{B(G,J)}.
$$

Covariance here is bilinear, with conjugation already included in
$G=\Theta F$. The identity follows by inserting and subtracting
$\int f_G f_J\thinspace d\mu_0$. The two-word density is
$\mathcal B(\rho_{\rm fine}GJ)$. It follows by transferring the product before
division, as in the complete source polynomial of §22.2.

Set $J=\tau_t F$ and write $A(t),B(t)$ for these two terms. At finite
cutoff use a common lattice time shift for the two occurrences of a
translated field, with grid times tending to $s,2s$. Fine translation
invariance cancels the product of the one-word expectations from
each difference. Thus the expression in the fixed-time criterion,
at $s=\ell$, is the real part of

$$
 \big[A(s)-A(2s)-q(A(0)-A(s))\big]
 +\big[B(s)-B(2s)-q(B(0)-B(s))\big].
$$

The equality holds on each finite row. The stated cutoff and volume
limits are available for the **sum**.

The conditional term can be located directly in the release's
representation. With two commuting square-zero marks $\lambda,\eta$
the $[\lambda\eta]$ coefficient of the logarithm of the transferred
density is $Z_{GJ}/Z_0-Z_G Z_J/Z_0^2$. In the form (22.7), write the
marked density as an exponential, including its scalar and regular
terms, times the sum over admissible exceptional families $P$. The
regular marked exponent therefore contributes its mixed coefficient
directly to $B$. For the terms carrying both marks, the
support-weighted norm (22.8) bounds the sum of their absolute values
at a retained level $m$ by

$$
 \frac{\mathcal M_m}{\rho_{m,G}\rho_{m,J}}\,
 e^{-a d_{\min}},
$$

where $a$ is the support exponent at that level and $d_{\min}$
is the smallest support-cover number of a term carrying both marks.
Each value is taken with its good-set indicator.
This also bounds the integral of the regular contribution against
the probability law at that level. Theorem 22.4 propagates
$\mathcal M_m$ under its output-anchor separation and radius
hypotheses. For the reference block these hypotheses must still be
checked. Moving a whole word farther into positive time can give
more cross-separation without losing density of the word span,
since $T(d)$ has dense range for each fixed $d\gt 0$.

The exceptional contribution to the conditional term includes
$P_{12}/P_0-P_1P_2/P_0^2$, with subscripts denoting mark coefficients.
The forced-label norm bounds weighted coefficients on their supports.
Its bound in (22.8) alone gives no estimate on this quotient relative
to the filtered Gram form. The regular logarithm comparison in §63
uses its own short-distance regime. Even a bound on the entire
conditional term leaves $A(t)$, the covariance of the two conditional
readings under the reference law. Section 22.2 propagates singleton
envelopes and mixed labels. Neither gives a contraction of that
reference covariance in the reflection norm. The first uncontrolled
comparison is the sum displayed above, with a common $q<1$ and
vanishing upper error in the ordered limits. Separate bounds on $A$
and $B$ would suffice if they paid a common relative margin. No
positivity of the two conditional pieces separately is used.
[November manuscript, §7.1, Theorem 22.4 and §63](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf)
(reading: passages at pp. 36–38, 250–253 and 527–528).

**Stress-trace span.** Take one positive-time insertion $F$ of the
stress trace with nonzero filtered vector. The selected-phase
short-distance trace law in §6 makes its two-point function
nonconstant, so that phase has a nonzero filtered trace vector.
Continuity of the separated character readings, full support of the
phase measure, and nonnegativity of $D_s(F,0)$ in each phase give a
nonzero unselected reading for the same insertion. Subtracting any
scalar from the trace leaves $D_s$ unchanged. Write $h_n=D_s(F,ns)$ and take the span
of $F,\tau_s F,\ldots,\tau_{Ms}F$. By reflection and translation its
two forms at times $0$ and $s$ are the Hankel matrices

$$
 (H_M)_{ij}=h_{i+j},\qquad (K_M)_{ij}=h_{i+j+1},
 \qquad 0\le i,j\le M .
$$

In the ordered continuum limit both are positive semidefinite.
If $\sigma_F$ is the spectral measure of the filtered vector for
$x=T(s)=e^{-sH/(\hbar c)}$, the two quadratic forms on a coefficient
vector of a polynomial $p$ are $\int |p(x)|^2\thinspace d\sigma_F$ and
$\int x|p(x)|^2\thinspace d\sigma_F$. This gives $0\le K_M\le H_M$
including on null vectors. The best upper bound for the quotient
on the nonnull span increases with $M$ to
$x_{\ast}=\sup\operatorname{supp}\sigma_F$: it is bounded by $x_{\ast}$ and
is at least $h_{2M+1}/h_{2M}$ by $p(x)=x^M$. The successive moment
ratios are increasing by Cauchy–Schwarz. Their limit is $x_{\ast}$,
since every interval ending at $x_{\ast}$ has positive measure, so the
moment roots tend to $x_{\ast}$. Thus the loss to check even in this
single channel is an approach to one as the delay span grows.
A trace-channel contraction would still need extension to a dense
span of physical words.

Strict inequalities for finitely many of these matrices can miss
soft spectral weight. Fix $M$ and start with a positive energy
measure with density supported in a compact interval above
$-(\hbar c/s)\log q$. Then $qH_M-K_M$ is positive definite:
a nonzero polynomial cannot vanish on an interval of positive
density. In reference inverse-length units, add $\varepsilon \lambda\thinspace d\lambda$ on $0\lt \lambda\lt 1$ to the energy measure before
filtering. The matrix difference changes continuously in
$\varepsilon$, so for small enough $\varepsilon\gt 0$ it is still
positive definite. The enlarged span has limiting quotient one
because the filter leaves positive weight at arbitrarily small
energies. This is a spectral countertest of the finite-matrix
inference. Its soft component is consistent with (46.4)–(46.5).
It makes no assertion about the actual stress-trace spectral edge.

#### A physical time average of the centered stress trace

In the selected Wilson vacuum there is an explicit time-smeared probe
whose unit vector puts more than 99 percent of its spectral weight in
$[\hbar c/r,24\hbar c/r]$ for every sufficiently small fixed physical
length $r$. Its reflected correlation at a further displacement $r$,
divided by its reflected norm squared, is below $1/25$ for sufficiently
small $r$. The window moves to high energy as the support shrinks.
One can also compute the rate at which the same normalization suppresses
every fixed low-energy band.

Use the centered, Ward-normalized stress trace $\tau$ of the selected
reconstruction in §6. The input is its separated two-point function at
one spatial position,

$$
 C(s)\sim A s^{-8}[\log(1/s)]^{-2},\qquad A=3\dim\mathfrak g/\pi^4.
$$

Lengths inside the logarithm are in the release's reference units.
Proposition 92.1 of the construction also gives the scaled
four-momentum measure. Here we specialize its short-distance law to a
finite time average and compute the probability measured by that
specific vector. [November construction, Proposition 92.1, pp. 749–751](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=750)
(reading: proposition and spectral conventions). [Selected trace and formal short-distance law](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L146)
(reading: definitions and statement).

Write $v_r=\int_{1/2}^1[\tau(ru,\mathbf0)]\,du$, where brackets give
the positive-time reflection vector. Its squared norm is the double
integral of $C(r(u+v))$. The continuous, separated Gram kernel makes
the integral a Hilbert-space limit of Riemann sums. In the Wilson
construction fix $r$ first, use separated matched insertions, remove
the cutoff at fixed period, take the admitted volume subsequence and
use the selected character's correlations. Equivalently one can take
these limits on each finite Riemann sum before completing the time
integral. The ordinary variance of a bare plaquette at a coincident
point does not enter this norm.

Put $T(t)=\exp[-tH/(\hbar c)]$ and $U=rH/(\hbar c)$. For every
fixed $z\ge0$, let $I(z)=\int_{1/2}^1\int_{1/2}^1(u+v+z)^{-8}\thinspace du\thinspace dv$.
The trace asymptotic is uniform on the compact interval of ratios
$1+z\le s/r\le2+z$. Thus

$$
 \|v_r\|^2\sim A I(0)r^{-8}[\log(1/r)]^{-2},\qquad
 \frac{\langle v_r,T(zr)v_r\rangle}{\|v_r\|^2}
       \longrightarrow \frac{I(z)}{I(0)} .
$$

For $z=1$ the integrand ratio is at most $(2/3)^8\lt 1/25$.
The Laplace transforms on the left are those of probability measures
of $U$. On the right, expand the inverse eighth power by the gamma
integral. The limiting probability has density

$$
 \frac{x^7}{7! I(0)}
 \left(\int_{1/2}^1 e^{-ux}\,du\right)^2,\qquad x>0.
$$

It integrates to one. The continuity theorem for Laplace transforms
gives weak convergence, hence convergence of the mass in $[1,24]$.
To bound that mass, view the density as a mixture of gamma laws of
shape eight with rates $b=u+v\in[1,2]$ and mixing weights proportional
to $b^{-8}du\thinspace dv$. For each component the probability below one is
at most $2^8/8!$ by integrating $b^8x^7/7!$. Above 24, Markov's
inequality with $e^{x/2}$ bounds it by
$e^{-12}(b/(b-1/2))^8\le 2^8 e^{-12}$. The sum is below $1/100$.

The same calculation identifies what a small transfer reading costs
at fixed physical energy. Let $d\nu(k)$ be the positive time-energy
marginal of the centered trace at the spatial origin, in units
$k=E/(\hbar c)$, so $C(s)=\int e^{-sk}\thinspace d\nu(k)$. This measure is
finite on every bounded interval. On any such interval $J$, the
spectral weight of $v_r$ before normalization tends to $\nu(J)/4$,
since the two time integrals give the multiplier
$(\int_{1/2}^1e^{-ruk}\thinspace du)^2$. Consequently

$$
 \lim_{r\downarrow0}
 \frac{\|\mathbf1_J(H/(\hbar c))v_r\|^2}
      {\|v_r\|^2\,r^8[\log(1/r)]^2}
       =\frac{\nu(J)}{4 A I(0)}.
$$

Here $r$ tends to zero only after reconstruction. For a fixed $r$
in the range of the result, the moving-window statement gives finite
positive-energy weight and the one-probe test at the physical lag $r$.
The release supplies no numerical onset radius in this argument.
Determining $\nu$ near its lower edge and controlling the worst
transfer quotient on a dense family are infrared questions.

#### Integrating the exceptional term before the time subtraction

Keep the same periodic Wilson row and $s=a_{\rm ref}$. In (22.7)
write the full marked density as $\exp L\thinspace P$, where $P$ is the sum
over admissible exceptional families, and put
$Z=\int e^{L_0}P_0$. Subscripts $1,2,12$ denote the source
coefficients at zero marks. Integrate the mixed conditional
logarithm against the actual reference probability
$d\mu_0=e^{L_0}P_0\thinspace dV/Z$. The result for its exceptional part is

$$
 B_{\rm exc}(t)=Z^{-1}\int e^{L_0}
     [P_{12}-P_1P_2/P_0]\,dV .
$$

The covariance $A(t)$ of the two conditional means contains exactly
the opposite integral of $P_1P_2/P_0$, since each mean is
$L_i+P_i/P_0$. Consequently the full connected pair is

$$
\begin{aligned}
 C_{\rm conn}(t)={}&\operatorname{Cov}_{\mu_0}(L_1,L_2)
            +\langle L_{12}\rangle_{\mu_0}-u_1u_2\\
 &+ Z^{-1}\int e^{L_0}\big[
 P_{12}+(L_1-\langle L_1\rangle_{\mu_0})P_2
       +(L_2-\langle L_2\rangle_{\mu_0})P_1\big]\,dV,\\
 u_i={}&Z^{-1}\int e^{L_0}P_i\,dV .
\end{aligned}
$$

This exact cancellation removes the inverse *local* exceptional
denominator from the signed sum before comparing $t=0,s,2s$.
The remaining $Z$ is the common finite partition normalization.
Bounding each term in the conditional logarithm by its absolute
value before integration loses this cancellation. The surviving
covariance of the two regular singleton readings still samples the
reference theory.

**A bound on the actual row.** Apply Lemma 33.1 to a real stress
trace on an admitted $h$-grid with $s/h$ integral. Its bounded
cutoff representative $G_k$ has $\Vert G_k\Vert _\infty\le C_k$ uniformly
on the admitted cutoff and period tails at each fixed approximation
level $k$. It is obtained by averaging a coarser cylinder *given the
fine links*. When estimating $B$ above we condition these bounded
random variables in the reverse direction, given the reference
links. Conditional Cauchy–Schwarz on this positive joint law gives,
on every measurable reference event $\Gamma$,

$$
 \left|\int_\Gamma\operatorname{Cov}(G_k,J_k\mid V)\,d\mu_0\right|
 \le C_k^2\,\mu_0(\Gamma)
$$

for the reflected and translated copies. This estimate needs no
lower bound on $P_0$ beyond its positivity. The individual signed
labels in $P$ do not constitute a probability event. Wherever (22.8)
applies to these two marks with regular mixed bound $U_{12}$ from
the preceding subsection, the integrated exceptional logarithm on
$\Gamma$ has absolute bound $(C_k^2+U_{12})\mu_0(\Gamma)$ by
subtraction of $L_{12}$. Extending the marked bound down to the
reference level requires its separation and radius hypotheses there.

For $F=\sum_{j=0}^M c_j\tau_{js}G_k$, the absolute bound for the
total conditional covariance in the contraction difference is
$2(1+q)C_k^2\|c\|_1^2$. For a Euclidean-unit coefficient vector
the cost is at most $2(1+q)(M+1)C_k^2$. This is uniform in physical
volume and starting cutoff at fixed $k$. Place the original trace
at positive grid time $d$ with $2d>b_F$ of (33.1) for the single
trace, use its reflection-even scalar transformation, and take the
torus large enough for the delays in question. Every entry comparing
the pair of approximants with the original two trace insertions then
costs at most $C_F\eta_k$ by (33.1). The corresponding error in the
full contraction difference is at most
$2(1+q)C_F\eta_k\|c\|_1^2$. The approximation error vanishes after
the ordered physical limits at each fixed polynomial. No bound on
$C_k$ uniform in $k$ is asserted in the source. [November manuscript,
Eqs. (22.7)–(22.10) and Lemma 33.1, pp. 250–252 and 336–340](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf)
(reading: passages and hypotheses for the two translated clusters).

There is a quantitative loss if a common entrywise allowance is used
as the sole certificate on growing spans. In the moment representation
above take $p(x)=(1-x)^M$. Its squared coefficient one-norm is
$4^M$, while $0<\int |p|^2\,d\sigma_F\le h_0$ since the ground
atom was removed. An entrywise allowance $\eta$ used by the triangle
inequality therefore gives an error budget $\eta 4^M$ against a
Gram form of at most $h_0$. Actual errors can cancel. One can refine
$k$ for each fixed $M$; the desired $q$ must still be common.
The next estimate is a *quadratic-form* bound on the remaining signed
reference integrals and the singleton covariance, or a direct
contraction on the bounded-cylinder family with that common $q$.

#### A rate test on the bounded coarse trace cylinders

For the real reflection-even stress trace there is another way to
pass the preceding comparison. It allows an arbitrary prefactor for
each approximation level $k$. Fix the $h$-grid of Lemma 33.1 and
write $u=2a_{\rm ref}$ so that $u/2$ is also a grid translation.
Place the reflection seam halfway between two adjacent grid sites.
Since $h/a_N$ is odd it is also a fine link seam. Put the trace on
a grid site at distance $d=(j_0+1/2)h$ from this seam, with
$2d\gt b_F$ and room for its support. Let $b_{k,n}^{N,j}$ be the pair of real cutoff
approximants at separation $2d+nu$, on the cutoff $N$ and physical
period row $j$. For each fixed delay use boxes large enough to avoid
wraparound. The approximant is the conditional expectation of the
level-$k$ cylinder given the fine field. For large fixed $k$ the two
sampling neighbourhoods are disjoint, uniformly in the finer cutoff.
The product of the two conditional expectations then integrates to
the **ordinary pair of level-$k$ cylinders in the coarse marginal**.
This uses the independence of disjoint sampling choices given the
fine links, including the shared tags within each neighbourhood.
It does not assume independence under the marginal.
[November manuscript, Lemma 33.1 and its pullback, pp. 336–340](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf)
(reading: construction of the bounded real cutoff cylinders).

**Proposition.** Suppose one $q\lt 1$, $q\gt 0$, works for every sufficiently
large fixed $k$ in the coarse marginal estimate

$$
 \limsup_j\limsup_N
 |b_{k,n}^{N,j}-b_{k,n+1}^{N,j}|\le A_k q^n
 \quad(n\ge n_k),
$$

with $A_k,n_k$ finite. Then the positive-energy spectral measure of
the padded unselected trace vector is supported in
$E\ge-(\hbar c/u)\log q$. The constants $A_k,n_k$ can grow with $k$.

*Proof.* For each fixed $k$ extract simultaneous accumulation values
$b_n$ at all these grid times, first at each period and then on a
subsequence of the given period rows. Fixed finite lists suffice
at the first limit for boxes in which they fit. Diagonal extraction
at the second limit uses $|b_n|\le C_k^2$. Every finite Hankel
matrix $(b_{i+j})$ is positive by link reflection of the bounded
fine representatives on an aligned seam. Equally $(b_{i+j+1})$ is
positive by padding both reflected halves with the grid shift $u/2$.
Reflection in this seam preserves the grid. The distance $d$ and
the growing period keep the supports internal. These
positivity statements can be taken before any limit at each fixed
matrix size.

They give a finite positive measure on $0\le x\le1$ with moments
$b_n$. For a direct argument put $\langle x^i,x^j\rangle=b_{i+j}$
on polynomials. Multiplication by $x$ is symmetric and positive.
It preserves nulls by Cauchy–Schwarz against $x^2p$. Repeatedly
apply $\|x^j p\|^2\le\|p\|\|x^{2j}p\|$ and the uniform bound
$\|x^j p\|\le C_k\sum_i|p_i|$ to obtain $\|xp\|\le\|p\|$.
The bounded spectral theorem applied to the vector $1$ gives the
measure $\mu_k$. Thus $b_n-b_{n+1}=\int x^n(1-x)\,d\mu_k$.
Positive weight of $(1-x)d\mu_k$ on any interval with lower
endpoint strictly above $q$ would eventually exceed $A_kq^n$.
It follows that $b_{n+1}-b_{n+2}\le q(b_n-b_{n+1})$ at **every**
$n$, with no $A_k$ or $n_k$ in this finite-time inequality.

For fixed $n$ apply (33.1) and send $k\to\infty$. The four terms
converge up to error $O(C_F\eta_k)$ to their original separated
trace readings on the selected volume refinement. The same finite
inequality therefore holds at every delay for its filtered
moments. Iteration and the positive spectral representation remove
all support in $q<x<1$, with $x=e^{-uE/(\hbar c)}$.
The atom at $x=1$ is removed by the filter. $\square$

The reduction replaces uniform control of the size of all marked
prefactors by a common *rate* for bounded coarse cylinder pairs.
The available conditional covariance bound gives at most $2C_k^2$
for the absolute time difference at fixed $k$. Its $n$th-root
bound tends to one. Exponential mixing for these actual marginals
with a strictly smaller rate remains open. This test addresses
the trace channel. A common bound on a dense span of words is
still required for a physical Yang–Mills gap.

#### Time increments conditioned on the two site seams

On a finite periodic Wilson lattice the mean-square prediction of a
word's time increment from two boundary slices admits an inverse-square
depth bound. For the matched fields its constant is uniform in the
cutoff, volume and approximation level on the admitted tails. A common
exponential improvement along even a sparse sequence of depths for each
individual grid monomial would give a physical gap for the full field
hierarchy. The approximation level can change at every depth.

**The finite-row estimate.** Put site seams at times $0,R/2$ of the
fine torus with physical period $R$. Write $Y$ for the transverse links
on both slices. Given $Y$, the fine Wilson measure in the two open halves
is a product of two reflected probability laws. Indeed a plaquette is
in a seam or meets the interior of just one half. At fixed $Y$ the two
remaining Haar integrals and plaquette weights factor, and reflection
interchanges them. The seam plaquette weights enter the marginal law of
$Y$. Consequently for a bounded cylinder $P$ strictly inside the positive
half, its reflected Gram norm squared is exactly
$\|\mathbb E[P\mid Y]\|_2^2$, with the actual Wilson marginal on $Y$.
This is the site-seam construction of the [November manuscript, §23.2,
pp. 260–261](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf)
(reading: passage). The factorization uses the original fine plaquette
law and also applies when $P$ is a bounded coarse reading pulled back
into that half.

Take $u=2a_{\rm ref}$, with $u/2$ an allowed grid shift. Let
$v_i=\mathbb E[\tau_{iu}P\mid Y]$ and $b_l=\omega((\Theta P)\tau_{lu}P)$,
where $\omega$ is the periodic fine Wilson expectation. Reflected
factorization and translation give $\langle v_i,v_j\rangle=b_{i+j}$.
The indices may be nonnegative half-integers whenever the translates
fit. Thus $b_l$ is real at every index used below. Write
$e_l=b_l-2b_{l+1}+b_{l+2}$. With both copies padded by $lu/2$,
$e_l$ is the squared Gram norm of the first difference of $P$.
Likewise $e_l-2e_{l+1}+e_{l+2}$ is the squared Gram norm of its
second difference. In particular $e_l$ is convex on these integer
indices. Fix $n\ge0$ and leave room for every translate through
$(2n+1)u$ inside the positive half. Discrete convexity gives

$$
\begin{aligned}
 (2n+1)^2\|v_n-v_{n+1}\|_2^2
 &=(2n+1)^2e_{2n}\\
 &\le\sum_{i,j=0}^{2n}e_{i+j}
   =\|v_0-v_{2n+1}\|_2^2 .
\end{aligned}
$$

Indeed the average of $i+j$ in this square is $2n$, and the sum
telescopes in each index. Each endpoint vector has norm at most
$\Vert P\Vert _\infty$. This gives the bound $2\Vert P\Vert _\infty/(2n+1)$ for
the prediction norm on **each** such row, at any Wilson coupling.

For matched words there is a stronger choice of constant. Fix a
separated positive-time monomial $F$ of reference fields on one
sufficiently fine $h$-grid, in a real field basis, allowing its
reflection images. Pad its time coordinates by a fixed grid shift so
that all reflected insertions occupy different centered $h$-cells
from all forward insertions. Let $P_k$ be the product of the bounded
fine pullbacks of the matching level-$k$ single insertions, as in
Lemma 33.1. Use large $k$ so each support fits its cell. At fixed $h$,
Lemma 23.2 bounds the original single-cell replication seminorm, and
the proof of Lemma 33.1 (p. 340) bounds the seminorm of the difference
by a number tending to zero. Equation (23.10) therefore bounds each
reflected endpoint pair by a product of fixed cell constants. Thus
$\Vert v_0\Vert _2,\Vert v_{2n+1}\Vert _2\le M_F$, with $M_F$ independent of $n,k,N,R$
on these tails, where $N$ is the fine cutoff. The same proof applies to
the literal cutoff monomial. It yields the finite-row estimate

$$
 \left\|\mathbb E[(\tau_{nu}-\tau_{(n+1)u})P_k\mid Y]\right\|_2
 \le \frac{2M_F}{2n+1} .
$$

The cell estimate avoids the potentially divergent $\Vert P_k\Vert _\infty$
as $k$ increases. Replacing the factors of a reflected pair one by
one by their literal fields costs at most $C_F\eta_k$, with
$\eta_k\to0$, uniformly in the allowed separations: each summand has
one small difference seminorm and fixed bounds for all other factors
in distinct cells. This is the final telescoping argument of Lemma
33.1 applied to the reflected left labels and the forward right labels.
[November manuscript, (23.10), Lemmas 23.2 and 33.1, pp. 261–262,
336–340](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf)
(reading: statement, reflected copies and pullback estimates).

**Sufficient dynamical estimate.** Fix $0\lt q\lt 1$ in physical step $u$.
For each such monomial it suffices to find unbounded integers $n_r$,
levels $k_r$ and a finite $A_F$ such that

$$
\begin{aligned}
 4 C_F\eta_{k_r}&\le A_F q^{2n_r},\\
 \limsup_j\limsup_N
 \left\|\mathbb E_{N,R_j}
  [(\tau_{n_ru}-\tau_{(n_r+1)u})P_{k_r}\mid Y]\right\|_2^2
 &\le A_F q^{2n_r} .
\end{aligned}
$$

The first line can be arranged from the known error at each prescribed
depth. The second must hold for the same level. Each pair $(n_r,k_r)$
is fixed before cutoff removal at physical period $R_j$ and the
subsequent selected volume refinement. This requires neither a decay
law at arbitrarily large depths for any fixed $k$ nor estimates at
atypical fixed boundary links. The norm uses their equilibrium weight.

To prove sufficiency, expand the square by site-seam factorization.
The three reflected pair readings at shifts $(2n_r+i)u$, $i=0,1,2$,
have coefficients $1,-2,1$. Replacement and the ordered limits give
for the literal continuum word vector $\psi_F$, with
$X=T(u)=\exp[-uH/(\hbar c)]$ in the unselected hierarchy,

$$
  \int_{[0,1]} x^{2n_r}(1-x)^2\,d\mu_F(x)
   =\|X^{n_r}(1-X)\psi_F\|^2\le 2A_F q^{2n_r} .
$$

Here $\mu_F$ is the spectral measure of $X$ on the padded vector.
Any positive mass in $(q,1)$ would give positive filtered mass above
some $x_0\gt q$, contradicting the bound along $n_r\to\infty$.
Padding multiplies the spectral measure by a strictly positive factor
on $(q,1)$ and can therefore be removed separately for each word.
The spectral projection vanishes on each monomial. Their linear span
is dense: strict positive-time point words generate the reflection
space, ties can be separated by continuity of the doubled Gram kernel,
and positions can then be approximated on successively finer allowed
grids. Complex labels are resolved in a real basis and its complex
span. Hence $\mathbf1_{(q,1)}(X)=0$. Ground-algebra compression as in
the fixed-time test transfers the lower bound
$-(\hbar c/u)\log q$ to every selected character. [November manuscript,
§§35, 44 and Theorem 46.1, pp. 347, 382–383 and 389–390](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf)
(reading: word-space construction, compression and density).

The matched insertion matters. For the final block in §7.1, conditional
on a predictor $Q$, one output link has density
$p_b(VQ^{-1})=e^{-b s(VQ^{-1})}/Z_b$ with $b=\beta\kappa$.
On a fixed set of $m$ distinct output links the conditional noise is
a product, including after fixing all shared predictor tags. For
$0\le s\le2$, its density lies between $e^{-2mb}$ and $e^{2mb}$
relative to product Haar. The conditional expectation of any bounded
Haar-centered function $f$ on those links therefore has magnitude at
most $(e^{2mb}-1)\|f\|_\infty$, uniformly in the predictors. Further
conditioning on the fine field and then the seam links preserves the
bound by averaging. At $b=0$ the two-seam prediction of every such
increment vanishes identically; the fine Wilson action can be left
arbitrary. At a fixed depth even a small positive $b$ can thus
suppress a bounded reading. Its use for a physical word must also pay
the replacement error at that depth, in the same history and at the
same level. A normalized conditional law of the noisy links alone
provides no such estimate. [November manuscript, §7.1, pp. 37–38](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf)
(reading: product bond noise conditional on jointly sampled predictors).

For a loop this loss can be computed exactly. Use the defining $SU(3)$
Wilson cost $s(g)=1-f(g)$ with $f(g)=\operatorname{Re}\operatorname{tr}(g)/3$.
Take a closed path traversing $m$ distinct unoriented bonds once each,
and denote its normalized real trace by $W$. Write $a(b)=\int f(g)p_b(g)\thinspace dg$.
Conjugation invariance and irreducibility make $\int g p_b(g)\thinspace dg$ a
scalar matrix; inversion symmetry makes its scalar real and equal to
$a(b)$. The same identity holds for the inverse link. Independence of
the final bond noises at fixed predictors then gives

$$
 \mathbb E[W(V)\mid Q]=a(b)^m W(Q),\qquad
 a(0)=0,\qquad a'(b)=\operatorname{Var}_{p_b}(f)>0 .
$$

The derivative follows by differentiating the finite Haar integral,
and is positive since $f$ is nonconstant and the density is positive
everywhere. Averaging over the shared tags and the interior leaves the
same factor on the two-seam conditional time increment of this loop.
At fixed $b\gt 0$ and $m$ the factor changes its amplitude and preserves
its exponential rate in the depth. As $b\downarrow0$ the multiplier
vanishes. This calculation tests the noise on an actual blocked loop;
it provides no matching of that loop with a renormalized field word.

#### A one-slice source from a thermal trace bound

On the scheduled pure $SU(3)$ Wilson rows, a **single scalar estimate
with no field insertions** suffices to produce a spatial-link function
on one time slice with a fixed positive fraction of its variance in a
fixed positive energy-difference band. The estimate concerns the
change of the thermal trace when a fixed short length is added to the
time circle, at unchanged spatial volume, cutoff and coupling. Its
uniform lower bound is open. We give the threshold, the two candidate
sources and a proof that at least one works under that bound. Both
are allowed to depend on the whole spatial slice.

Use the real gauge-invariant slice space with product probability Haar
measure $dx$, or its complexification. Normalize the Wilson transfer
by its largest eigenvalue and write $K_t$ for its $t/a$ power at
physical length $t$, with $a$ the fine spacing. Write $K_t(x,y)$ for
the kernel. Use real orthonormal eigenfunctions $\phi_i$, with
eigenvalues $e^{-t k_i}$, $k_i=E_i/(\hbar c)\ge0$, and vacuum energy
zero. Put

$$
 L=R/2,\qquad Z(r)=\operatorname{Tr} K_r,\qquad
 p_i=e^{-Rk_i}/Z(R).
$$

All kernel times are positive lattice multiples. The kernel is
symmetric, strictly positive pointwise and positive as an operator.
Compactness and positivity give a positive Perron vector. One may
include null modes with $k_i=\infty$ and zero positive-time multiplier.
The trace calculations use at least two steps.
[November construction, §§23.2–23.3, pp. 260–267](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=266)
(reading: seam factorization, transfer kernel, trace and slab formulas).

For a real slice function $F$ define its weight in a set $I$ of
inverse lengths by

$$
 \mathcal M_R(F,I)=
 \sum_{i,j:\,|k_i-k_j|\in I} p_j |\langle\phi_i,F\phi_j\rangle|^2 .
$$

Only positive-weight initial indices are used. A null outgoing mode
counts at infinity. The total is $\omega_R(F^2)$, where $\omega_R$
is the original periodic Wilson law. Subtracting the mean changes
only zero-difference terms. The target is $\mathcal M_R(F,[k_0,k_1]) \ge w\gt 0$ for a centered unit-variance $F$, with
$0\lt k_0\lt k_1\lt \infty$ independent of both regulators.

**An unconditional starting signal.** Set $b=a_{\rm ref}$ (one in
reference units). Take a sufficiently fine fixed allowed grid, with
lengths $s,d,u\gt 0$ on it satisfying $s\lt d\lt d+u\lt b$. Use a bounded
real matched stress-trace cylinder $A(d)$ centered at depth $d$,
with its translated copy at $d+u$, both strictly inside $(s,b)$.
Fix its approximation level once and divide by a common constant
so $\Vert A\Vert _\infty\le1/2$. Let

$$
 P=A(d)-A(d+u),\qquad
 D(x,y)=K_b(x,y)\,\mathbb E[P\mid x,y]_{[0,b]} .
$$

The expectation uses the Wilson slab with transverse endpoint links
$x,y$. In particular $|D(x,y)|\le K_b(x,y)$ and
$\Vert D\Vert _{\rm op}\le1$ by pointwise domination. A fixed small spatial
average of translates on that grid can be included in $A$.

There is an $m\gt 0$ such that, on the ordered tails,

$$
 B_0=D K_{L-b}/\sqrt{Z(R)},\qquad
 \|B_0\|_{\rm HS}^2=\omega_R((\Theta P)P)\ge m .                 \tag{S1}
$$

Here HS is the Hilbert–Schmidt norm. The identity follows by composing
slabs across the two site seams. To choose $m$, first use the literal
trace in the unselected hierarchy. The norm squared of its increment
is the second difference at $2d$ with step $u$. In the selected
vacuum the separated trace law above gives a nonconstant Laplace
transform, so this second difference is strictly positive by the
factor $(1-e^{-uk})^2$ on positive energies. The character readings
are nonnegative and continuous, and the phase measure has full
support, as in the stress-trace span argument above. Hence the
unselected value $g$ is positive too. Small spatial averaging preserves
positivity by continuity. The separated limits and the replacement
estimate in the two-seam proof cost at most $g/4$ each on sufficiently
late tails, choosing the grid and then the approximation level before
the two limits. If the common divisor for $A$ is $C$, take
$m=g/(2C^2)$. Only the original rows use this matching argument.
[November construction, Lemma 33.1 and Proposition 92.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=340)
(reading: bounded pullbacks, reflection covariance, cell error and
trace asymptotic).

**Sufficient trace estimate.** At each admitted $R$ remove the cutoff
first, then take the allowed volume subsequence of §6. It suffices that
for one fixed $\tau\gt 0$, rounded up to lattice lengths $\tau_N$,

$$
 \liminf_j\liminf_N
 \frac{Z(R_j+\tau_N)}{Z(R_j)}>1-m/8 .                     \tag{S2}
$$

The energy zero in this formula matters. The numerator uses the
*same* transfer operator, with no change of bare coupling. In particular
it is enough that the distributions $p_i$ of total excitation energy
are tight in the ordered limits. Indeed a tail of mass below $m/32$
above a fixed $k_{\ast}$ leaves a ratio at least
$(1-m/32)e^{-\tau_N k_{\ast}}$. Neither concentration on the vacuum
nor a lower spectral gap is assumed.

To prove sufficiency first set $k_{\ast}=(\log 2)/\tau$.
By (S2), $\sum_{k_i\gt k_{\ast}}p_i\le m/4$ eventually. For the corresponding
projection $Q$, Schatten Hölder gives

$$
 \|B_0 Q\|_{\rm HS}^2
 \le \left(\sum_{k_i>k_*}p_i\right)^{1-2b/R}.
$$

Indeed $R/b$ is an even integer. The cyclic integral for
$\operatorname{Tr}(D^{\ast}D)^{R/(2b)}$ is bounded by $Z(R)$ by replacing
every kernel by $K_b$. Apply Hölder with exponents $R/b$ and
$R/(L-b)$, using $K_{L-b}Q$ for the second factor. For sufficiently
large $R$ this costs at most $m/2$. Consequently

$$
\begin{aligned}
 S&=K_{L+2b}/\sqrt{Z(R)},\qquad B=B_0K_{2b}=D K_{L+b}/\sqrt{Z(R)},\\
 \|B\|_{\rm HS}^2&\ge\sigma:=(m/2)e^{-4bk_*}.
\end{aligned}                                                    \tag{S3}
$$

In fact the lower bound on $B$ alone suffices below. This permits a
test on the part of the original signal that survives the extra time,
even if the total trace test fails.
Indeed $\Vert B\Vert _{\rm HS}^2=\sum_i e^{-4bk_i}\Vert B_0\phi_i\Vert ^2$.
Since $\Vert B_0\Vert _{\rm HS}^2\le1$, a positive lower bound $\sigma$
implies at least $\sigma/2$ of the squared norm of $B_0$ on incoming
$k_i\le \log(2/\sigma)/(4b)$. Conversely any fixed positive amount
on bounded incoming energies gives a positive lower bound on $B$.
This identifies exactly which part of (S1) could be lost.

**Two kinds of slice function.** The auxiliary circle of length
$R'=R+4b$ has density normalized here by $Z(R)$, so its mass is at
most one. Write

$$
\begin{aligned}
 h(x)&=\|S(x,\cdot)\|_2,& U_x&=S(x,\cdot)/h(x),\\
 U_i(x)&=\langle\phi_i,U_x\rangle,&
 W(x)&=\langle B(x,\cdot),U_x\rangle/h(x).
\end{aligned}
$$

Strict positivity gives $h\gt 0$. Since $|B|\le S$ pointwise, $|W|\le1$.
Indeed the auxiliary seam density is $S(x,z)^2$ and the prediction
from both seams is $B(x,z)/S(x,z)$. Thus $W$ predicts $P$ from $x$
alone on that circle. The other candidates are the components $U_i$ of the normalized
row of the transfer kernel. They satisfy $\sum_i U_i(x)^2=1$.
Every candidate is a gauge-invariant function of just $x$. We will
center and normalize the chosen one **on the original circle**.

Set $w_j=p_j e^{-4bk_j}$, $\lambda_j=e^{-bk_j}$,
$\Psi_j=h U_j=\sqrt{w_j}\phi_j$, and define

$$
 \mathcal D=\sum_{i,j}\|(K_b-\lambda_j)U_i\Psi_j\|_2^2
 =\sum_{i,j,l}w_j(\lambda_l-\lambda_j)^2
                  |\langle\phi_l,U_i\phi_j\rangle|^2 .
$$

A large $\mathcal D$ locates a slice excitation. A small $\mathcal D$
forces $W$ to retain the signal. The following bound quantifies the
second assertion. Let $G=B-WS$, with $W$ acting on the first variable.
For every $J\ge1$,

$$
 \|G\|_{\rm HS}^2\le J^{-1}+J^2\sqrt{2\mathcal D}
                  +2\sqrt3\,J\mathcal D^{1/4}.                \tag{S4}
$$

The left side is precisely the loss from dropping the second seam
with the auxiliary normalization.

*Proof of (S4).* First, $U_i\Psi_j=U_j\Psi_i$. Subtract the two
expressions inside the norms defining $\mathcal D$, interchange
$i,j$ and use the squared triangle inequality. This gives

$$
 \int h^2\operatorname{Var}_{U_i(x)^2}(\lambda_i)\,dx
 =\tfrac12\sum_{i,j}\|(\lambda_i-\lambda_j)U_i\Psi_j\|^2
 \le2\mathcal D .
$$

Here at each $x$ the probabilities on the indices are $U_i(x)^2$.
Put $f(v)=1/\max(v,J^{-1})$ and
$z(x)=\sum_i U_i(x)^2 f(\lambda_i)$. The function $f$ is
$J^2$-Lipschitz. Thus
$\Vert S f(K_b)-zS\Vert _{\rm HS}\le J^2\sqrt{2\mathcal D}$ by the
pairwise formula for variance. Also

$$
 \|K_{L+b}/\sqrt{Z(R)}-S f(K_b)\|_{\rm HS}^2
 =\sum_i p_i\lambda_i^2(1-\lambda_i f(\lambda_i))^2\le J^{-2}.
$$

In $\Vert G\Vert _{\rm HS}^2=\langle G,B\rangle_{\rm HS}$ we may therefore
replace $B$ by $D z S$ at the first two costs in (S4), since
$\Vert G\Vert _{\rm HS}\le\Vert B\Vert _{\rm HS}\le1$.

Write $c(x,y)=\langle U_x,U_y\rangle\in[0,1]$ and
$d\mu_t=K_t(x,y)h(x)h(y)\thinspace dx\thinspace dy$, of mass at most one by contraction.
Expanding the two kernels and using Cauchy–Schwarz gives

$$
\begin{aligned}
 \int c(1-c)\,d\mu_b
 &=\sum_j w_j\lambda_j-
   \sum_{i,j,l} w_j\lambda_l|\langle\phi_l,U_i\phi_j\rangle|^2\\
 &\le\sqrt{\mathcal D}.
\end{aligned}
$$

Indeed $h(x)h(y)c(x,y)$ is the kernel of $S^2$, and the extra $c$
in the second integral inserts $U_i$ at both ends and sums over $i$.
The sum of the weights without a multiplier is $\sum_j w_j\le1$.
Pointwise $|G(x,\cdot)|\le2h(x)U_x$ and $G(x,\cdot)\perp U_x$.
The first fact bounds $|\langle G(x,\cdot),U_y\rangle|$ by $2h(x)c$,
the second by $2h(x)\sqrt{1-c^2}$. The smaller factor is bounded by
$2h(x)\sqrt{3c(1-c)}$, splitting at $c=1/2$. Use $|D|\le K_b$,
$z\le J$ and Cauchy–Schwarz against $\mu_b$ to obtain the last term
of (S4). $\square$

**Selecting a band.** Take $J=4/\sigma$ and choose $\delta>0$ small
enough that $J^2\sqrt{2\delta}+2\sqrt3 J\delta^{1/4}\le\sigma/4$.
Use $\mathcal M'$ for the spectral sum with $w_j$ in place of $p_j$.
For any band $I$, $\mathcal M'\le\mathcal M_R$ term by term.

If $\mathcal D\le\delta$, orthogonal projection and (S3)–(S4) give
$\int W^2h^2\thinspace dx\ge\sigma/2$. This equals the mixed reading of
$W(0)P$ on the auxiliary circle with mass $Z(R')/Z(R)$. Move the
time difference by translation onto $W(0)-W(-u)$. Reflect about
$s$ and apply Cauchy–Schwarz. The reflected norm of $A(d)$ is at
most one. With $C_W$ the auxiliary two-time reading this yields

$$
 \sigma^2/4\le C_W(2s)-2C_W(2s+u)+C_W(2s+2u).
$$

Group swapped transfer indices with $k=|k_i-k_j|\gt 0$. Against the
weight of the lower initial energy the multiplier is

$$
 (e^{-2sk}+e^{-(R'-2s-2u)k})(1-e^{-uk})^2 .
$$

Zero differences cancel. Null outgoing modes give zero at positive
separation. For $R'\ge4s+2u$, contributions below $k_0$ and above
$k_1$ are at most $2(uk_0)^2$ and $2e^{-2sk_1}$, respectively.
Choose their sum at most $\sigma^2/8$. The multiplier is at most two,
so $\mathcal M'(W,[k_0,k_1])\ge\sigma^2/16$.

If $\mathcal D\gt \delta$, differences below $k_0$ contribute at most
$(bk_0)^2$ by the Lipschitz bound on $e^{-bk}$. For a positive
lattice length $t$, put $a_t=\sum_j w_j(1-e^{-t k_j})\le t/(4eb)$.
The total outgoing cost satisfies

$$
 \sum_{i,j} \langle U_i\Psi_j,(1-K_t)U_i\Psi_j\rangle
 =\sum_j w_j-\int c^2\,d\mu_t\le 2a_t .
$$

In fact $c^2\ge 2c-1$, $\int c\thinspace d\mu_t=\sum_j w_j e^{-tk_j}$
and $\mu_t(1)\le\Vert h\Vert ^2=\sum_j w_j$. A difference above $k_1$
requires an incoming or outgoing energy above $\hbar c k_1$. Its
contribution to $\mathcal D$ is at most $3a_t/(1-e^{-tk_1})$.
Choose $1/k_1\le t\le2/k_1$ by rounding up on sufficiently fine rows.
Decrease $k_0$ and increase $k_1$ so that

$$
 (bk_0)^2+\frac{3}{2ebk_1(1-e^{-1})}\le\delta/2 .
$$

Then $\sum_i\mathcal M'(U_i,[k_0,k_1])\ge\delta/2$. Since
$\sum_i\operatorname{Var} _{\omega_R}(U_i)\le1$, some nonconstant
component has original band weight at least $\delta/4$ times its
original variance. One can choose it without a spectral projection
onto the target band. For component $i$ let $\mathcal D_i$ denote
its term in $\mathcal D$. Put

$$
 C_i=\sum_j w_j\big[(1-e^{-tk_j})\|U_i\phi_j\|^2
          +\langle U_i\phi_j,(1-K_t)U_i\phi_j\rangle\big].
$$

Take the first nonconstant component in a fixed enumeration for
which

$$
 \mathcal D_i-\frac{C_i}{1-e^{-tk_1}}
      -(bk_0)^2\operatorname{Var}_{\omega_R}(U_i)
 \ge(\delta/4)\operatorname{Var}_{\omega_R}(U_i).
$$

The left side sums to at least $\delta/2$, and each term is a
lower bound for that component's band weight. Indeed the
low-difference cost uses only off-diagonal entries, bounded in
total by the original variance after centering. The two positive
terms in $C_i$ pay for the high differences as above.

In the first case $\operatorname{Var} _{\omega_R}(W) \le1$. In either case center the chosen scalar and divide by its
original standard deviation. Its original weight between $\hbar c k_0$
and $\hbar c k_1$ is at least $\min(\delta/4,\sigma^2/16)$.
This completes the reduction.

**A direct test for the original predictor.** There is a shorter
argument if the trace can be controlled on the *shorter* circle.
Let $V=\mathbb E_R[P\mid Y_0,Y_L]$, $W_0=\mathbb E_R[P\mid Y_0]$.
With the same Perron normalization,

$$
 \|V-W_0\|_2^2\le Z(R-2b)/Z(R)-1 .                           \tag{S5}
$$

Keep the seam law $K_L(x,z)^2\thinspace dx\thinspace dz/Z(R)$. Independently of $z$
given $x$, draw the first slab by the ground-state transition
$K_b(x,y)\Omega(y)/\Omega(x)$, with $\Omega\gt 0$ the Perron vector,
and use the usual conditional interior law. Compare the
[stationary ground-state construction](constructive-qft-one-time.md#3-arbitrary-time-refinement)
(reading: equation (8)). Relative to this comparison probability
the periodic law on these variables has density

$$
 r(x,y,z)=\frac{K_{L-b}(y,z)\Omega(x)}{K_L(x,z)\Omega(y)} .
$$

It has conditional mean one at fixed $x,z$. Its second moment is
$Z(R-2b)/Z(R)$, by integrating $x$ using $K_b\Omega=\Omega$, then
integrating $K_{L-b}(y,z)^2$. Subtract the comparison predictor of
$P$ given $x$ from $V$. The difference is the conditional average of
$(r-1)P$ at fixed $x,z$ in the comparison law. Jensen and $|P|\le1$
give (S5), since $W_0$ is the best slice approximation to $V$.
If the right side is at most $m/2$, the reflected-difference argument
applies immediately to $W_0$ on the original circle. A small population
at very high energies can make shortening costly even when (S2) holds.

**How far the Wilson trace estimate goes.** There is also a test
requiring only two ordinary periodic integrals. Put

$$
 \mathcal L_R=\log\frac{Z(R/2)}{\sqrt{Z(R)}}=
 \log\frac{\operatorname{Tr}T^{R/(2a)}}{
                (\operatorname{Tr}T^{R/a})^{1/2}},
$$

where $T$ is the unnormalized one-step operator. All per-step
constants cancel. This is $\log\sum_i\sqrt{p_i}$.
If $\mathcal L_R\le C R$ with a fixed inverse length $C$, the
thermal tail above $k_{\ast}\gt 2C$ is at most
$e^{-Rk_{\ast}/2} Z(R/2)/Z(R)\le e^{-R(k_{\ast}/2-C)}$, giving (S2).
With the Perron normalization available it suffices to bound the
smaller log ratio on the right, since convexity of $\log Z$ gives

$$
 0\le\log\frac{Z(R)}{Z(R+\tau_N)}
 \le\frac{2\tau_N}{R}
     \log\frac{Z(R/2)}{Z(R)} .
$$

There is an elementary bound on $\mathcal L_R$ on these same rows
that cancels the leading Haar powers. It still costs the number of
spatial sites. Put $n=(R/a)^3$, let $\beta\ge1$ be the bare Wilson
coefficient and take the [one-link Haar constants](dobrushin-uniqueness-wilson.md#a-matched-upper-bound-for-a-local-plaquette)
(reading: ball and integral bounds), denoted here by $0\lt H\le1\le B_1$.
For $SU(3)$ the radius $\beta^{-1/2}$ ball has measure at least
$H\beta^{-4}$ and one plaquette integral at coupling $\beta$ is at
most $B_1\beta^{-4}$.

Use plaquette cost $1-\operatorname{Re}\operatorname{tr}(U_p)/3$
and write $\rho$ for the largest eigenvalue of $T$.
Use $M$ time steps with $M\ge 3$ and the same
spatial torus. A maximal tree leaves $3Mn+1$ links. Restrict each
remaining link to the ball. Each of the $6Mn$ plaquettes costs at
most $8/\beta$, so

$$
 \operatorname{Tr}T^M\ge e^{-48Mn}(H\beta^{-4})^{3Mn+1},
 \qquad \rho\ge e^{-48n}(H\beta^{-4})^{3n}.
$$

The second inequality takes the $M$th root at fixed operator before
sending $M$ to infinity. This is a norm estimate on each finite row.

For an upper bound on a $D$-dimensional periodic box of $V$ sites,
all sides at least two, one can retain $(D-1)(V-1)$ plaquettes
integrating to that many one-link factors. Start with zero in one
dimension. For a side with $l$ slices of $v$ sites each, fix the
nonwrapping links along this axis to the identity by an axial forest.
Keep the $(D-1)(l-1)v$ plaquettes between successive slices before the
wrap. At the wrap retain just the plaquettes along a spanning tree
of the transverse graph. Keep the inductive transverse list on slice
zero. Drop all other weights, which are at most one. Integrating
the wrapping links from the tree leaves inwards gives $v-1$ factors
by Haar invariance. Then integrate the transverse links from the last
slice down through slice one, each in a single remaining plaquette.
The base slice gives $(D-2)(v-1)$ more factors, proving the count.
It includes the two-step trace with distinct positive links around
the time circle. Thus

$$
 Z(R/2)\le \operatorname{Tr}(T/\rho)^2
 \le e^{96n}(B_1/H)^{6n}\beta^{12}.
$$

The first inequality uses $R/(2a)\ge2$. With $Z(R)\ge1$ the resulting
upper bound on the log ratio diverges already at fixed $R$.
The [November construction,
end of §16.1, p. 197](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=197)
(reading: partition bounds) factors out a trajectory-dependent scalar
and bounds the remaining integral exponentially in the four-dimensional
site count at the stopping level. Using that estimate here would
require cancellation of the normalization against the Perron energy
on the same spatial box and control of the remaining dependence on
the time length. Its two absolute bounds do not give (S2).

**The trace estimate from one period and a sign.** The bound on
$\mathcal L_R$ at large periods follows from its value at one fixed
period if a local expectation has a definite sign. Compare rows that
have the same number of lattice sites. Let $2n=R/a$, and let $P_n(\beta)$
and $P_{2n}(\beta)$ be the means of $\operatorname{Re}\operatorname{tr}(U_p)/3$
over all plaquettes of the periodic lattices $n\times(2n)^3$ and
$(2n)^4$ at the same bare coefficient. Write $\ell_n(\beta)$ for
$\mathcal L_R$ on this row. Haar measure has total mass one, so
$\partial_\beta\log\operatorname{Tr}T^M=-6M(2n)^3(1-P_M)$ and

$$
 \frac{d\ell_n}{d\beta}=48\thinspace n^4\thinspace [P_n(\beta)-P_{2n}(\beta)] .       \tag{S6}
$$

Suppose that the schedule contains, with a row of period $R\ge R_0$,
the row with the same $2n$ and period $R_0$. This is so when periods and
spacings run over powers of one ratio. If $\beta$ increases as $a$
decreases along the schedule, the first row has a coefficient
$\beta\le\beta_0$, where $\beta_0$ belongs to the second.

*Proposition.* Fix one admitted period $R_0$. Assume

1. $\limsup\mathcal L_{R_0}\le\Lambda_0<\infty$ when the cutoff is
   removed at this one period.
2. For every admitted $R\ge R_0$ and all sufficiently fine rows (S7) holds.

$$
 48\thinspace n^4\int_{\beta}^{\beta_0}\big[P_{2n}(b)-P_n(b)\big]\thinspace db
 \le c(R),\qquad c(R)/R\longrightarrow0 .                        \tag{S7}
$$

Then $\limsup_N\mathcal L_R\le\Lambda_0+c(R)$, and (S2) holds for every
fixed $\tau>0$. The one-slice source exists with constants independent
of both regulators. Assumption 2 holds with $c=0$ if $P_n\ge P_{2n}$ on
the schedule.

*Proof.* Integrate (S6) from $\beta$ to $\beta_0$ at fixed $n$. This
gives $\ell_n(\beta)\le\ell_n(\beta_0)+c(R)$. As the cutoff is removed
at fixed $R$ the number $n$ grows, and the row at $R_0$ with the same
$n$ is late in its own schedule. Its value is at most $\Lambda_0+o(1)$.
In the Perron normalization $Z(R)\ge1$, so
$\log[Z(R/2)/Z(R)]\le\mathcal L_R$. The convexity bound above gives

$$
 \log\frac{Z(R)}{Z(R+\tau_N)}
 \le\frac{2\tau_N}{R}\thinspace [\Lambda_0+c(R)+o(1)] ,
$$

which tends to zero when the cutoff is removed first and $R$ grows
afterwards. $\square$

*What the sign says.* With the levels $k_i(R)$ of the same box in the
continuum and $\langle\cdot\rangle_t$ the Gibbs mean at time length $t$,

$$
 R\thinspace \frac{d\mathcal L_R}{dR}=-\frac R2\Big[
 \big\langle\partial_R(Rk)\big\rangle_{R/2}
 -\big\langle\partial_R(Rk)\big\rangle_{R}\Big] .
$$

The quantity $\partial_R(Rk)$ measures the departure of a level from the
scaling $1/R$. It is the box form of the thermal stress trace, and
$P_n\ge P_{2n}$ states that the interaction measure is nonnegative.
There are four controls.

* *Scale invariance.* For $k_i\propto1/R$, in particular for the free
  Maxwell field without harmonic modes, $\mathcal L_R$ is constant and
  assumption 2 holds with $c=0$.
* *Free massive fields.* A boson mode with wave number $\mathbf q$
  contributes $\tfrac12\log\coth(x/2)$ with
  $x=\tfrac12\sqrt{m^2R^2+|2\pi\mathbf q|^2}$. This decreases with $R$
  for every mode. A fermion mode contributes
  $\log(1+e^{-x})-\tfrac12\log(1+e^{-2x})$, which also decreases.
* *Strong coupling.* At fixed $n>2$ and small $\beta$ the first surface
  that distinguishes the two lattices is a tube of $4n$ plaquettes
  around the short circle. With the coefficient $u(\beta)$ of the
  fundamental character it gives $\ell_n\simeq48n^3u^{4n}$ and
  $P_n-P_{2n}\simeq4u^{4n-1}u'>0$.
* *Reflection positivity alone does not suffice.* A pressure
  proportional to $T^{4-\alpha}$ with $1\le\alpha<3$ would give
  $\mathcal L_R\sim R^\alpha$. On boxes with one short side it is
  compatible with convexity in every side and with the doubling
  inequalities. The excluded behaviour is a growth of the number of
  thermal degrees of freedom towards low temperature.

[Precision lattice thermodynamics](https://arxiv.org/abs/1204.6184)
(reading: Table 1) lists a positive interaction measure for $SU(3)$ at
every temperature between $0.7$ and $1000$ times the critical one. This is
numerical evidence for assumption 2 and proves nothing on the rows. The
two assumptions replace a bound uniform in the period by a finite limit
at one short period, where the running coupling is small, and by a
one-sided bound on a local expectation.

**Scope and controls.** In the [free Maxwell comparison](thermal-action-central-force.md#the-four-dimensional-trace-test)
(reading: transverse modes with harmonic modes removed), the Gibbs
mean of $k$ at time length $R$ on side $R$ is

$$
 \frac{4\pi}{R}\sum_{\mathbf n\ne0}
 \frac{|\mathbf n|}{e^{2\pi|\mathbf n|}-1}.
$$

The sum converges by exponential decay. Hence the lengthening ratio
tends to one by $1-e^{-x}\le x$ even though the gap tends to zero.
Conversely a decoupled spectator can defeat (S2) with no change to
any original reading. Give each spatial site an independent two-state
transfer with eigenvalues $1,e^{-a\nu}$ for fixed $\nu\gt 0$ in the
symmetric and antisymmetric directions. Its entries are strictly
positive. All original observables tensored with the identity keep
their normalized readings and energy-difference weights, while the
lengthening ratio acquires the factor

$$
 \left(\frac{1+e^{-(R+\tau_N)\nu}}{1+e^{-R\nu}}\right)^n
 \longrightarrow0
$$

at fixed $R$ under cutoff removal. This enlarged system is outside
pure Wilson theory. It shows why convergence of the specified
correlations alone cannot supply the trace estimate and why the test
is only sufficient.

**Spatial flow test.** On the same spatial slice take the Wilson flow
of the spatial action alone, in lattice flow time $t_f/a^2$ for a fixed
$t_f>0$. Center a spatially weighted sum of the flowed magnetic plaquettes.
Consider first any fixed degree of the time Taylor expansion at zero.
The [flow vector field](flow-conjugation-truncation.md#finite-lattice-invariances)
(reading: definition) differentiates in each link and multiplies by
a staple force. In a fixed Lie algebra basis, differentiating a link
matrix or its adjoint inserts a constant generator. Each coefficient of
the force is a finite sum of matrix polynomials on touching plaquettes.
Thus each derivation increases support by at most one plaquette layer
and degree by a bounded amount. The resulting gauge-invariant
polynomials at any fixed order decompose into a fixed finite list of
spin networks. The coefficients may grow as powers of $t_f/a^2$.
On the [source schedule for that list](dobrushin-uniqueness-wilson.md#fixed-microscopic-wilson-words-on-a-slice)
(reading: variance and projection proof), every nonconstant truncation
after variance normalization loses all bounded band weight. Its
mixed reading with $P$ tends to zero by the reflected-difference
bound, first restricting to a compact band and then sending its
endpoints to zero and infinity.

In particular a centered unit trial retaining weight $w$ in a fixed
band must stay at least $\sqrt w-o(1)$ in slice $L^2$ from the
entire span of those centered truncations. Apply the band restriction
to the matrix entries weighted by $\sqrt{p_j}$, a contraction by
Parseval, and compare with the orthogonal projection onto that span,
whose norm is at most one. This tests the approximation in the required
normalization. A fixed Taylor order need not approximate the actual flow
over this growing lattice time. The full spatial flow still needs a
variance and a separated mixed reading in a common normalization.
Its [free-field variance](finiteness-half-flowed-susceptibility.md#equal-time-flow)
(reading: Gaussian calculation) does not give the interacting bounds.

A probe from (S4) may vary with the row and has no established
local continuum representative. The argument supplies no selected
vacuum measure for it. The selected stress vector used in (S1) already
exists independently. Neither result gives weight near the bottom
of that sector or a lower bound common to a dense family.
The next comparison on the Wilson rows is the increment of
the Perron-subtracted log trace at one fixed short length in (S2).
It avoids a trace comparison between separately tuned histories.

#### A neutral source in the continuum limit

Fix a smooth, compactly supported spacetime test function $f$ in
physical units. Let $A_f$ be a candidate vacuum insertion of the
renormalized action density $\operatorname{tr}(F_{\mu\nu}F_{\mu\nu})$
smeared with $f$. Use plaquette densities with matched smearing and
renormalization at the cutoff and subtract the vacuum expectation.
Contractible plaquettes are centre-neutral, so the centered vectors
they create from the neutral vacuum stay in its sector. The use of
$A_f$ assumes the transfer and continuum insertions exist on their
vacua with finite norm and the measures defined above converge in the
stated order. A sufficient surviving-overlap estimate in that sector
is a compact physical energy window $I\subset(0,\infty)$ with

$$
 \liminf_{j\to\infty}\liminf_{k\to\infty}\nu_{j,k,A_f}(I)>0 .
$$

The closed-set weak convergence inequality, applied first at fixed $j$
and then as $j\to\infty$, gives $\nu_{\omega,A_f}(I)\gt 0$. This is the
squared norm of the continuum projection of the centered action-density
vector onto $I$. It gives an upper bound $\Delta_\omega\le\sup I$.
The matching and surviving weight for this candidate remain open.
The common support exclusion in the spectral transfer criterion above
tests the entire vacuum complement.

#### A contact pole in two spatial dimensions

This one-particle model tests the observable matching required for
spectral transfer.
Matching the bound-state energy gives a continuum Hamiltonian whose
pole has positive residue for any fixed source $\phi_b$ defined below.
The residue for the unit flat cutoff source tends to zero at the same pole.
[Jackiw, MIT-CTP-1937, §III.A, Eqs. (3.28)–(3.35)](https://www.physics.smu.edu/scalise/P6335fa21/notes/Jackiw.pdf)
(reading: passage) uses the binding energy as the matching datum for
the attractive point interaction.

Let $m,s,\kappa,K>0$, with mass $m$, supplied action $s$, and wave
numbers $\kappa$ and $K$. Set $\alpha=s^2/(2m)$ and work on
$\mathcal H_2=L^2(\mathbb R^2,d^2k/(2\pi)^2)$. The free operator $H_0$
multiplies by $\alpha|k|^2$ on the domain $|k|^2 f\in\mathcal H_2$.
The sharp cutoff acts on the interaction form factor
$\chi_K=\mathbf 1_{\{|k|<K\}}$. The Hamiltonian
$H_K=H_0-g_K|\chi_K\rangle\langle\chi_K|$ is self-adjoint on that same
domain by bounded perturbation.

For $z\notin[0,\infty)$ write $R_0(z)=(H_0-z)^{-1}$,
$\eta_{K,z}=R_0(z)\chi_K$ and $I_K(z)=\langle\chi_K,\eta_{K,z}\rangle$.
To solve $(H_K-z)u=f$, write
$u=R_0(z)f+g_K\eta_{K,z}\langle\chi_K,u\rangle$. Taking its inner
product with $\chi_K$ gives
$(1-g_K I_K(z))\langle\chi_K,u\rangle=\langle\chi_K,R_0(z)f\rangle$.
Substitution gives the rank-one resolvent wherever the denominator
is nonzero.

$$
(H_K-z)^{-1}
=R_0(z)+
\frac{|\eta_{K,z}\rangle\langle\eta_{K,\bar z}|}{g_K^{-1}-I_K(z)} .
$$

For $q>0$ radial integration in the given measure yields

$$
\begin{aligned}
 I_K(-\alpha q^2)
 &=\frac{1}{2\pi\alpha}\int_0^K\frac{k\,dk}{k^2+q^2}
 =\frac{1}{4\pi\alpha}\log(1+K^2/q^2),\\
 E_B&=-\alpha\kappa^2,\qquad
 g_K^{-1}=I_K(E_B)=\frac{m}{2\pi s^2}\log(1+K^2/\kappa^2).
\end{aligned}
$$

At the prescribed energy $E_B$, $(H_K-E_B)\eta_{K,E_B} =\chi_K(1-g_K I_K(E_B))=0$. For real $z\lt 0$,
$I_K'(z)=\Vert \eta_{K,z}\Vert ^2\gt 0$, so there is just one negative pole.
The resolvent term singular there is $P_K/(E_B-z)$ with $P_K$
the projection onto $\eta_{K,E_B}/\Vert \eta_{K,E_B}\Vert $.

At fixed $q>0$ with $q\ne\kappa$, the subtraction in the denominator
has the finite limit

$$
g_K^{-1}-I_K(-\alpha q^2)\ \longrightarrow\
\frac{1}{4\pi\alpha}\log(q^2/\kappa^2).
$$

Indeed the ratio $(K^2+\kappa^2)/(K^2+q^2)$ inside the logarithmic
difference tends to one. The vector $\eta_{K,-\alpha q^2}$ converges
in $\mathcal H_2$ to $1/[\alpha(|k|^2+q^2)]$, whose squared radial
tail is integrable. The resolvents therefore converge in operator
norm at these energies. Fix $z_0=-\alpha q_0^2$ with $q_0>\kappa$.
At $z_0$ the limit $R$ dominates the positive injective $R_0(z_0)$ and
is itself positive and injective. Its range is dense, so
$H_\kappa=R^{-1}+z_0$ on that range is self-adjoint by spectral
calculus. The resolvent identity identifies the limits at the other
negative energies with the resolvent of $H_\kappa$. Thus $E_B$ is
the only possible negative spectral point.

**Normalized bound state and flat source.** Define
$u_{\kappa,K}(k)=\chi_K(k)/(|k|^2+\kappa^2)$. The radial integrals
for its norm and its overlap with the form factor are

$$
\begin{aligned}
 \|u_{\kappa,K}\|^2
 &=\frac{1}{2\pi}\int_0^K\frac{k\,dk}{(k^2+\kappa^2)^2}
 =\frac{1}{4\pi}\left(\frac{1}{\kappa^2}
                    -\frac{1}{K^2+\kappa^2}\right),\\
 \langle\chi_K,u_{\kappa,K}\rangle
 &=\frac{1}{2\pi}\int_0^K\frac{k\,dk}{k^2+\kappa^2}
 =\frac{1}{4\pi}\log(1+K^2/\kappa^2),\\
 \|\chi_K\|^2&=\frac{1}{2\pi}\int_0^K k\,dk=\frac{K^2}{4\pi}.
\end{aligned}
$$

Consequently $\phi_\kappa(k)=\sqrt{4\pi}\thinspace \kappa/(|k|^2+\kappa^2)$
is a unit vector. The normalized cutoff eigenfunction is
$\phi_{\kappa,K}=u_{\kappa,K}/\Vert u_{\kappa,K}\Vert  =\chi_K\phi_\kappa/\Vert \chi_K\phi_\kappa\Vert $, with
$\Vert \chi_K\phi_\kappa\Vert ^2=K^2/(K^2+\kappa^2)$. The tail of the
restriction has squared norm $\kappa^2/(K^2+\kappa^2)$, so
$\phi_{\kappa,K}\to\phi_\kappa$ strongly. Passing to the limit in
$(H_K-z_0)^{-1}\phi_{\kappa,K}=(E_B-z_0)^{-1}\phi_{\kappa,K}$
gives $R\phi_\kappa=(E_B-z_0)^{-1}\phi_\kappa$, so $E_B$ is an
isolated eigenvalue of $H_\kappa$. Norm-resolvent convergence
identifies its spectral projection with the norm limit of $P_K$,
namely $|\phi_\kappa\rangle\langle\phi_\kappa|$.

For $O_K=\sqrt{4\pi}\,\chi_K/K$, use the three integrals above
to obtain the coefficient of $(E_B-z)^{-1}$ in
$\langle O_K,(H_K-z)^{-1} O_K\rangle$.

$$
\begin{aligned}
 w_K&=|\langle O_K,\phi_{\kappa,K}\rangle|^2
     =\frac{|\langle\chi_K,u_{\kappa,K}\rangle|^2}
                  {\|\chi_K\|^2\,\|u_{\kappa,K}\|^2}\\
    &=\frac{\kappa^2(K^2+\kappa^2)}{K^4}\log^2(1+K^2/\kappa^2)
      \ \sim\ 4(\kappa/K)^2\log^2(K/\kappa)\ \longrightarrow\ 0 .
\end{aligned}
$$

Here $\log(1+K^2/\kappa^2)=2\log(K/\kappa)+\log(1+\kappa^2/K^2)$.
For any $f\in\mathcal H_2$ and $K>B>0$, splitting the inner product
at $|k|=B$ gives

$$
|\langle f,O_K\rangle|
\le \frac{B}{K}\|\mathbf1_{\{|k|<B\}}f\|
      +\|\mathbf1_{\{|k|\ge B\}}f\|.
$$

The factor $B/K$ is the norm of $O_K$ on the inner disk. Taking
$K\to\infty$ first and then $B\to\infty$ proves weak convergence
to zero even though $\|O_K\|=1$.

**Fixed smooth source.** Choose $b>0$ independently of $K$ and use
$\phi_b(k)=\sqrt{4\pi}\,b/(|k|^2+b^2)$ at every cutoff. The same
norm integral at $K=\infty$ gives $\|\phi_b\|=1$. Strong convergence
of the cutoff eigenfunction gives the limiting overlap. With
$x=k^2$ and $b\ne\kappa$ it is

$$
\begin{aligned}
\langle\phi_b,\phi_\kappa\rangle
 &=2b\kappa\int_0^\infty
    \frac{k\,dk}{(k^2+b^2)(k^2+\kappa^2)}\\
 &=\frac{b\kappa}{b^2-\kappa^2}
   \left[\log\frac{x+\kappa^2}{x+b^2}\right]_{0}^{\infty}
 =\frac{b\kappa\log(b^2/\kappa^2)}{b^2-\kappa^2}.
\end{aligned}
$$

At $b=\kappa$ the integral is
$\kappa^2\int_0^\infty (x+\kappa^2)^{-2}\,dx=1$, also the limit
from $\log y/(y-1)\to1$ as $y=b^2/\kappa^2\to1$. The squared overlap
is positive for all $b>0$ and is one at $b=\kappa$. The continuum
observable $\langle\phi_b,(H_\kappa-z)^{-1}\phi_b\rangle$ detects
the retained pole with that squared overlap as its pole weight.
The flat source supplies no nonzero weak limit with which to make
the same measurement.

#### The contact domain and its dilation

The cutoff limit above is the free Laplacian off the origin with one
logarithmic boundary condition. Its length is $\ell=2e^{-\gamma}/\kappa$,
where $\gamma$ is Euler's constant. This identifies the **operator**,
including the normalization of the resolvent and the phase of the
deficiency vectors. The length changes under dilation even though the
differential expression scales homogeneously. The action $s$ is supplied.

**Partial waves.** Use the inverse Fourier transform

$$
 (Uf)(x)=\int e^{ik\cdot x}f(k)\,\frac{d^2k}{(2\pi)^2}
$$

from $\mathcal H_2$ onto $L^2(d^2x)$, extended by Plancherel. Use
$e^{in\theta}/\sqrt{2\pi}$ in position and $\sqrt{2\pi}e^{in\varphi}$
in momentum, with radial measures $r\thinspace dr$ and $p\thinspace dp$, $p=|k|$.
The plane-wave angular integral then gives the unitary radial map

$$
 f_n(p)\longmapsto i^{|n|}\int_0^\infty
 J_{|n|}(pr) f_n(p)\,p\,dp .
$$

Here $J_{-j}=(-1)^jJ_j$ for integer $j$. On test functions supported
away from the origin, the spatial operator divided by $\alpha=s^2/(2m)$
acts in channel $n$ by

$$
 h(n^2)f=-r^{-1}(rf')'+n^2r^{-2}f .
$$

The rank-one term acts only at $n=0$. All other channels retain the
free domain.

To check the domains, start each radial operator on
$C_c^\infty(0,\infty)$. Its adjoint has $f,rf'$ locally absolutely
continuous on the open half-line and $f,h(n^2)f\in L^2(r\,dr)$.
This follows in both directions by testing the distributional equation
on compact subintervals and integrating $(rf')'$ there. Infinity is
limit point, for instance by the two modified Bessel solutions at
negative energy, one growing, one decaying. At zero the zero-energy
solutions are $r^{\pm |n|}$ for $n\ne0$, and $1,\log r$ for $n=0$.
Weyl's endpoint criterion gives essential self-adjointness in every
nonzero channel (the singular solution already fails at $|n|=1$)
and indices $(1,1)$ at zero angular momentum. Compare
[PaperLib's radial measure and test domain](https://github.com/google-deepmind/formal-papers/blob/b2c4f738f3933a9eb0929fd7f27a98fd92eaa729/PaperLib/Analysis/UnboundedOperator/RadialBessel.lean#L481-L542)
and [deficiency spaces and indices](https://github.com/google-deepmind/formal-papers/blob/b2c4f738f3933a9eb0929fd7f27a98fd92eaa729/PaperLib/Analysis/UnboundedOperator/RadialBesselDeficiency.lean#L1018-L1094)
(reading: definitions and theorem passages, $\sigma=n^2$).
For the Bessel conventions see [DLMF §10.40(i)](https://dlmf.nist.gov/10.40#i)
and [§10.31, Eq. 2](https://dlmf.nist.gov/10.31#E2) (reading: formulas).

For $n=0$ and $w=h(0)f$, Cauchy–Schwarz gives

$$
 rf'(r)=B-\int_0^r t w(t)\,dt,\qquad
 |rf'(r)-B|\le (r/\sqrt2)\|w\|_{L^2((0,r),t\,dt)} .
$$

The integral converges, giving the constant $B$. Integrating once more
gives $f(r)=A+B\log(r/\ell_0)+o(r)$ for any reference length
$\ell_0\gt 0$. With the inner product linear in its second slot,
$\langle f,hg\rangle-\langle hf,g\rangle=\bar A_f B_g-\bar B_f A_g$.
The far endpoint contributes zero by the limit-point property. Cut off
the two zero solutions smoothly at large radius to realize arbitrary
traces. Thus the closed minimal domain has both traces zero, and the
self-adjoint domains are the maximal-domain restrictions

$$
 B=0\quad\text{or}\quad A=bB,\quad b\in\mathbb R,\qquad
 \ell=\ell_0e^{-b}.
$$

Indeed the self-adjoint trace lines equal their own annihilators in
this boundary form. The Friedrichs extension has $B=0$ since a nonzero
$B$ makes $\int_0^1 |f'|^2r\thinspace dr$ infinite. The whole-plane free domain
$H^2(\mathbb R^2)$ gives this same radial extension by continuity at
zero and self-adjointness. Denote the direct sum with the finite-$b$
condition by $h_\ell$, using the square-summable graph norms.

**Matching the resolvent.** Write $v_q(r)=K_0(qr)$ for $q\gt 0$.
The inverse transform of $(|k|^2+q^2)^{-1}$ is $v_q/(2\pi)$.
Indeed integrate the heat kernel $(4\pi t)^{-1}\exp(-r^2/(4t))$
against $e^{-q^2t}dt$ and use
[DLMF 10.32.10](https://dlmf.nist.gov/10.32#E10) (reading: formula).
The integral also converges in $L^2$ since the heat kernel norm is
$O(t^{-1/2})$. Thus $U\eta_{\infty,-\alpha q^2}$ has radial
coefficient $v_q/(\sqrt{2\pi}\alpha)$ in channel zero. The denominator
above tends to $\log(q/\kappa)/(2\pi\alpha)$. For radial input $g$
in that channel the transformed limiting resolvent therefore gives

$$
 f=f_{\rm free}+c_q v_q,\qquad
 f_{\rm free}=(\alpha h_{\rm F}+\alpha q^2)^{-1}g,\qquad
 c_q=\frac{\langle v_q,g\rangle}{\alpha\log(q/\kappa)} ,
$$

where $h_{\rm F}$ is the free radial operator and $q\ne\kappa$.
Evaluation of the free convolution at zero gives
$f_{\rm free}(0)=\langle v_q,g\rangle/\alpha$ in radial normalization.
Put $b_q=\log(q\ell_0/2)+\gamma$. The expansion
$v_q=-\log(r/\ell_0)-b_q+o(1)$ gives

$$
 B=-c_q,\qquad A=f_{\rm free}(0)-b_qc_q=-b_\kappa c_q .
$$

This is $A=b_\kappa B$ even when $c_q=0$. Off zero the added term
solves the homogeneous equation. Hence at $q\gt \kappa$ the transformed
resolvent maps into this domain and is a right inverse of
$\alpha(h_\ell+q^2)$. Self-adjointness and surjectivity give zero
kernel. Equality at this one resolvent point proves

$$
 U H_\kappa U^{-1}=H_\ell:=\alpha h_\ell,\qquad
 \ell=2e^{-\gamma}/\kappa .
$$

As a normalization check, $U\phi_\kappa=(\kappa/\sqrt\pi)K_0(\kappa r)$
in the full plane. The eigenvalue is $-s^2\kappa^2/(2m)$.

**Which phase?** Take $r/L$ as the numerical radial coordinate in
PaperLib, with length unit $L\gt 0$. Its
[mode](https://github.com/google-deepmind/formal-papers/blob/b2c4f738f3933a9eb0929fd7f27a98fd92eaa729/PaperLib/Analysis/UnboundedOperator/RadialBesselDeficiency.lean#L780-L792)
uses the [Macdonald integral](https://github.com/google-deepmind/formal-papers/blob/b2c4f738f3933a9eb0929fd7f27a98fd92eaa729/PaperLib/Analysis/SpecialFunctions/ComplexBesselK.lean#L55-L66).
The [extension domain](https://github.com/google-deepmind/formal-papers/blob/b2c4f738f3933a9eb0929fd7f27a98fd92eaa729/PaperLib/Analysis/UnboundedOperator/RadialBesselDeficiency.lean#L1250-L1315)
adds to the closed minimal domain the line through
$u_++e^{i\rho}u_-$, where $u_\pm=K_0(e^{\mp i\pi/4}r/L)$
(reading: source definitions and domain theorem). The common factor
$L^{-1}$ from the unitary change of units does not change the line.
These solve $h(0)u_\pm=\pm iL^{-2}u_\pm$ and have equal norms by
conjugation. With $C=\log(2L/\ell_0)-\gamma$ their trace pairs are
$(C\pm i\pi/4,-1)$. For $z=e^{i\rho}\ne-1$ the ratio is

$$
 b=-C-\frac{i\pi}{4}\frac{1-z}{1+z}
   =-C-\frac{\pi}{4}\tan(\rho/2),\qquad
 \log(\kappa L)=-\frac{\pi}{4}\tan(\rho/2).
$$

At $z=-1$ the traces are $(i\pi/2,0)$, giving Friedrichs. In
particular $\rho=0$ corresponds to $\kappa L=1$.

**Dilation and time evolution.** For $\lambda\gt 0$ the unitary
$D_\lambda f(r)=\lambda f(\lambda r)$ preserves maximal-domain
regularity and sends $(A,B)$ to $(\lambda(A+B\log\lambda),\lambda B)$.
Its inverse gives equality of the corresponding domains. Thus

$$
 b'=b+\log\lambda,\qquad \ell'=\ell/\lambda,\qquad
 h_{\ell/\lambda}D_\lambda=\lambda^2 D_\lambda h_\ell .
$$

The Friedrichs domain is invariant. Already before the limit, the
momentum dilation $f(k)\mapsto\lambda^{-1}f(k/\lambda)$ sends
$\chi_K$ to $\lambda^{-1}\chi_{\lambda K}$ and the coupling depends
only on $K/\kappa$ at fixed $\alpha$. This gives the same intertwining
with $(K,\kappa)$ replaced by $(\lambda K,\lambda\kappa)$. Holding
$E_B$ fixed while varying $s$ instead requires
$\kappa=\sqrt{2m|E_B|}/s$, changing the domain length.

For fixed $s\gt 0$, finite $T\ge0$ and fixed $\psi\in L^2(d^2x)$,
put $\widetilde H_K=UH_KU^{-1}$. Then

$$
 \sup_{|t|\le T}\|
 (e^{-it\widetilde H_K/s}-e^{-itH_\ell/s})\psi\|\longrightarrow0 .
$$

Indeed all spectra lie above or at $E_B$. At $z_0\lt E_B$ the positive
resolvents converge in norm. On their common compact spectral interval
$[0,(E_B-z_0)^{-1}]$, the functions
$x\mapsto x\exp[-it(z_0+1/x)/s]$ extended by zero at $x=0$
form a compact set in the uniform norm as $|t|\le T$ varies.
Polynomial approximation and a finite net give uniform operator-norm
convergence for these functions of the resolvents. Removing the
resolvent factor on its dense limiting range costs at most the norm
of the resolvent difference times the input norm. Unitarity gives the
claim by density. The same proof by a finite net covers compact sets
of states. Compare [PaperLib's uniform theorem](https://github.com/google-deepmind/formal-papers/blob/b2c4f738f3933a9eb0929fd7f27a98fd92eaa729/PaperLib/Analysis/UnboundedOperator/UniformTrotter.lean#L352-L366)
(reading: statement and application of the resolvent change of point),
using the singleton state and times $[-T/s,T/s]$ with the negative
time argument for Schrödinger evolution. These are source comparisons.
The operator identification and convergence here are written proofs,
without an independent Lean build or transitive axiom audit.

If $\psi_K\to\psi$ strongly, using $\psi_K$ on the cutoff side costs
at most $\|\psi_K-\psi\|$ more. The flat $UO_K$ fails this hypothesis
already at time zero. No joint $s\downarrow0$ limit follows. The
[constructive lifting question](lipschitz-certificate-quantum-lift.md#constructive-lifting-the-conjecture-and-its-quantifiers)
must specify how the contact datum is supplied or selected.

#### The two orders of a decay-rate limit

For an energy $M\gt 0$, inverse-energy time $t\gt 0$ and $0\lt \epsilon\lt 1$,
take the positive two-atom measure
$(1-\epsilon)\mathrm d_M+\epsilon\mathrm d_{\epsilon M}$, with
Laplace transform $C_\epsilon(t)=(1-\epsilon)e^{-Mt}+\epsilon e^{-\epsilon Mt}$. Factoring the slow exponential gives

$$
r_\epsilon(t)=-\frac{\log C_\epsilon(t)}{t}
=\epsilon M-\frac{1}{t}\log\!\left(\epsilon+
      (1-\epsilon)e^{-(1-\epsilon)Mt}\right).
$$

The bracket is between $\epsilon$ and $1$. Thus
$\epsilon M\le r_\epsilon(t)\le\epsilon M+t^{-1}\log(1/\epsilon)$,
and the large-time rate at fixed cutoff is $\epsilon M$. At fixed
$t>0$, $C_\epsilon(t)\to e^{-Mt}$ by continuity, so the cutoff-first
rate is $M$. In particular,

$$
\lim_{\epsilon\downarrow0}\lim_{t\to\infty}r_\epsilon(t)=0,
\qquad
\lim_{t\to\infty}\lim_{\epsilon\downarrow0}r_\epsilon(t)=M .
$$

The atom at $\epsilon M$ has vanishing weight and eventually lies
below any fixed $E_->0$. This family lacks the common support
bound of the spectral transfer criterion. The contact calculation
exhibits vanishing weight with a fixed pole energy. The time
calculation exhibits it with an energy tending to zero.

#### What one-dimensional scattering fixes

Boya and Rivero work on the line, with a spatial cutoff length $a$
and free Schrödinger dynamics outside $(-a,a)$. The zero-range
operators are self-adjoint realizations of
$H_1=-(s_1^2/2m_1)\thinspace d^2/dx^2$ off the origin on $L^2(\mathbb R,dx)$.
The mass $m_1$ and action $s_1$ are supplied. Use their convention
$S(k)=\left(\begin{smallmatrix}T_r&R_l\cr R_r&T_l\end{smallmatrix}\right)$,
so the second column gives the outgoing amplitudes for incidence from
the left. The dimensionless variable is $\tilde k=ak$ and
$S(k)=\tilde S(ak)$. With $a\mapsto ae^\tau$, equality at each
physical $k$ gives

$$
\tilde S^{\,\tau}(\tilde k)=\tilde S(e^{-\tau}\tilde k).
$$

At a fixed point this equality for every rescaling makes $S$ constant
in the wave number. For constant unitary $S$, the paper's condition
$S^\dagger=QSQ$ with $Q=\left(\begin{smallmatrix}0&1\cr 1&0\end{smallmatrix}\right)$
makes $QS$ Hermitian and unitary. Eigenvalues both $+1$ or both
$-1$ give the isolated points $S=\pm Q$. In the time-reversal-invariant
sector $S$ is real. For the remaining eigenvalue pair $(+1,-1)$,
$QS$ is real symmetric with trace zero and has the form
$\left(\begin{smallmatrix}u&v\cr v&-u\end{smallmatrix}\right)$,
$u^2+v^2=1$. With $u=\sin\varphi$, $v=\cos\varphi$, left multiplication
by $Q$ gives the fixed-point circle

$$
S_\varphi=\begin{pmatrix}\cos\varphi&-\sin\varphi\\
                          \sin\varphi&\cos\varphi\end{pmatrix}.
$$

Allowing a complex off-diagonal entry of $QS$ gives the
two-sphere of trace-zero Hermitian unitaries in the general case.
[Boya and Rivero, arXiv:hep-th/9411081v1, §§2–3, Eqs. (1), (9), (12)–(16)](https://arxiv.org/pdf/hep-th/9411081)
(reading: passage).

For a realization of $S_\varphi$, take square-integrable functions
of Sobolev class $H^2$ on each half-line. For real $\lambda\ne0$
impose $\psi(0+)=\lambda\psi(0-)$ and
$\psi'(0+)=\lambda^{-1}\psi'(0-)$. The two conditions preserve the
boundary Wronskian and give a maximal subspace on which the boundary
form vanishes, so they define a self-adjoint domain. Left incidence
with $\psi=e^{ikx}+R_l e^{-ikx}$ on the left and $T_l e^{ikx}$ on
the right gives $T_l=\lambda(1+R_l)=\lambda^{-1}(1-R_l)$.
Solving and interchanging the half-lines gives

$$
 T_l=T_r=\frac{2\lambda}{1+\lambda^2},\qquad
 R_l=-R_r=\frac{1-\lambda^2}{1+\lambda^2}.
$$

This covers the circle when the transmission is nonzero. Its two
fully reflecting points use a Dirichlet half-line and a Neumann
half-line, with reflection amplitudes $-1$ and $+1$, respectively.
Both halves Neumann give $+Q$ and both Dirichlet give $-Q$. The
quadratic form is $(s_1^2/2m_1)\int|\psi'|^2 dx$ on the operator
domain, since integration by parts cancels the two origin terms for
matching by $\lambda,\lambda^{-1}$ and they vanish individually for
Dirichlet or Neumann data. These fixed points have no negative
binding energy.

One reference datum is the full matrix $S(k_0)$ of complex
amplitudes at a prescribed physical wave number $k_0>0$. A value
on the circle fixes its angle modulo $2\pi$ within the fixed-point
family by $(T_l,-R_l)=(\cos\varphi,\sin\varphi)$. The matrices
$\pm Q$ select the isolated points. Time reversal alone leaves
the circle angle free. Matching only $|T_l(k_0)|^2$ generally
leaves several choices. Away from fixed points a matrix at one
wave number supplies a reference condition on $S(k)$, leaving its
other wave numbers undetermined by that condition alone.

The surviving scattering source can be a fixed incoming left
packet $f(k)(0,1)^{\mathsf T}$ with $f$ smooth and supported near
$k_0$ on $k>0$, and $\int_0^\infty |f(k)|^2\,dk=1$. The outgoing
packet has components $(R_l(k)f(k),T_l(k)f(k))^{\mathsf T}$ and
unit norm by unitarity. The fixed-point comparison follows these
amplitudes in one spatial dimension. In two spatial dimensions,
the dimensionless coupling $g_K/(4\pi\alpha)$ is
$1/\log(1+K^2/\kappa^2)$ and runs logarithmically at fixed $\kappa$.
The binding wave number fixes the subtracted contact Hamiltonian
at the independently supplied $s$. The fixed unit source $\phi_b$
then detects its pole. The matched scattering matrix and the
matched binding wave number each leave their respective phase-action
input free.

### 4c. What a second-order point could mean

**Correction (2026-10-02).** A divergent correlation length is a
necessary scaling signal for a continuum limit with a fixed nonzero
physical mass, not a proof that a continuum theory exists. The original
assertion that a second-order point automatically produces a continuum
limit, and the equivalence with uniqueness of the asymptotically free
limit, are withdrawn.

If a positive dimensionless local spectral mass $m_{\rm lat}(g)$ tends to zero
as $g\to g_{\ast}>0$, one can *choose* $a(g)=m_{\rm lat}(g)/M$ to keep the
inverse-length scale $M>0$ fixed. Then
$\Delta(g)=\hbar cM$ and $\xi_t/a=1/m_{\rm lat}\to\infty$.
This choice supplies scale matching only. Convergence of renormalized
correlators, positivity, axioms and nontriviality remain open for this
finite-coupling trajectory.
Moreover, diverging length alone does not specify transition order.

An asymptotically free trajectory instead approaches $g=0$ with
$a\Lambda_{\rm lat}(g)\to0$ as described in
§5 below.
A possible finite-$g_{\ast}$ scaling limit would be a different trajectory;
T2′ alone classifies neither continuum limits nor universality classes.
Numerically, the fundamental--adjoint plane of $SU(3)$ exhibits scalar
softening consistent with a critical endpoint and a $\phi^4$ continuum
interpretation ([Heller 1995](https://arxiv.org/abs/hep-lat/9508009),
reading: abstract). This is evidence for that interpretation, not a
constructed scalar continuum theory or a theorem for the Wilson axis.

### 4d. The abelian case: action, phase and transition order

The strong-coupling theorem applies to compact $U(1)$: in the
normalization $-\Delta$ has eigenvalues $n^2$, so
$C_2(R_{\min})=1$ and the defining representation has dimension one.
[The T2 note](strong-coupling-uniform-gap.md) (reading: full-read)
gives the KS bound

$$\delta(g;N_s,U(1))\ge\gamma\frac{g^2}{2},\qquad
g^4\ge\frac{24}{\beta_*},$$

with existential constants $\gamma,\beta_{\ast}\gt 0$ independent of volume.
This proves a strong-coupling half-line is contained in $\mathcal G$,
not that $\mathcal G$ is exactly a half-line.

For four-dimensional Euclidean compact $U(1)$,
[Guth](https://doi.org/10.1103/PhysRevD.21.2291) proves a nonconfining
weak-coupling phase for the **Villain** action (reading: abstract);
[Fröhlich--Spencer](https://doi.org/10.1007/BF01213610) establishes a
massless Coulomb phase in the setting recorded in
[B78](../references/batches/B78.md) (reading: abstract). Those phase
results do not determine transition order or a continuously vanishing
confined-phase mass. They also do not establish the exact set
$\mathcal G_{U(1)}=(g_c,\infty)$ for the KS operator defined here;
that translation would need its own proof.

For the standard four-dimensional **Wilson** action, numerical evidence
supports a **weakly first-order** zero-temperature bulk transition
([Vettorazzo--de Forcrand 2004, §§2--3](https://arxiv.org/html/hep-lat/0409135v2),
reading: passage). This replaces the erroneous second-order assertion.
The Maxwell description belongs to the weak-coupling massless phase;
no Maxwell continuum construction at the transition endpoint is
established here. A massless phase over an interval also defeats the
original identification of every gapless coupling with a transition point.

The abelian comparison remains useful: group-independent strong-coupling
gap arguments alone do not supply weak-side control. The commutator
potential of [G07, §3](low-dimensional-mass-gap.md), the local-observable
restriction of [the upper-bound note, Proposition 6](lattice-gap-upper-bounds.md),
and the formal valley calculation of [the valley note, §3b](torus-valley-potential.md)
are distinct ingredients with distinct scopes. None is by itself a
proof of a nonabelian infinite-volume or continuum gap, or of the global
shape of either group's gapped set.

### 4e. Openness and closedness

For any subset of the connected interval $(0,\infty)$,

$$\mathcal G=(0,\infty)\quad\Longleftrightarrow\quad
\mathcal G\ne\varnothing\ \text{and}\ \mathcal G\text{ is open and closed}.$$

This is a topological fact, not a regularity theorem for $c(g)$.

| property | status | what it would take |
| --- | --- | --- |
| $\mathcal G\ne\varnothing$ | proved by T2: $[g_0,\infty)\subset\mathcal G$ | [strong-coupling theorem](strong-coupling-uniform-gap.md) |
| $\mathcal G$ open | unproved globally; $(g_0,\infty)$ is a known interior region | volume-uniform stability under changes of $g$ |
| $\mathcal G$ closed | unproved; sufficient for T2′ if openness holds | positivity at every finite limit point of gapped couplings, with control preventing lower bounds from collapsing |

**Correction (2026-10-02): later locality result.** The original text
left a Lieb--Robinson extension for the unbounded electric terms as the
next obstacle. [The later locality note, §§1--2](lieb-robinson-kogut-susskind.md)
(reading: full-read) treats the commuting on-link electric terms in the
interaction picture, leaving bounded finite-range plaquette interactions
with unchanged support and norm. This addresses the locality ingredient;
no numerical velocity or clustering-length estimate from that note is
needed here. Its §5 also explains why locality alone does not prove gap
stability: the cited stability route has additional hypotheses not
verified at general finite KS coupling, including frustration-freeness.
No universal assertion that every stability theorem requires that
hypothesis is intended.

Closedness alone is not T2′ without openness, and excluding the two
originally proposed scenarios would not establish either property.
Finite-volume analytic dependence provides neither estimate. T2′
would give a KS lower-gap function at fixed coupling. T3 would still
need physical scaling and transfer to the Wilson vacuum of T4.

## 5. T3: the scaling limit, as one asymptotic statement

Use the Wilson history, volume subsequence $L_j$ and vacuum $\omega$
of §4b. At cutoff spacing $a_k$ let $\mathcal T_{j,k}$ be the
one-time-step Wilson transfer operator on the physical gauge-invariant
space for the spatial box of side $L_j$. Write $\lambda_0$ for its
vacuum eigenvalue and $\lambda_1$ for its spectral supremum on the
vacuum-orthogonal subspace. The transfer Hamiltonian acts on the
positive spectral subspace of $\mathcal T_{j,k}$. A step is Euclidean
time $a_k/c$. On this subspace the vacuum-normalized operator is

$$
\mathcal T_{j,k}/\lambda_0=e^{-(a_k/\hbar c)H^{\rm W}_{j,k}}.
$$

The spectral theorem gives the dimensionless gap
$\delta_{\rm W}(j,k)=-\log(\lambda_1/\lambda_0)$ and the physical
energy gap $(\hbar c/a_k)\delta_{\rm W}(j,k)$.

**T3.** For the chosen sequence and vacuum $\omega$, does the ordered
limit satisfy

$$
\lim_{j\to\infty}\lim_{k\to\infty}(\hbar c/a_k)\delta_{\rm W}(j,k)
 =\Delta_\omega,\qquad
0<\frac{\Delta_\omega}{\hbar c\Lambda_{\rm lat}}<\infty?
$$

Here $\Delta_\omega=\inf\sigma(H_\omega| _{\Omega_\omega^\perp})$ for
the physical time-translation Hamiltonian $H_\omega$ of that Wightman
sector. The scale $\Lambda_{\rm lat}$ is a fixed positive inverse
length in the matched lattice scheme. The inner limit removes the cutoff at
fixed physical period. The outer limit follows the chosen volume
subsequence. Section 4b gives sufficient spectral-measure hypotheses
for identifying the edges. Equality of the answers across choices of
subsequence or vacuum requires a comparison of those limits.

The earlier KS scaling formula uses the conventional weak-coupling
coordinate $g$ and cutoff scale $\mu=1/a$. For
$\beta(g)=d g/d\log\mu=-b_0g^3-b_1g^5+O(g^7)$, the pure $SU(N)$
coefficients are $b_0=11N/(48\pi^2)$ and
$b_1=34N^2/(3(16\pi^2)^2)$.
[Caswell's two-loop calculation](https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevLett.33.244/fulltext)
(reading: passage).
Expanding the reciprocal and integrating gives

$$
\begin{aligned}
\frac{d\log\mu}{dg}
  &=-\frac{1}{b_0g^3}+\frac{b_1}{b_0^2g}+O(g),\\
\log\frac{1}{a\Lambda_{\rm lat}}
  &=\frac{1}{2b_0g^2}+\frac{b_1}{2b_0^2}\log(b_0g^2)+O(g^2),
\end{aligned}
$$

with the integration constant absorbed into $\Lambda_{\rm lat}$.
Exponentiating the negative of this expression gives the dimensionless
scale $\rho(g)=a\Lambda_{\rm lat}=(b_0g^2)^{-b_1/(2b_0^2)} e^{-1/(2b_0g^2)}[1+O(g^2)]$. For $SU(3)$,
$b_0=11/(16\pi^2)\simeq0.06966$,
$b_1/(2b_0^2)=51/121\simeq0.4215$ and
$1/(2b_0)=8\pi^2/11\simeq7.178$. Thus

$$\rho(g)=(b_0g^2)^{-51/121}e^{-8\pi^2/(11g^2)}[1+O(g^2)].$$

The KS ratio $\delta_\infty(g)/\rho(g)$ first requires the volume
limit $\delta_\infty(g)=\lim_{N_s\to\infty}\delta(g;N_s,G)$ at fixed
$a$ and $g$. Taking $g\to0$ with $a=\rho(g)/\Lambda_{\rm lat}$
then makes the ratio the KS energy gap in units $\hbar c\Lambda_{\rm lat}$.
A finite positive ratio requires the KS gap to vanish with the same
asymptotic factor as $\rho(g)$ and a finite positive prefactor. T2′
gives positivity of a volume liminf and leaves convergence and that
scaling rate open. Using this formula for T3 needs matching of the
full-link or Gauss-law KS spectrum to the physical Wilson transfer
spectrum, matching of the coupling convention and $\Lambda_{\rm lat}$
to the submitted trajectory, and estimates justifying the change
from volume-first to cutoff-first. The assessments give no such
spectral or scale comparison.

**The conditional small-volume corner.** The weak-volume regime is
$L\Lambda_{\rm lat}\ll1$. Homogeneity of the constant-mode matrix
Hamiltonian gives the candidate scale $g(L)^{2/3}\hbar c/L$. The
[positive matrix gap](low-dimensional-mass-gap.md) is proved here for
$SU(2)$; an $SU(3)$ substitution supplies group constants, not the
missing matrix theorem. Even with that input, the
[Feshbach hypotheses](weak-coupling-feshbach-reduction.md) on nonzero
modes, gauge-compatible projection and uniform errors must be proved
before transferring the scale to the field theory. Lüscher's expansion
(*Nucl. Phys. B* **219** (1983) 233, abstract-level reading) is source
orientation, not a verification of those hypotheses here.

If small-volume comparison and continuum reconstruction hold in a declared
sector $\mathcal C$, the candidate sector gap obeys

$$z_{\mathcal C}(L)=\frac{\Delta_{\mathcal C}(L)L}{\hbar c}
=\delta_{1,\mathcal C}g(L)^{2/3}[1+O(g(L)^{2/3})]\quad(L\to0).$$

This is not automatically the full finite-box gap. The
[periodic holonomy countertest](torus-valley-potential.md#a-centre-odd-variational-countertest)
has a much smaller centre-sector splitting. The sector, physical observable
algebra and projection must match before transferring a local matrix spacing.
Separately, if the infinite-volume physical gap is a finite positive
energy $m$ and the finite-volume gaps converge to it, then
$z(L):=\Delta(L)L/(\hbar c)\sim mL/(\hbar c)$ as $L\to\infty$. Neither endpoint proves a
monotone interpolation, excludes intervening behavior or constructs
the continuum theory. Lüscher--Münster's crossover near $z\simeq2$
(*Nucl. Phys. B* **232** (1984) 445, abstract) remains a historical
orientation; the [one-loop valley calculation](torus-valley-potential.md)
does not establish that crossover as a spectral theorem.

## 6. T4: existence

For every compact matrix gauge group $G$ with simple Lie algebra,
`YangMills.jointExistence` chooses a free Maxwell reference and one
four-dimensional Wilson lattice history. Its trajectory, lattice
insertions and fixed-volume correlation data are chosen before the
volume sequence. At each fixed allowed physical period the full
ultraviolet limit is taken along the specified cutoff history, on
separated insertions with tests fitting the volume. For every strictly
increasing sequence of allowed volume indices $p_j$, there is a
strictly increasing sequence of indices $i_j$ so that $p_{i_j}$
gives a common infinite-volume limit for the whole correlation hierarchy.
The smeared and separated pointwise Wilson limits give the unselected
hierarchy. A vacuum sector of that hierarchy gives a reconstructed
Wightman theory with a cyclic vacuum, spectrum condition, covariance
and locality. [Frozen theorem](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/Comparators/Existence/Challenge.lean),
[`Construction.Realizes` and `ContinuumLimit`](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Existence.lean),
and the [25 November pure-gauge assessment](https://github.com/yang-mills-group/submissions/blob/main/docs/assessments/november-4-assessment.pdf)
(reading: passages).

The November port proves the independent Osterwalder--Schrader check
for the selected centered stress-trace Schwinger functions $S_n$ of
the same checked witness. The joint Schwartz tests on
$(\mathbb R^4)^n$ vanish to all orders on every coincidence diagonal.
The predicates are E0 (temperedness, linearity and reality), E1
(translations and proper Euclidean rotations), E2 (reflection
positivity for ordered positive-time tests), E3 (permutation symmetry)
and E4 (spatial clustering). The E0′ check normalizes the zero-point
function and bounds each $|S_n(f)|$ by
$\alpha\beta^n(n!)^\gamma\max_{k,\ell\le ns}p_{k,\ell}(f)$ for common
constants $\alpha,\beta\gt 0$, $\gamma\in\mathbb R$ and $s\in\mathbb N$,
using the joint Schwartz seminorms $p_{k,\ell}$. Independent positivity
for every field on arbitrary test functions across the diagonals is
outside this check. Contact terms are invisible to these flat tests.
[November OS port](https://github.com/yang-mills-group/submissions/blob/main/reviews/openai-20261104/docs/november-port.md#the-os-comparison)
(reading: passage and linked axiom declarations).

The construction carries a conserved symmetric stress tensor with
translation and rotation Ward identities, an asymptotic OPE on the
local fields, and a renormalized free Maxwell short-distance limit on
compact sets of separated shapes, uniform across phases for all
sufficiently small radii. For the selected vacuum write $\tau$ for
the vacuum-centered trace and $C_\tau(r)$ for its two-point function
at times $-r/2$ and $r/2$, both at the spatial origin. In the
source's length convention the trace-anomaly law is

$$
\lim_{r\downarrow0}r^8(\log r^{-1})^2 C_\tau(r)
  =\frac{3\dim_{\mathbb R}\mathfrak g}{\pi^4}>0.
$$

It supplies nonzero local correlations at short distance.
[Pure-gauge assessment](https://github.com/yang-mills-group/submissions/blob/main/docs/assessments/november-4-assessment.pdf)
and [formal trace law](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean)
(reading: passages).

The archived November pure-gauge Existence and Matching replays
compared the frozen statements and definitions. Lean's default kernel
accepted both proofs, with axiom audits reporting `propext`,
`Classical.choice` and `Quot.sound`. The independent combined-target
run used the default kernel as well. The two-kernel comparisons
concern the massive-QCD target (Lean and Nanoda) and the chiral
$SU(5)$ target (Lean and con-ron).
[November pure-gauge verification records](https://github.com/yang-mills-group/submissions/blob/main/reviews/openai-20261104/evidence/README.md)
(reading: passage).

The group-approved [10 November existence assessment](https://github.com/yang-mills-group/YM/blob/main/docs/assessment-1.pdf)
accepts the October existence result. The November port carries those
acceptance checks to a witness of the November construction and
applies them to its own Wilson data, hierarchy and OPE reader. An
arbitrary witness of the short existential theorem is outside the
port's claim. The November summaries were prepared with AI assistance
under human supervision, and independent human review of the November
proofs and physical definitions remains limited.
[Assessment history](https://github.com/yang-mills-group/submissions/blob/main/README.md)
and [witness comparison](https://github.com/yang-mills-group/submissions/blob/main/reviews/openai-20261104/docs/november-port.md)
(reading: passages).

The November Matching target is an asymptotic estimate at each fixed
finite order $N$ against the submitted perturbative reference.
For the same calibrated fields and measured coupling $g_X(r)\to0$,
the order-$N$ truncated correlation expansion has remainder
$O(|g_X(r)|^{N+1})$ at separated shapes with fixed field and derivative
cutoffs. The whole OPE output obeys corresponding bounds at fixed
output cutoff. Constants and the small-radius threshold may depend on
the order. Series convergence is outside the theorem. Equivalence to
conventional Landau-gauge $\overline{\mathrm{MS}}$ still needs
subtraction and finite-conversion checks, control of evanescent
terms through subtraction, and identification of composite-operator
mixing. [Pure-gauge assessment, §§2--3](https://github.com/yang-mills-group/submissions/blob/main/docs/assessments/november-4-assessment.pdf)
(reading: passage).

The [25 November massive-QCD assessment](https://github.com/yang-mills-group/QCD/blob/main/docs/assessment-1.pdf)
(reading: summary and renormalization appendix) concerns $SU(3)$ with
six fundamental Wilson Dirac flavours and the full quark determinants.
Its six positive distinct masses are fitted scheme outputs in
reference units. Conventional current normalization, including contact
terms, and the conversion of the fitted masses and coupling to
physical units and a conventional scheme remain open.

The [25 November chiral assessment](https://github.com/yang-mills-group/chiral/blob/main/docs/assessment-1.pdf)
(reading: summary and Appendix A) concerns $SU(5)$ with three
left-handed generations in $\mathbf{10}\oplus\overline{\mathbf5}$.
Its positivity is on the specified limiting observables, as compared
in [the one-time note, §4](constructive-qft-one-time.md#4-reflection-positivity-and-non-gaussianity).
The relation of the averaged running coupling to a physical coupling
and the interaction test against matched free composite observables
remain open, as does the physical identification of the chiral
fields and measure. The chiral replay establishes the checks for its
recorded exports. Their hashes differ from the supplied exports for
an undetermined reason.

For pure $SU(3)$, uniqueness across volume subsequences or vacuum
choices and a finite positive gap of the physical continuum
Hamiltonian remain open. T4 supplies the hierarchy and a vacuum
sector on which the separate T3 spectral comparison can be posed.

Earlier existence inputs include Balaban's finite-volume ultraviolet
stability and the infrared-cutoff construction of Magnen, Rivasseau and
Sénéor. [Balaban source archive](../docs/balaban/README.md) and
[Magnen, Rivasseau and Sénéor](https://doi.org/10.1007/BF02097397)
(reading: metadata for these results).

\clearpage

## 7. The list

| Statement | Content | Status |
| --- | --- | --- |
| T1 | finite lattice: unique physical ground state, gap $\Delta_{a,L}=(\hbar c/a)\delta(g;N_s,G)\gt 0$ | proved (Theorem 1) |
| T2 | $\delta(g;N_s,G)\ge c(N)g^2$ for $g\ge g_0(N)$, uniformly in $N_s$ | Osterwalder--Seiler for the Euclidean form. The KS form is a corollary of Yarotsky's theorem in [the strong-coupling note](strong-coupling-uniform-gap.md). |
| T2′ | Full-link KS gap has positive volume liminf at every fixed $g\gt 0$ | Open. The selected Wilson history permits a restricted question for its own couplings and physical transfer operator (§4). |
| T3 | For a chosen Wilson volume subsequence and vacuum $\omega$, the cutoff-first energy gap tends to $\Delta_\omega$ with $0\lt \Delta_\omega/(\hbar c\Lambda_{\rm lat})\lt \infty$ | Open. Requires operator, scale and spectral-measure matching, including near-edge weight (§§4b–5). |
| T4 | One four-dimensional Wilson history per compact matrix group with simple Lie algebra. Full UV limit at fixed physical volume, one common subsequence per strictly increasing allowed volume sequence, and Wightman reconstruction in a selected vacuum. | Comparator and Lean default-kernel checks. The October acceptance checks port to a November witness. Independent OS axioms and growth apply to its centered stress-trace hierarchy on diagonal-flat joint Schwartz tests. Human review remains limited. [25 November assessment](https://github.com/yang-mills-group/submissions/blob/main/docs/assessments/november-4-assessment.pdf) (§6) |
| S | small-volume corner $z(L)=\delta_1g(L)^{2/3}[1+O(g^{2/3})]$ | C133 plus Lüscher's expansion |

T2′ is stronger than the gap control needed along a weak-coupling
history. T3 requires physical spectral transfer in the order of
limits used by T4. Uniqueness across the reconstructed limits is open.

\clearpage

## Existing estimates and examined routes

For the $SU(3)$ Wilson transfer matrix, the separate sufficient bounds are
$g^2\gt 24/\log(19/18)$ (integer $g^2\gt 444$ sufficient) from
[Dobrushin](dobrushin-uniqueness-wilson.md), and
$g^2\ge6/\log(1+21/(500e^2))$ (integer $1059$ sufficient) from the
[all-representation polymer proof](wilson-strong-coupling-explicit.md).
Their physical lower rates in units $\hbar c/a$ are respectively

$$
 \log\frac1{18(e^{24/g^2}-1)},\qquad
 4\log\frac1{176(e^{6/g^2}-1)}.
$$

The latter rate additionally needs $g^2\gt 6/\log(177/176)$ to be positive.
The leading-activity figure $176$, linearization $1056$ and sufficient integer
$1059$ are different statements. Neither criterion is a phase boundary.
For KS, the explicit volume-uniform $388$ threshold is withdrawn; the
[finite-volume correction](strong-coupling-uniform-gap.md#continuous-time-histories-and-the-corrected-overlap-criterion) is
$\delta^{\rm phys}\ge(8/3)g^2-12|\mathcal P|/g^2$ under its stated lattice
restrictions. The [Yarotsky application](strong-coupling-uniform-gap.md)
retains existential volume uniformity. These are distinct operators and bounds.

The following are failures of the specified routes, not an exhaustion theorem:

| route | why it closes |
| --- | --- |
| variational upper bounds, for $m\gt 0$ | a spectral measure with all negative moments finite can have $m=0$ |
| expansion around the free theory | the bound reaches $m$ only at the confinement scale, where its coefficient is nonperturbative |
| blocking by projection | a surface-to-gap estimate worsens by $3M^2/8$ in the stated strong-coupling asymptotic; all-coupling monotonicity is not proved |
| conjugation by the flow | the spectrum is invariant; a changed local decomposition requires control of generated terms |
| flow before decimation | sup norms are bijection-invariant and spectra conjugation-invariant |
| Agmon estimate on the ground state | $\Vert \nabla V\Vert _\infty$ is extensive, so it bounds the global excess only |
| pointwise Gibbs domination | the comparison function bites only above the extensive threshold $V_{\ast}\simeq N|\mathcal P|$ |


The exact [magnetic-energy sum rule](ground-state-measure-transfer.md#common-setting-and-magnetic-identities) and
[ground-state transfer](ground-state-measure-transfer.md) remain useful
identities. A normalized isotropic Wilson estimate does not transfer verbatim
to the anisotropic KS ground state; projector convergence and matching of the
measure/observable are needed. A [flowed variational upper bound](finiteness-half-flowed-susceptibility.md)
requires a finite derivative expectation and nonzero physical susceptibility;
it is not by itself a positive lower gap.

The nonabelian matrix-model commutator valley, Gauss-law exclusion of a
c-number linear electric probe and the formal torus-holonomy potential have
different proof scopes ([matrix gap](low-dimensional-mass-gap.md),
[electric observables](lattice-gap-upper-bounds.md), [valley](torus-valley-potential.md)).
None fixes the shape of the KS gapped set or a four-dimensional continuum gap.

The [gauge atlas](halving-atlas.md) owns the refinement-depth map. A local
[action cost and background count](large-field-action-lower-bound.md) prove
no normalized rarity theorem. A [kernel tail](flow-conjugation-truncation.md#exact-continuum-variation-and-its-gauge-convention)
proves no Hamiltonian relative comparison. The
[signed operator test](large-field-operator-inequality.md) diagnoses one
localization/surface-loss construction, not every possible Hamiltonian method.
The [crossover comparison](mass-gap-openings.md#correlation-inequalities-and-the-transfer-they-require) retains what the
examined correlation and finite-certification tools would actually require.

## 8. Consequence for STATE

The assessed Wilson hierarchy makes the four-dimensional comparison
a question about one history, volume subsequence and vacuum. A
fixed-time inequality for reflected words on the unselected hierarchy
would give a common positive physical-energy lower bound. The exact
blocking decomposition isolates the reference-law covariance and the
mixed conditional correction. Both still need a relative estimate
on the growing span. The stress-trace matrices characterize the
single-channel edge in the limit of increasing delays. A finite
positive margin alone leaves that edge open. The transfer-matching
route to the exact edge still needs weight near that edge. The time-averaged
stress trace has positive weight in an explicit finite window of order
$\hbar c/r$ for every sufficiently small fixed $r$. The planar
contact comparison now identifies the domain, its change under
dilation and the fixed-action evolution limit. This one-particle
result leaves action necessity and the physical $SU(3)$ gap open.
The [strong-coupling KS theorem](strong-coupling-uniform-gap.md)
supplies T2 at its existential threshold. The three-dimensional
comparison retains its own scaling question without dimensional
transmutation.

On the actual Wilson rows the reciprocal local denominator cancels in the signed integrated sum. Lemma 33.1 gives an absolute bound for bounded trace cylinders. A relative contraction common to the dense span, hence the positive physical gap, remains open.

For each matched grid monomial, the equilibrium two-seam prediction of its time increment is $O_F(1/n)$ on the actual finite Wilson rows, uniformly on the admitted regulator tails. Improving this norm to a common exponential rate at sparse matched levels and depths would give the full physical lower bound. That infrared estimate remains open.

The one-slice question is narrowed to the sufficient thermal trace
test (S2), or the surviving signal in (S3). The Wilson tree estimate
still depends on the number of spatial sites. The uniform one-slice
construction and the physical gap remain open.
