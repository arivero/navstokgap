# One-loop torus valleys: local confinement, periodicity and spectral limits

**Sector-gap result.** For the explicitly specified flat-holonomy benchmark
$H_{\rm hol}=(\hbar c/L)[-(g^2/2)\Delta_b+2\Phi(b)/\pi^2]$ on the
$4\pi$ torus, retaining centre transformations as physical symmetries,
a centre-odd Weyl-even trial state gives
$$\Delta_{\rm hol}\le\frac{\hbar c}{L}
\frac{32C_\psi}{\pi^2v_0}\,g^{8/3}
\exp\!\left[-\frac{\pi\sqrt{v_0}}{2g}\right]$$
for all sufficiently small $g>0$. The fixed positive barrier $v_0$ and
trial constant $C_\psi$ are defined in Section 4. This rules out a
uniform positive $g^{2/3}\hbar c/L$ lower bound for that benchmark's
full Weyl-even spectrum. It does not identify the benchmark with the
compressed field-theory Hamiltonian or prove its physical gap.

In the [twisted-boundary comparison](#twisted-boundary-comparison), the
double well has two levels of one Hamiltonian. Temporal-twist projection
on the RTN box isolates the ground energies of two electric-flux sectors.
A local centre-neutral probe of the gauge vacuum has exactly zero
overlap with the charged sector accessed by RTN.

For a constant abelian $SU(2)$ background on $T^3_L$, the one-loop
zero-point energy defined by discarding the formal $m=0$ Fourier term in the
Poisson-summed expression (distinct from the physical $k=0$ oscillator) is
$$U(a)=\frac{2\hbar c}{\pi^2L}\Phi(La),\qquad
\Phi(b)=\sum_{m\in\mathbb Z^3\setminus\{0\}}
\frac{1-\cos(m\cdot b)}{|m|^4}.$$
Here $[a]=L^{-1}$. This nonnegative bounded periodic function has the
local expansion
$$U(a)=2\hbar c|a|+\frac{C_M}{3\pi^2}\hbar cL|a|^2
+O(\hbar cL^2|a|^3).$$
The first term is the four transverse zero-mode oscillators' energy;
the quadratic correction is useful input to a small-volume comparison.
The formula is exact for this specified one-loop prescription, not for
the interacting ground-state energy. A local Taylor expansion supplies
neither the global operator bound nor the nonzero-mode estimates in
[the Feshbach reduction](weak-coupling-feshbach-reduction.md).

The derivation below retains the frequency count, Fourier normalization
and symmetry argument. Weiss (*Phys. Rev. D* **24** (1981) 475, metadata)
and Lüscher (1983, abstract) are historical source leads, not independent
checks of this calculation. No novelty or full field-theory gap is claimed.

## 1. Frequencies in a constant abelian background

Let $a_i=\alpha_iT^3$, $i=1,2,3$, with $\vec\alpha\in\mathbb R^3$, and
write $a$ for $\vec\alpha$ when no confusion arises. Decompose the
adjoint fluctuation $\tilde A_i=\tilde A_i^3T^3+\tilde A_i^+T^++\tilde A_i^-T^-$.
The covariant derivative $D_j=\partial_j+[a_j,\cdot]$ acts on the neutral
component as $\partial_j$ and on the charged components as
$\partial_j\pm i\alpha_j$, so on the Fourier mode $e^{ik\cdot x}$,
$k\in(2\pi/L)\mathbb Z^3$, the charged components have covariant momentum
$k\pm a$. The quadratic form $\frac1{2g^2}\int|D_i\tilde A_j-D_j\tilde A_i|^2$
is, for a constant abelian background, the free transverse form with $k$
replaced by $k\pm a$ on the charged components, so after the usual
transverse gauge choice the frequencies are
$$\hbar\omega^{(0)}_k=\hbar c|k|\quad(\text{neutral, two polarizations}),$$
$$\hbar\omega^{(\pm)}_k=\hbar c|k\pm a|\quad(\text{charged, two polarizations each}),$$
away from shifted zero frequencies. At $k=0$ and $a\ne0$, the
background-covariant transverse condition $a\cdot\tilde A^{\pm}=0$
leaves two charged spatial polarizations; the neutral components are
the valley directions themselves: with $a=\alpha_1T^3$ along $x_1$ only, these are the
charged parts of $\tilde A_2,\tilde A_3$, four real oscillators of angular frequency $c|a|$, while the charged parts of $\tilde A_1$ are gauge
directions removed by Gauss's law. Enhanced zero modes at $a=0$ or
shifted momenta require their own treatment; this local oscillator count
is not a uniform projection across them.

**The $k=0$ term is C133.** The SU(2) matrix model of C133 with
$\vec x_1=\lambda\hat n$, $\vec x_2=\vec x_3=0$ has potential
$\tfrac12g^2(|\vec x_1\times\vec x_2|^2+|\vec x_1\times\vec x_3|^2+\cdots)$,
whose transverse Hessian at that point gives the components of
$\vec x_2,\vec x_3$ orthogonal to $\hat n$, four oscillators of
frequency $g|\lambda|/\sqrt m$; in the field-theory variables of
[G07](low-dimensional-mass-gap.md) Proposition 7 ($m=\hbar L^3/(g^2c)$, $g_B^2=\hbar cL^3/g^2$) this frequency is $c|a|$. The zero-point energy $4\cdot\tfrac12\hbar c|a|=2\hbar c|a|$ is the confining term of
G07 Theorem 6(1) and the floor of G08 Theorem 2 along the valley.

## 2. Poisson summation

The zero-point energy of the fluctuations relative to $a=0$, summing two
polarizations and both charges, is
$$U(a)=\frac{\hbar c}2\sum_{k\in(2\pi/L)\mathbb Z^3}\sum_{\rm pol=1,2}\big(|k+a|+|k-a|-2|k|\big) =\hbar c\sum_{k\in(2\pi/L)\mathbb Z^3}\big(|k+a|+|k-a|-2|k|\big),$$ where the $k=0$ term is $2\hbar c|a|$ and the neutral modes cancel.
The raw summands are nonnegative and of order $|a|^2/|k|$; their
unregularized sum diverges. Periodicity of a regulated sum alone does
not justify exchanging this sum and subtraction. We use the specific
Fourier finite-part prescription that discards the $m=0$ term below.
It restores periodicity by momentum reindexing and fixes the displayed
one-loop potential; a different prescription needs its own matching.
For $f(k)=|k|$ the distributional
Fourier transform is $\hat f(x)=\int|k|e^{-ik\cdot x}d^3k=-8\pi/|x|^4$ for
$x\ne0$ (the formula $\widehat{|k|^\alpha}=2^{\alpha+3}\pi^{3/2}\frac{\Gamma((3+\alpha)/2)}{\Gamma(-\alpha/2)}|x|^{-3-\alpha}$
at $\alpha=1$, with $\Gamma(-\tfrac12)=-2\sqrt\pi$), and
$$\sum_{k\in(2\pi/L)\mathbb Z^3}f(k+a)=\Big(\frac L{2\pi}\Big)^3\sum_{m\in\mathbb Z^3}\hat f(mL)\,e^{im\cdot La}$$
with the $m=0$ symbol a prescription-dependent subtraction, not a separately
evaluable distributional Fourier value. Hence
$$U(a)=\hbar c\Big(\frac L{2\pi}\Big)^3\sum_{m\ne0}\Big(-\frac{8\pi}{L^4|m|^4}\Big)\big(e^{im\cdot La}+e^{-im\cdot La}-2\big) =\frac{2\hbar c}{\pi^2L}\sum_{m\ne0}\frac{1-\cos(m\cdot La)}{|m|^4}=\frac{2\hbar c}{\pi^2L}\Phi(La).$$
Matching a lattice dispersion to this continuum one-loop expression
requires a separate cutoff estimate. No uniform relative
$O(a_{\rm lat}^2/L^2)$ error follows merely from the nonzero Fourier
indices.

Properties of $\Phi$: it is nonnegative, periodic with period $2\pi$ in
each component, invariant under the cubic group, bounded by
$2\sum'|m|^{-4}$, and zero exactly on $2\pi\mathbb Z^3$.

## 3. Expansion at the origin and the sign of the correction

$\Phi$ is not smooth at $0$. Its Laplacian is the periodic Green's
function $G(b)=\sum'_me^{im\cdot b}|m|^{-2}$, which has the Coulomb
singularity $2\pi^2/|b|$ at the origin (from $\int d^3m\,e^{im\cdot b}|m|^{-2}$)
and a finite remainder: $G(b)=2\pi^2/|b|+C_M+O(|b|^2)$, where $C_M$ is the
constant term of the periodic Coulomb Green's function of the cubic
lattice, the analytically continued Epstein sum $\sum'_m|m|^{-2}$.
Since $\Delta(\pi^2|b|)=2\pi^2/|b|$, the function $\Phi-\pi^2|b|$ has
Laplacian $C_M+O(|b|^2)$ near $0$, and the only quadratic form with cubic
symmetry and Laplacian $C_M$ is $\tfrac16C_M|b|^2$; so
$$\Phi(b)=\pi^2|b|+\tfrac16C_M|b|^2+O(|b|^3),\qquad
U(a)=2\hbar c|a|+\frac{C_M}{3\pi^2}\,\hbar cL|a|^2+O(\hbar cL^2|a|^3).$$ The linear term $2\hbar c|a|$ is the $k=0$ contribution of Section 1, so the nonzero modes contribute $$U_\perp(a)=U(a)-2\hbar c|a|=\frac{C_M}{3\pi^2}\hbar cL|a|^2+O(\hbar cL^2|a|^3),$$
with $C_M<0$ for the cubic lattice (lattice-sum tables; the sign is not
re-derived here and affects only the direction of a subleading
correction). In the rescaled variables $a=g^{2/3}\xi/L$ this is
$\frac{C_M}{3\pi^2}g^{4/3}|\xi|^2\,\hbar c/L$, of relative order $g^{2/3}$ to the zero-mode Hamiltonian $g^{2/3}h_3\,\hbar c/L$: the size that (H3) of the
formal local power counting suggests for the Feshbach reduction. The
coefficient is identified for this one-loop prescription, not for the
full compressed-operator gap hypothesis (H3).

## 3a. General constant backgrounds at quadratic order

The following extension is conditional: suppose a specified gauge-fixed
nonzero-mode determinant, including its longitudinal and ghost contributions,
defines a smooth even gauge-invariant one-loop function near the trivial
background and is matched to the same Fourier prescription as the abelian
calculation. An unfixed Hessian at a general noncommuting off-shell
background does not automatically have these properties. Under that
assumption its quadratic term is constrained by symmetry. It is
invariant under the constant gauge transformations, which rotate the
three colour vectors $\vec a_i$ simultaneously, under the cubic group
acting on the spatial index, and under $a\to-a$. The quadratic
invariants of $(\vec a_1,\vec a_2,\vec a_3)$ under $SO(3)_{\rm colour}$
are the bilinears $\vec a_i\cdot\vec a_j$, and the only cubic-invariant
symmetric form in the spatial indices is $\delta_{ij}$, so
$$U_\perp(a)=c\,\hbar cL\sum_{i=1}^3|\vec a_i|^2+O(\hbar cL^2|a|^3),$$
with a single pure number $c$, which the abelian valley
($\vec a_i=\alpha_i\hat e_3$, $\sum_i|\vec a_i|^2=|\alpha|^2$) determines:
$c=C_M/(3\pi^2)$. The Landau-level structure of non-commuting
backgrounds cannot change this quadratic invariant within the same
smooth one-loop prescription. The remainder is at least cubic in this
local estimate. This identifies a candidate coefficient for (H3);
symmetry does not establish a cutoff-uniform expansion, a global
relative bound or the gap of the compressed operator.

## 3b. The abelian theory in the same expansion

For compact $U(1)$ the constant modes commute, the quartic potential
vanishes, and the photons are neutral, so the one-loop potential of the
holonomy is identically zero: the constant-mode Hamiltonian is the free
Laplacian on the torus of holonomies, $H_0=\frac{e^2c}{2\hbar L^3}|p|^2$
with $a$ periodic of period $2\pi/L$, spectrum $e^2\hbar c|n|^2/(2L)$,
$n\in\mathbb Z^3$, gap $e^2\hbar c/(2L)$. The abelian small-volume gap is
linear in $e^2$, not $e^{2/3}$, because there is no commutator to confine
the holonomy and no charged mode to give it a potential; with $e$ fixed
by the absence of running, the $1/L$ decay is uncompensated and the
infinite-volume theory is gapless, in agreement with the Coulomb phase
of Guth and Fröhlich--Spencer. In the nonabelian matrix model, the $g^{2/3}$ scale comes from the
kinetic/quartic commutator balance. Running of the field-theory coupling
requires a general-background renormalization and matching calculation;
it cannot be read from the commuting-valley function $U$ alone.

## 4. Saturation and central holonomies

The full one-loop potential satisfies
$0\le U\le2\hbar c\max\Phi/(\pi^2L)=O(\hbar c/L)$, and its minima
are at $La\in2\pi\mathbb Z^3$. For $SU(2)$ with adjoint charges
$\pm1$, $La=2\pi e_i$ gives fundamental holonomy
$\exp(2\pi iT^3)=-1$. With strictly periodic gauge transformations these
are distinct central holonomy configurations. Strictly periodic $SU(2)$
gauge transformations identify covering shifts by $4\pi/L$ (and Weyl
reflection), so the infinitely many covering minima represent $2^3$
central holonomy triples. If transformations
periodic only up to the centre are instead gauged, the identification
and allowed sectors change. A configuration is not itself a quantum state.

When centre transformations are global symmetries, their characters on
three torus cycles label electric-flux sectors: $\mathbb Z_N^3$ gives
$8$ labels for $SU(2)$ and $27$ for $SU(3)$. The latter has three central
holonomies per direction. These labels and the one-loop barrier scale
$O(\hbar c/L)$ determine neither spectral splittings nor spectral
weights. Tunnelling and electric-flux interpretations require the
corresponding Hamiltonian, boundary conventions and estimates; they
are not derived by counting minima.

In the isolated matrix model, balancing kinetic and quartic terms gives
$La\sim g^{2/3}$ and the energy scale $g^{2/3}\hbar c/L$. Its linear
valley term is the local limit of $U$, whereas $U$ itself saturates and
is periodic. Crucially, $U_\perp=U-2\hbar c|a|$ is **not** bounded or
periodic on the covering space: the subtracted linear term grows.
The boundedness of $U$ therefore cannot establish a global perturbation
bound for $U_\perp$ relative to the confining matrix operator. Linear confinement may control
$|a|$ and allow some form bound; the small relative bound needed for a
gap comparison has not been supplied. Nor does
a local quadratic estimate control arbitrarily large $|\xi|$ after
$a=g^{2/3}\xi/L$.

Localization near one minimum and an expansion of the full field-theory
gap require the Feshbach hypotheses and a global treatment of the
holonomy domain. The informal comparison $g(L)^{2/3}\sim1$ marks the
loss of a small parameter; it proves no delocalization, sector
coalescence or crossover at a specified value of $z=\Delta L/(\hbar c)$.

### A centre-odd variational countertest

The distinction can be proved without calculating a tunnelling asymptotic.
Take the declared scalar operator
$$h_g=-\frac{g^2}{2}\Delta_b+W(b),\qquad
W(b)=\frac{2}{\pi^2}\Phi(b),\qquad
b\in\mathbb T_{4\pi}^3=(\mathbb R/4\pi\mathbb Z)^3,$$
on flat $L^2(d^3b)$ with its periodic $H^2$ domain, and set
$H_{\rm hol}=(\hbar c/L)h_g$. Its Weyl-even subspace consists of
$f(-b)=f(b)$. Centre translations are
$(T_if)(b)=f(b+2\pi e_i)$, not gauge identifications in this model.
These commuting involutions commute with $h_g$ and with Weyl reflection.
The nonnegative bounded continuous $W$ has exactly eight zeros
$Z=(2\pi\mathbb Z)^3\bmod4\pi$, and $W(b)\le C_W|b|$ near zero.
No nonzero-mode, orbit-measure or Berry term is included in this
benchmark; matching those terms is a separate field-theory obligation.
Rayleigh quotients below use the closed quadratic form
$q_g[v]=(g^2/2)\int|\nabla v|^2+\int W|v|^2$, with domain $H^1$;
the Lipschitz cutoffs need not belong to the operator's $H^2$ domain.

Let $e_0(g)$ and $\Omega_g>0$ be the normalized ground eigenpair.
Compactness and positivity improvement give a simple ground state,
fixed by every $T_i$ and by Weyl reflection. Its energy is also the
lowest energy in the Weyl-even subspace. Fix a normalized
$\psi\in C_c^\infty(B_1(0))$, and put
$$C_\psi=\frac12\int|\nabla\psi|^2d^3z
+C_W\int|z|\,|\psi(z)|^2d^3z.$$
For $s=g^{2/3}$ small enough that $W(b)\le C_W|b|$ on $B_s$,
the normalized trial $s^{-3/2}\psi(b/s)$ gives
$$0\le e_0(g)\le C_\psi g^{2/3}. \tag{V1}$$
Indeed its kinetic energy is $g^2s^{-2}\int|\nabla\psi|^2/2$
and its potential energy is at most $C_Ws\int|z||\psi|^2$.
This is a ground-energy upper bound, not an excitation-gap estimate.

Use the flat torus distance, let $A$ be the union of the eight closed
balls of radius $r=\pi/4$ about $Z$, and define the fixed constant
$$v_0=\min_{\operatorname{dist}(b,Z)\ge\pi/4}W(b)>0.$$
Assume $g$ is small enough for (V1) and $e_0\le v_0/4$.
The Lipschitz weight
$$\rho(b)=\frac{\sqrt{v_0}}2\operatorname{dist}(b,A)$$
vanishes on $A$. The [weighted eigenfunction identity](ground-state-measure-transfer.md#weighted-estimates-and-global-magnetic-tails),
with kinetic coefficient $g^2/2$ and weight $\rho/g$, reads
$$\frac{g^2}{2}\int|\nabla(e^{\rho/g}\Omega_g)|^2
+\int\left(W-e_0-\frac{|\nabla\rho|^2}{2}\right)
 e^{2\rho/g}\Omega_g^2=0.$$
On $A^c$, its second coefficient is at least
$v_0-v_0/4-v_0/8\ge v_0/2$; on $A$ it is at least $-e_0$.
Consequently
$$\int_{A^c}e^{2\rho/g}\Omega_g^2\le\frac{2e_0}{v_0}. \tag{V2}$$
All constants here are fixed by this compact benchmark, not uniform
field-theory or continuum estimates.

Choose a real periodic Lipschitz $f=f(b_1)$ with plateaus $+1$ about
$b_1=0$ and $-1$ about $b_1=2\pi$. Interpolate linearly across the two
strips of half-width $\delta=\pi/4$ centered at $\pi,3\pi$.
Then $f(b_1+2\pi)=-f(b_1)$, $f(-b_1)=f(b_1)$,
$|f'|\le4/\pi$, and $f^2=1$ off their union $B$.
Every point of $B$ has distance at least $\pi/2$ from $A$, so (V2) gives
$$p_B:=\int_B\Omega_g^2\le\frac{2e_0}{v_0}
 e^{-\pi\sqrt{v_0}/(2g)}\le\frac12.$$

The vector $f\Omega_g$ is Weyl-even and has centre characters $(-,+,+)$.
It is orthogonal to $\Omega_g$ by the $T_1$ symmetry, and the exact
ground-state transform gives
$$\frac{q_g[f\Omega_g]-e_0\|f\Omega_g\|^2}
 {\|f\Omega_g\|^2}
=\frac{g^2}{2}\frac{\int|\nabla f|^2\Omega_g^2}{\int f^2\Omega_g^2}
\le\frac{8g^2}{\pi^2}\frac{p_B}{1-p_B}
\le\frac{32g^2e_0}{\pi^2v_0}
 e^{-\pi\sqrt{v_0}/(2g)}.$$
Rayleigh–Ritz and (V1) prove the displayed physical bound for the gap
above the vacuum in the full Weyl-even benchmark. They also upper-bound
the lowest $(-,+,+)$ sector energy above $E_0$.
In particular
$$\frac{L\Delta_{\rm hol}}{\hbar c\,g^{2/3}}
\le\frac{32C_\psi}{\pi^2v_0}g^2e^{-\pi\sqrt{v_0}/(2g)}\longrightarrow0.$$
This is an upper bound, not a matching tunnelling formula. $\square$

Even cubic symmetry alone does not remove this benchmark trial. The three
vectors $f(b_i)\Omega_g$ have different centre characters and are mutually
orthogonal, also for $q_g-e_0$. Cubic symmetry gives them equal norms and
form energies. Their sum is invariant under coordinate permutations and
sign changes and has the same Rayleigh quotient. Thus the bound also holds
in the cubic-invariant subspace when all centre characters are admitted.
This sum has no trivial-centre component, although it has no single
charged character. The
calculation concerns the declared scalar symmetry action, not an imported
classification of the full gauge-theory levels.

The trial is excluded if centre translations are gauged or the Hilbert
space is restricted to the trivial centre character. That exclusion
alone proves no $g^{2/3}$ lower bound in the remaining space. Thus H3
must name its sector, global holonomy domain, measure and projection;
a local matrix spacing cannot stand for every centre sector. Nor does
this finite-volume benchmark settle any infinite-volume gap: $g(L)$,
the full operator and the order of limits must first be identified.
The vacuum subspace cyclic for a centre-neutral local observable algebra
must also be distinguished from the full finite-box Gauss-invariant space;
the charged trial is not produced by a neutral multiplication observable.

**Source boundary.** The separation of channel energies and electric-flux
splittings is established literature, not a novelty claim. Lüscher–Münster's
1984 publisher abstract defines its $z$ using the $J^p=0^+$ sector.
Weisz–Ziemann, *Nucl. Phys. B* **284** (1987) 157–170,
[printed p. 168](https://www-library.desy.de/preparch/desy/postpr/1986/desy86-109.pdf),
passage-read, discusses electric-flux sectors, perturbative degeneracy and
tunnelling. The Koller–van Baal calculation cited there has not been read
here. The bound above is a written derivation for the declared scalar
benchmark, not a verification of that field-theory calculation.

## Twisted-boundary comparison

Keep the well geometry and the gauge box size fixed for the finite-system
comparison. Use physical Euclidean time $t_E$ in both systems, so a step
of duration $\tau$ has transfer operator proportional to
$e^{-\tau H/\hbar}$. On the isotropic RTN lattice, $L=N_s a$ and
$\tau=a/c$ for spacing $a$. Thus the negative log of a transfer-eigenvalue
ratio is a dimensionless energy difference in units $\hbar/\tau=\hbar c/a$.

| | Double well | RTN twisted $SU(2)$ box |
| --- | --- | --- |
| Operator and boundary | Schrödinger Hamiltonian of a fixed confining potential on the line, with square-integrable bound states reduced to two localized states | Wilson transfer Hamiltonian on a spatial torus of side $L$, with magnetic twist $\mathbf m=(1,1,1)$ and vacuum angle zero. RTN sampled periodic time ($\mathbf k=\mathbf 0$). |
| States compared | Lower and upper eigenstates of the same two-state Hamiltonian, with opposite parity at symmetry | Lowest states at electric flux $\mathbf 0$ and $\mathbf w=(1,1,1)$ in $\mathbb Z_2^3$ |
| Probe | Well imbalance, a parity-odd probe at symmetry | Spatial Polyakov loop winding once in each direction, including the blocked $\Phi_2$ used in the correlator |
| Readout and units | One-step eigenvalue ratio or imbalance autocorrelation gives a decay rate $\Delta_{\rm w}/\hbar$ | The sector trace ratio uses temporal-twist Fourier projection. The winding-loop ratio and corrected sign-flip count estimate $\Delta_{\rm flux}/\hbar$ under the hypotheses below. |
| Limit order | Isolate the two-level contribution at long Euclidean time at fixed potential and supplied $\hbar$. The barrier-family test varies the potential afterwards. | Take long Euclidean time at fixed $a,L$, then $a\to0$ at fixed physical $L$, then $L\to\infty$. |
| Primary passages | [Rivero, Eqs. (22)–(25)](https://a.rivero.nom.es/research/0209072.pdf) | [RTN, §§1–4](https://arxiv.org/abs/hep-lat/9302007) and [de Forcrand–von Smekal, Eqs. (3)–(6)](https://arxiv.org/html/hep-lat/0107018v2) |

### Well eigenvalues and transition weight

Use orthonormal localized states $|L\rangle,|R\rangle$ and choose their
relative phase so the tunnelling matrix element is $-J$ with $J\ge0$.
With bias $\delta=E_R-E_L$ and mean $\bar E=(E_L+E_R)/2$, the reduction is
$$
 H_{\rm w}=\begin{pmatrix}E_L&-J\\-J&E_R\end{pmatrix},\qquad
 \det(H_{\rm w}-E I)=(\bar E-E)^2-\delta^2/4-J^2.
$$
Hence $E_\pm=\bar E\pm D/2$ with
$D=\Delta_{\rm w}=\sqrt{\delta^2+4J^2}$. When $D>0$, take
$\vartheta\in[0,\pi/2]$ with $\cos(2\vartheta)=\delta/D$ and
$\sin(2\vartheta)=2J/D$. The normalized eigenvectors are
$$
 |\psi_-\rangle=\cos\vartheta|L\rangle+\sin\vartheta|R\rangle,\qquad
 |\psi_+\rangle=-\sin\vartheta|L\rangle+\cos\vartheta|R\rangle .
$$
Their off-diagonal matrix element of $H_{\rm w}$ is
$(\delta/2)\sin(2\vartheta)-J\cos(2\vartheta)=0$. The diagonal entry on
$|\psi_-\rangle$ is $\bar E-(\delta/2)\cos(2\vartheta)-J\sin(2\vartheta)
=\bar E-D/2$, fixing the level order. At symmetry with $J>0$ the states
are $(|L\rangle+|R\rangle)/\sqrt2$ and $(|R\rangle-|L\rangle)/\sqrt2$,
with splitting $2J$. For arbitrary bias $D\ge|\delta|$, with equality
when $J=0$.

The imbalance $Q=|R\rangle\langle R|-|L\rangle\langle L|$ has transition
element $\langle\psi_+|Q|\psi_-\rangle=2J/D$. After subtracting its ground
expectation, $Q_0|\psi_-\rangle=(2J/D)|\psi_+\rangle$. Thus its connected
ground autocorrelation and the transfer-eigenvalue ratio are
$$
 C_Q(t_E)=(2J/D)^2e^{-t_E D/\hbar},\qquad
 \lambda_+/\lambda_-=e^{-\tau D/\hbar}.
$$
For fully decoupled biased wells $Q$ is diagonal, and the exchange
$|R\rangle\langle L|+|L\rangle\langle R|$ has unit transition magnitude
in the two-state model. At $J=\delta=0$ the energies are degenerate.

For wells of equal classical depth with harmonic angular frequencies
$\omega_L,\omega_R$, the leading bias is
$\delta\simeq\hbar(\omega_R-\omega_L)/2$. In the dilute-instanton
approximation $J\simeq\hbar|K|e^{-S_{\rm inst}/\hbar}$, where $S_{\rm inst}$
has units of action and the one-instanton prefactor $K$ has units of
inverse time. Each factor of $\hbar$ in the energy entries converts a
frequency in the source's convention to energy. The two-state formula
is exact for the matrix. Its use for the first two Schrödinger levels
requires their isolation from higher well excitations and control of the
semiclassical reduction. [Rivero, Eqs. (22)–(25)](https://a.rivero.nom.es/research/0209072.pdf)
(reading: passage).

### Electric-flux projection and RTN estimators

Use spatial twist tensor $n_{ij}=\varepsilon_{ijk}m_k$ modulo two.
At $\mathbf m=(1,1,1)$, composing the transition functions in the two
orders around any pair of spatial cycles differs by the central sign
$-1$. Keep centre transformations around the three cycles as
symmetries on the Gauss-invariant space. At vacuum angle zero they act
as a representation $U(\mathbf k)$ of $\mathbb Z_2^3$ commuting with
the transfer operator $\mathcal T$. Inserting $U(\mathbf k)$ in the
trace glues the last time slice to the first after this centre
transformation. It gives temporal twist $n_{0i}=k_i$ and
$$
 Z(\mathbf k,\mathbf m)=\operatorname{Tr}\!\left[U(\mathbf k)\mathcal T^{N_t}\right],
 \qquad T_E=N_t\tau.
$$
Use the same normalization for all temporal twists. On a vector in the
electric-flux sector $\mathbf e'$, the operator
$P_{\mathbf e}=2^{-3}\sum_{\mathbf k}(-1)^{\mathbf e\cdot\mathbf k}U(\mathbf k)$
acts by the scalar
$$
 2^{-3}\sum_{\mathbf k}(-1)^{(\mathbf e+\mathbf e')\cdot\mathbf k}
   =\prod_{i=1}^3\frac{1+(-1)^{e_i+e'_i}}{2}
   =\mathbf 1_{\{\mathbf e=\mathbf e'\}}.
$$
Tracing the projector against the transfer evolution gives
$$
 Z_{\mathbf e}=2^{-3}\sum_{\mathbf k}(-1)^{\mathbf e\cdot\mathbf k}Z(\mathbf k,\mathbf m),
 \qquad
 \frac{Z_{\mathbf w}}{Z_{\mathbf 0}}=
 \frac{\sum_{\mathbf k}(-1)^{\mathbf w\cdot\mathbf k} Z(\mathbf k,\mathbf m)}
      {\sum_{\mathbf k} Z(\mathbf k,\mathbf m)}.
$$
This is the temporal-twist Fourier transform at fixed magnetic twist
after summing the integer winding sectors at vacuum angle zero.
[De Forcrand–von Smekal, Eqs. (3)–(6)](https://arxiv.org/html/hep-lat/0107018v2)
(reading: passage).

At finite regulator take energies from $\mathcal T$ on its positive
spectral subspace, with a common additive convention. Let
$E_0(\mathbf e)$ and $d_{\mathbf e}$ be the lowest energy and its
multiplicity in a nonempty sector. Then
$Z_{\mathbf e}=e^{-T_E E_0(\mathbf e)/\hbar}(d_{\mathbf e}+o(1))$
as $T_E\to\infty$. Factoring the lowest exponential gives this expansion
because every higher level contributes a decaying exponential and
the finite-lattice transfer trace is summable. Taking the logarithm of
the ratio gives
$$
 -\lim_{T_E\to\infty}\frac{\hbar}{T_E}\log\frac{Z_{\mathbf w}}{Z_{\mathbf 0}}
 = E_0(\mathbf w)-E_0(\mathbf 0)=\Delta_{\rm flux}(a,L).
$$
The bounded log-multiplicity term vanishes after division by $T_E$.
The projection is an alternative to the estimators in RTN, whose data
use $\mathbf k=\mathbf 0$ throughout.

The spatial loop with winding $\mathbf w=(1,1,1)$ includes the spatial
transition functions in its holonomy. A centre transformation gives a
sign for each winding through its sheet, so
$U(\mathbf k)\Phi U(\mathbf k)^{-1}=(-1)^{\mathbf w\cdot\mathbf k}\Phi$.
For a neutral vacuum $\Omega_0$, $\Phi\Omega_0$ therefore belongs to
$\mathbf w$. The finite-lattice Wilson transfer kernel at zero temporal
twist has strictly positive weights. The magnetic twist can be
represented by signs on spatial plaquettes, and integrating over
temporal links preserves strict positivity. The unique positive ground
vector is invariant under the positivity-preserving centre
transformations, so it is neutral and $\Delta_{\rm flux}(a,L)>0$ in
the nonempty charged sector. The time-slice autocorrelation of the
spatially blocked probe at finite periodic time is
$$
 G(n)=\frac{\operatorname{Tr}(\mathcal T^{N_t-n}\Phi_2
                    \mathcal T^n\Phi_2)}{Z(\mathbf 0,\mathbf m)}.
$$
Taking $N_t\to\infty$ at fixed separation $n$ projects the outer transfer
factor onto $\Omega_0$. Inserting eigenstates $|\mathbf w,j\rangle$ of
the charged sector gives the vacuum correlator
$$
 G_\infty(n)=\sum_j|\langle\mathbf w,j|\Phi_2|\Omega_0\rangle|^2
    e^{-n\tau (E_j(\mathbf w)-E_0(\mathbf 0))/\hbar}.
$$
When the correlator has positive weight, the ratio
$G_\infty(n+1)/G_\infty(n)$ is a positive weighted mean of the one-step
exponentials. Thus
$-(\hbar/\tau)\log[G_\infty(n+1)/G_\infty(n)]\ge\Delta_{\rm flux}(a,L)$.
Factoring out the lowest exponential with positive weight gives equality
in the long-separation limit if the spectral projection of
$\Phi_2\Omega_0$ onto the charged ground space is nonzero. If it vanishes,
the limit detects the lowest energy with weight in that same sector.

RTN estimated $p=\langle N_I\rangle/N_t$ from flips of the sign of a
spatially averaged winding loop along the Euclidean time slices. Its
normalized trace is $\pm1$ in the two classical minima. In the dilute
interpretation, fractional instantons and anti-instantons of charge
magnitude $1/2$ switch the sign. RTN used spatial blocking and short
cooling to reduce spurious ultraviolet flips and estimated the instanton
count by fluctuation subtraction or by separation cuts. Their independent
correlator estimate used
$G(n+1)/G(n)$ with $\Phi_2$. This time counts transfer steps along
a configuration, with a separate Monte Carlo sampling time.
[RTN preprint, §§1–4 and Eqs. (2), (3), (8), (10)](https://arxiv.org/src/hep-lat/9302007)
(reading: passages of the arXiv TeX source).

For the dilute lattice flip model let $p_0$ be the probability of a
flip on each independent link, $0<p_0<1/2$. The sign product over $n$
links is the product of the link signs, each with mean $q=1-2p_0$.
Periodicity conditions the full product of $N_t$ signs to be $+1$.
Multiplying by its indicator, one half of one plus the full product,
gives the conditional correlation
$(q^n+q^{N_t-n})/(1+q^{N_t})$. A specified link flips with conditional
probability $p_0(1-q^{N_t-1})/(1+q^{N_t})$, since after it flips the
remaining links must have negative product. In the long-time limit
$p$ tends to $p_0$ in this model and the sign correlation becomes $q^n$.
The corresponding energy estimate and its dilute limit are
$$
 \Delta_{\rm flip}=-\frac{\hbar}{\tau}\log(1-2p),\qquad
 0\le \Delta_{\rm flip}-2\hbar r
 \le\frac{2\hbar\tau r^2}{1-2p},\qquad r=p/\tau.
$$
The bound follows by summing the terms from order two in
$-\log(1-2p)$, using $1/k\le1/2$ for $k\ge2$. For independent continuous
Poisson events of rate $r$,
$\mathbb E[(-1)^{N(t_E)}]=e^{-rt_E}\sum_{k\ge0}(-rt_E)^k/k!=e^{-2rt_E}$.
This yields RTN's semiclassical $2\hbar\langle\Delta N_I\rangle/\Delta t_E$.
Equation (8) identifies $1-2p$ with the fitted correlator ratio. The
identification uses dilute flips and dominance of the charged ground
contribution, with sufficiently small finite-time effects. The Fourier
projection requires only the transfer representation and centre
symmetry above. RTN's dimensionless plot uses
$\Delta_{\rm flip}L/(\hbar c)=-N_s\log(1-2p)$.

### Ordered limits and the neutral vacuum

1. At fixed $a,L$, first take long Euclidean time as above to isolate
   $\Delta_{\rm flux}(a,L)$. The fit to a charged correlator additionally
   needs its charged overlap. The trace projection needs nonempty sectors.
2. At fixed physical $L$, compare along a matched continuum trajectory
   $a\to0$, $N_s a=L$, keeping the twist, physical coupling scale and
   time normalization fixed by the matching prescription. The missing
   cutoff estimate is convergence of the two ground energies after a
   common subtraction, or convergence of their physical difference.
   RTN's comparison across finite lattices tests scaling in its
   small-volume regime. It gives no uniform error for this limit.
3. Only after cutoff removal ask for the $L\to\infty$ behaviour. The
   winding loop extends across the box at each $L$. If the winding flux
   has the string-tension asymptotic expected in RTN Eq. (1), then
   $\Delta_{\rm flux}(L)/L\to\sqrt3\,\sigma$, where $\sigma>0$ has units
   of energy per length. The charged energy then grows with $L$.
   Controlling this asymptotic is a charged-sector problem. The
   infinite-volume local-vacuum question requires spectral matching of
   fixed-support neutral probes. [RTN preprint, §§1 and 4](https://arxiv.org/src/hep-lat/9302007)
   (reading: passages).

For a local centre-neutral observable $A$, $U(\mathbf k)A U(\mathbf k)^{-1}=A$
for every $\mathbf k$. Since $U(\mathbf k)\Omega_0=\Omega_0$, the vector
$A\Omega_0$ is invariant and $P_{\mathbf e} A\Omega_0=0$ for every
$\mathbf e\ne\mathbf 0$. In particular a centered, renormalized action
density smeared over a fixed physical region is a candidate neutral
source. A positive lower bound on its weight in a compact energy
window, carried through matched weak spectral-measure limits at fixed
$L$ and then at large $L$, would establish an overlap in the local vacuum
sector. [Neutral-source overlap criterion](mass-gap-obligations-lattice.md#a-neutral-source-in-the-continuum-limit).

### A finite splitting, a common lower bound and an action floor

**One Hamiltonian.** $D>0$ for a well with $(\delta,J)\ne(0,0)$.
RTN estimates $\Delta_{\rm flux}$ at small fixed boxes. Both statements
concern specified spectral differences at a supplied $\hbar$. In the
full finite-box gauge space admitting all centre characters, a lowest
charged eigenvector is orthogonal to the vacuum, so the full finite-box
gap is at most $\Delta_{\rm flux}$. This variational bound uses a trial
vector outside the neutral local vacuum sector.

**A common physical lower bound.** In a matched continuum vacuum
representation with $H\ge0$ in energy units and
$\ker H=\mathbb C\Omega$, a full gap $\Delta\ge E_->0$ is equivalent to
$$
 \|\mathbf 1_{(0,E_-)}(H)v\|^2=0\quad(v\in\mathcal D),\qquad
 \overline{\operatorname{span}\mathcal D}=\Omega^\perp .
$$
Indeed, the bounded spectral projection then vanishes on the closed
span, and the vacuum is the entire zero-energy subspace. Conversely,
the spectral theorem for a gap $\Delta\ge E_-$ gives this identity
on the whole vacuum complement. A sufficient regulator estimate is
support in $[E_-,\infty)$ for the matched centered measures of a dense
family, with the same physical $E_-$ for all sufficiently large volumes
and then all sufficiently small cutoffs at each volume. Weak convergence
in that order preserves the support bound. Both the common estimate and
the matching remain open for the target continuum gauge theory.
[Spectral transfer to a selected Wilson vacuum](mass-gap-obligations-lattice.md#spectral-transfer-to-a-selected-wilson-vacuum).

For an exact check on uniformity at fixed $\hbar>0$, put a symmetric
barrier $B\mathbf 1_{[-d,d]}$ between two wells of width $w>0$ with
Dirichlet walls at $\pm(d+w)$, where $d>0$. The Schrödinger kinetic
coefficient is $\alpha=\hbar^2/(2m)$ for particle mass $m>0$.
The first Dirichlet sine mode on each well, extended by zero, gives a
pair spanning a form subspace with Rayleigh quotient
$E_D=\alpha\pi^2/w^2$. Min–max gives $E_0(B)\le E_1(B)\le E_D$.
At each finite $B\ge0$ the bounded real potential on the finite interval
gives a discrete spectrum with simple eigenvalues by the separated
Dirichlet conditions. Thus $\Delta_B=E_1(B)-E_0(B)>0$.

The normalized ground functions $u_B$ satisfy
$\alpha\|u'_B\|^2\le E_D$ and
$\int_{-d}^{d}|u_B|^2\le E_D/B$ for $B>0$. Take a sequence $B\to\infty$
attaining the lower limit of $E_0(B)$. On a subsequence the functions
converge weakly in $H^1_0$ and strongly in $L^2$. Their limit $u$ has norm
one, vanishes on the barrier and has Dirichlet traces on the two well
intervals. Weak lower semicontinuity and the first Dirichlet eigenvalue
on each well give $\liminf_{B\to\infty}E_0(B)\ge\alpha\|u'\|^2\ge E_D$.
Consequently $0<\Delta_B\le E_D-E_0(B)\to0$. The argument uses fixed
geometry and fixed action even as the barrier becomes impenetrable.

**A floor on admissible action.** Such a floor is an infimum over
preparations, $\inf_{p\in\mathcal P}s(p)>0$, for a specified admissible
class $\mathcal P$ and action parameter $s(p)$. Already at fixed finite
$B$ the Dirichlet example yields a positive splitting for every supplied
$s>0$ replacing $\hbar$. Also
$\Delta_B(s)\le\pi^2 s^2/(2mw^2)$. If these trials are admissible for all
$s>0$, the action infimum is zero. For this specific family a lower
bound $\Delta_B(s)\ge E_-$ imposed on *every* admissible trial would
give $s\ge w\sqrt{2mE_-}/\pi$. A common spectral bound along a regulator
sequence at one supplied $\hbar$ supplies no such premise across
preparations. A physical action floor needs an independent admissibility
condition excluding sequences with $s\to0$.

## 5. Consequence for STATE

The explicit one-loop input is a periodic bounded $U$ with central
minima and a local correction
$U_\perp=(C_M/(3\pi^2))\hbar cL|a|^2+O(\hbar cL^2|a|^3)$.
The symmetry argument identifies its quadratic form under the stated
smooth-prescription assumption. Global (H3), nonzero-mode comparison,
$SU(3)$ matrix control, cutoff removal and physical spectral transport
remain separate. The centre-odd variational bound additionally shows why
the global benchmark gap differs from a local matrix spacing; H3 must
specify its centre sector. The abelian comparison alone proves no
nonabelian continuum gap. The twisted-box comparison identifies the
neutral overlap and common support estimates required for physical
spectral transfer. The admissible action floor remains a question about
preparation dynamics.
