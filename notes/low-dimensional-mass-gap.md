# Low-dimensional gauge gaps: matrix confinement, conditional floors and scales

With supplied physical $\hbar>0$, $m>0$ and $g>0$, the scalar
$H=-\hbar^2\Delta/(2m)+g^2x^2y^2/2$ and the bosonic $SU(2)$ model with at
least two matrices have compact resolvent and a simple positive ground state.
Their excitation gap is a positive finite number times
${E_*} =\hbar^{4/3}g^{2/3}m^{-2/3}$. The proof uses transverse oscillator
bounds, compactness and positivity improvement. The gauge-invariant sector
inherits a positive gap. Theorem 6a gives explicit excitation bounds for two
through eleven matrices, including bounds above $0.39E_*$ for two,
$0.23E_*$ for three and $0.013E_*$ for nine. The theorem concerns a finite
bosonic quantum Hamiltonian with supplied action.

A supplied **classical** transverse orbit-area floor gives a different result:
it bounds energy sublevel sets and makes their phase-space volume finite.
It does not define a quantum Hamiltonian, discretize levels, or by itself give
a positive energy gap. The precise volume asymptotics, semiclassical estimates
and dimensional comparisons below retain their conditional status. In four
spacetime dimensions $1/g_{\rm cl}^2$ is already an action unit; its cancellation
from the classical field equations does not mean that the action has no
normalization. An action unit supplies neither an energy scale nor a gap there.

This treatment incorporates C131--C133 and the former G07/G08 comparison.
Borrowed spectral theorems, elementary proofs, conditional classical restrictions,
semiclassical estimates and open questions are labelled separately. Repository
reviews are internal written checks; no independent peer review or literature
novelty is claimed.

## 1. Observables, units and conventions

A gap is an energy difference of a specified self-adjoint operator. For an
isolated simple ground state it is $E_1-E_0$; a field-theoretic mass gap also
requires the physical state space, vacuum, continuum construction and limiting
order. A classical action floor instead takes an infimum of a specified action
observable over an admitted class. Neither is a statement about all possible
classical completions or instruments.

The [dimensional and similarity proofs](action-unit-dimensional-selection.md)
apply to any observable dimension $d_X$ (C131): if the floor depends only on the
fixed constants and $d_X$ is outside their dimension span, a finite positive
universal floor is impossible. Otherwise it is a dimensional monomial times a
function of dimensionless ratios. An admitted similarity scaling one positive
value arbitrarily close to zero gives zero infimum. These are necessary unit
and class tests, not sufficient positivity arguments.

In the mechanical model $g$ denotes its quartic coupling. For connection-valued
fields use $g_{\rm cl}$ with
$[1/g_{\rm cl}^2]=\mathrm{action}\,\mathrm{length}^{4-d}$; the dimensionless
four-dimensional coupling is $g_4^2=\hbar g_{\rm cl}^2$. The torus formula in
§3.4 retains $g$ for $g_4$ as explicitly stated there. Energy units are denoted
${E_*}$; they are unrelated to the dimensionless regulator $\epsilon=\hbar/S_0$,
time mesh or record resolution. Write $h_P=2\pi\hbar$ for Planck's constant.

## 2. The exact $\hbar$-scaling of spectra for homogeneous potentials

**Theorem 3.** Take $m,\lambda,\hbar>0$. Let $V\ge0$ be continuous on $\mathbb R^n$ and positively
homogeneous of degree $k>-2$, $V(sx)=s^kV(x)$, and let
$H=-\frac{\hbar^2}{2m}\Delta+\lambda V$ be the Friedrichs operator of its
form on $C_0^\infty$. With the unitary dilation
$(U_\ell\psi)(x)=\ell^{-n/2}\psi(x/\ell)$ and
$$\ell^{k+2}=\frac{\hbar^2}{m\lambda},\qquad
{E_*}=\frac{\hbar^2}{m\ell^2}
=\hbar^{\frac{2k}{k+2}}\,\lambda^{\frac{2}{k+2}}\,m^{-\frac{k}{k+2}},$$
one has $U_\ell^{-1}HU_\ell={E_*}\,(-\tfrac12\Delta+V)$. Every
spectral datum of $H$, in particular any gap, is ${E_*}$ times the
corresponding pure number of $-\tfrac12\Delta+V$.

*Proof.* $\Delta(U_\ell\psi)=\ell^{-2}U_\ell(\Delta\psi)$ and
$V\,U_\ell\psi=\ell^{k}U_\ell(V\psi)$ on $C_0^\infty$, which $U_\ell$
preserves; so $U_\ell^{-1}HU_\ell=\frac{\hbar^2}{m\ell^2}(-\tfrac12\Delta)
+\lambda\ell^kV$, and the choice of $\ell$ equates the two coefficients. The
identity passes to the Friedrichs extensions because $U_\ell$ maps the form
on the core to the transformed form. Unitary equivalence preserves spectra
and multiplicities. $\square$

**Proposition 4 (classical similarity).** For the classical Hamiltonian
$|p|^2/2m+\lambda V(x)$ with $V$ homogeneous of degree $k$, the map
$x\mapsto sx$, $t\mapsto s^{1-k/2}t$ carries solutions to solutions,
multiplies energies by $s^k$ and the action along a trajectory by
$s^{1+k/2}$ (Landau--Lifshitz, *Mechanics* §10; verified against the
equation of motion: $m\ddot x$ scales as $s/s^{2-k}=s^{k-1}$ and
$\lambda\nabla V$ as $s^{k-1}$). Hence for $k>0$ the range of the classical
Hamiltonian is $[0,\infty)$: the classical energy floor is zero, and the
classical action floor is zero by the similarity theorem cited in §1.

For $k>0$, any *proved* gap scales to zero as $\hbar\to0$ or
$\lambda\to0$; the dilation alone does not prove that a gap exists. The
oscillator ($k=2$), quartic model ($k=4$) and a box of supplied length give
units $\hbar\sqrt{\lambda/m}$, $\hbar^{4/3}\lambda^{1/3}m^{-2/3}$ and
$\hbar^2/(m\ell^2)$ respectively. The action-critical degree $k=-2$ is
excluded from the theorem and treated in §6. Its classical action is
scale invariant, while $m\lambda$ has action-squared units.

For the separately defined attractive Coulomb problem, the familiar energy
unit is $m\lambda^2/\hbar^2$; this singular negative potential does not
satisfy the theorem's $V\ge0$ continuity assumptions. Fixed-index hydrogenic
energies diverge negatively as $\hbar\to0$. Their accumulation at zero is
the *large principal-index* limit at fixed $\hbar$, not the same limit.

## 3. Quantum confinement of bosonic matrix valleys

### 3.1 The scalar model



**Theorem 5.** Let $H=-\frac{\hbar^2}{2m}\Delta+\frac{g^2}{2}x^2y^2$ on
$L^2(\mathbb R^2)$, defined as the Friedrichs operator of its form on
$C_0^\infty(\mathbb R^2)$.

1. As quadratic forms,
   $$H\ \ge\ \tfrac12K,\qquad
   K=-\frac{\hbar^2}{2m}\Delta+\frac{\hbar g}{2\sqrt m}\,(|x|+|y|).$$
2. $H$ has compact resolvent: its spectrum is a sequence
   $E_0<E_1<E_2<\cdots$ of eigenvalues of finite multiplicity tending to
   infinity.
3. $E_0$ is simple with a strictly positive eigenfunction, so
   $\Delta=E_1-E_0>0$, and $H-E_0$ satisfies the spectral-gap part of the Jaffe--Witten conditions
   with $0<m=\Delta<\infty$.
4. $E_n(\hbar,m,g)={E_*}\,e_n$ with $e_n$ the eigenvalues of
   $\tfrac12(-\Delta+x^2y^2)$ and
   $${E_*}=\hbar^{4/3}g^{2/3}m^{-2/3},\qquad
   \Delta=\delta_1\,\hbar^{4/3}g^{2/3}m^{-2/3},\quad\delta_1=e_1-e_0>0.$$
   Hence $\Delta\to0$ as $\hbar\to0$ and as $g\to0$. At $g=0$ the spectrum
   is $[0,\infty)$ with no eigenvalue. The classical Hamiltonian
   $|p|^2/2m+g^2x^2y^2/2$ has range $[0,\infty)$, and the motions
   $y=p_y=0$, $x(t)=x_0+p_xt/m$ escape to infinity along the valley with
   arbitrarily small energy.

*Proof.* **Oscillator bound.** For $\phi\in C_0^\infty(\mathbb R)$ and
$\mu,\nu>0$, with $\alpha=\sqrt{\nu/\mu}$, integration by parts gives
$\int|\phi'+\alpha y\phi|^2dy=\int|\phi'|^2+\alpha^2\int y^2|\phi|^2
-\alpha\int|\phi|^2$, so
$$\int\big(\mu|\phi'|^2+\nu y^2|\phi|^2\big)dy\ \ge\ \sqrt{\mu\nu}\int|\phi|^2dy .$$
With $\mu=\hbar^2/2m$ and $\nu=\tfrac12m\omega^2$ this is the zero-point
energy $\hbar\omega/2$ of the oscillator $-\frac{\hbar^2}{2m}\partial_y^2
+\frac12m\omega^2y^2$.

**Slicing.** Fix $x$ and apply the bound to $\phi=\psi(x,\cdot)$ with
$\nu=g^2x^2/2$, that is $m\omega_x^2=g^2x^2$, $\omega_x=g|x|/\sqrt m$,
$\sqrt{\mu\nu}=\hbar g|x|/(2\sqrt m)$. Integrating in $x$ (Fubini):
$$\int\Big[\frac{\hbar^2}{2m}|\partial_y\psi|^2+\frac{g^2}{2}x^2y^2|\psi|^2\Big]
\ \ge\ \int\frac{\hbar g|x|}{2\sqrt m}|\psi|^2,$$
and symmetrically with $x\leftrightarrow y$. Writing
$2q_H(\psi)=\int\frac{\hbar^2}{2m}|\nabla\psi|^2+\{\text{the $y$-slice}\}
+\{\text{the $x$-slice}\}$ and using the two slice bounds gives
$2q_H\ge q_K$ on $C_0^\infty$, which is Simon's display (5) with the
constants restored. The inequality extends to the form domain of $H$ by
density and shows $Q(H)\subset Q(K)$; the min-max values then satisfy
$\mu_n(H)\ge\tfrac12\mu_n(K)$.

**Compact resolvent.** Let $W\ge\gamma|x|$ be continuous with $\gamma>0$
and $K=-\frac{\hbar^2}{2m}\Delta+W$. On the unit form-ball
$\{q_K(\psi)+\|\psi\|^2\le1\}$ the mass outside the ball of radius $R$ is
at most $(\gamma R)^{-1}$ and the $H^1$ norm on the ball is bounded, so the
Rellich--Kondrachov theorem gives total boundedness in $L^2$; thus
$(K+1)^{-1/2}$ and $(K+1)^{-1}$ are compact (this is the case needed of
Reed--Simon IV, Theorem XIII.67). Here $W=\frac{\hbar g}{2\sqrt m}(|x|+|y|)
\ge\frac{\hbar g}{2\sqrt m}\sqrt{x^2+y^2}$. Since $\mu_n(H)\ge\tfrac12\mu_n(K)
\to\infty$, $H$ has compact resolvent as well (Reed--Simon IV, Theorem
XIII.16).

**Simplicity.** The Feynman--Kac formula
$(e^{-tH/\hbar}\psi)(x)=\mathbb E^x[\exp(-\hbar^{-1}\int_0^tV(b_s)ds)\psi(b_t)]$
with $V$ continuous and finite along paths shows that $e^{-tH/\hbar}$ is
positivity improving for every $t>0$, and Reed--Simon IV Theorem XIII.44
then gives a simple ground state with strictly positive eigenfunction.

**Scaling.** The unitary dilation with $\ell^6=\hbar^2/(mg^2)$ gives
$U_\ell^{-1}HU_\ell={E_*}\tfrac12(-\Delta+x^2y^2)$ directly,
fixing the stated dimensionless operator and all factors of two. At $g=0$ the Fourier
transform diagonalizes $-\hbar^2\Delta/2m$ as multiplication by
$\hbar^2|p|^2/2m$. The classical statements are direct: on the invariant set
$\{y=p_y=0\}$ Hamilton's equations reduce to free motion in $x$. $\square$

**Mechanism.** The valleys $\{xy=0\}$ are unbounded and the classical
phase-space volume below any positive energy is infinite, so a classical
particle escapes at arbitrarily low energy. The transverse zero-point
energy $\hbar\omega_x/2=\hbar g|x|/(2\sqrt m)$ grows linearly along a
valley and confines the quantum particle. That confining term is the
product of the two non-commutativities: $\hbar$ from $[x,p]=i\hbar$ and $g$
from the quartic coupling, which is the squared commutator of the gauge
potentials in Section 3.2. Removing either factor removes the gap, with the
exponents $4/3$ and $2/3$ of Theorem 5(4).

### 3.2 The SU(2) matrix model and its abelian valleys

Let $T^a=\sigma^a/2$, so $\operatorname{tr}T^aT^b=\tfrac12\delta^{ab}$ and
$[T^a,T^b]=i\epsilon^{abc}T^c$; let $X_i=x_i^aT^a$ with
$\vec x_i\in\mathbb R^3$, $i=1,\dots,D$. Then
$[X_i,X_j]=i(\vec x_i\times\vec x_j)^cT^c$ and
$-\operatorname{tr}[X_i,X_j]^2=\tfrac12|\vec x_i\times\vec x_j|^2$. The
Yang--Mills quantum-mechanical Hamiltonian is
$$H=-\frac{\hbar^2}{2m}\Delta_{\mathbb R^{3D}}
+\frac{g^2}{2}\sum_{i<j}|\vec x_i\times\vec x_j|^2
=-\frac{\hbar^2}{2m}\Delta_{\mathbb R^{3D}}-g^2\sum_{i<j}\operatorname{tr}[X_i,X_j]^2 ;$$
other trace or sum conventions multiply $g^2$ by a fixed number and every
energy by its cube root.

Write $T_j=-\frac{\hbar^2}{2m}\Delta_{\vec x_j}$ and
$V_{ij}=\frac{g^2}{2}|\vec x_i\times\vec x_j|^2=V_{ji}$. Take the
Friedrichs Hamiltonian $H=\sum_j T_j+\sum_{i<j}V_{ij}$ from the form on
$C_0^\infty(\mathbb R^{3D})$.

**Theorem 6.** Let $D\ge2$ be an integer and let $m,g,\hbar>0$.

1. For every ordered pair $i\neq j$, as forms,
   $-\frac{\hbar^2}{2m}\Delta_{\vec x_j}+\frac{g^2}{2}|\vec x_i\times\vec x_j|^2
   \ \ge\ \frac{\hbar g}{\sqrt m}|\vec x_i|$.
2. As closed forms on $L^2(\mathbb R^{3D})$,
   $$H\ \ge\ \tfrac12\sum_j T_j
   +\frac{\hbar g\sqrt{D-1}}{2\sqrt m}\sum_i|\vec x_i|.$$
3. $H$ has compact resolvent and a simple strictly positive ground state;
   its gap is $\Delta=\delta_1^{(D)}\,\hbar^{4/3}g^{2/3}m^{-2/3}>0$, with
   the same $\hbar\to0$ and $g\to0$ conclusions as Theorem 5.
4. The $SO(3)$ action $(U(R)\psi)(\vec x_1,\dots)=\psi(R^{-1}\vec x_1,\dots)$
   commutes with $H$; the invariant subspace, which Gauss's law selects in
   the constant-mode truncation of the gauge theory, reduces $H$, contains
   the ground state, and has gap $\Delta_{\rm inv}\ge\Delta>0$.
5. The potential vanishes exactly on the commuting configurations
   $\{\vec x_i=\lambda_i\hat n\}$, where all $X_i$ lie in one Cartan
   subalgebra. For $D=1$ there is no pair, $V\equiv0$, and
   $H=-\hbar^2\Delta_{\mathbb R^3}/2m$ has spectrum $[0,\infty)$.

*Proof.* On $C_0^\infty(\mathbb R^{3D})$, for $0<t<1$ the forms satisfy
$$
H=t\sum_jT_j+
   \sum_{i\ne j}\left(\frac{1-t}{D-1}T_j+\frac12V_{ij}\right).
$$
Each $T_j$ occurs for $D-1$ choices of $i$ and has total weight
$t+(D-1)(1-t)/(D-1)=1$. Each unordered pair occurs in both orders,
so its potential has weight $2\cdot\tfrac12=1$. At $t=\tfrac12$ the
identity reads
$$
H=\tfrac12\sum_jT_j+
   \tfrac12\sum_{i\ne j}\left(\frac{T_j}{D-1}+V_{ij}\right).
$$

For an ordered pair and positive weights $a,b$, freeze all variables
except $\vec x_j$. If $\vec x_i\ne0$, take the third axis of the rotated
coordinates $u$ along $\vec x_i$. This gives
$|\vec x_i\times\vec x_j|^2=|\vec x_i|^2(u_1^2+u_2^2)$. With effective
mass $M=m/a$ and frequency $\omega=g|\vec x_i|\sqrt{ab/m}$, the slice form
for $aT_j+bV_{ij}$ acting on a slice $\phi$ is
$$
\frac{\hbar^2}{2M}\|\partial_{u_3}\phi\|^2
+\sum_{\alpha=1}^{2}\int_{\mathbb R^3}
 \left(\frac{\hbar^2}{2M}|\partial_{u_\alpha}\phi|^2+
       \frac{M\omega^2}{2}u_\alpha^2|\phi|^2\right)\,du.
$$
Here $M\omega^2=bg^2|\vec x_i|^2$. The one-dimensional square identity
in Theorem 5 gives a lower bound in each transverse direction of
$$
\sqrt{\frac{\hbar^2}{2M}\cdot\frac{M\omega^2}{2}}=\frac{\hbar\omega}{2}
$$
times $\|\phi\|^2$ after integrating over the other coordinates. The two
directions contribute at least $\hbar\omega\|\phi\|^2$, and the longitudinal
kinetic term remains nonnegative. When $\vec x_i=0$ the potential
vanishes and the kinetic form is nonnegative in any frame, which gives
the same bound with $\omega=0$. Integrating the slice inequality over
the frozen variables gives
$$
aT_j+bV_{ij}\ \ge\ \hbar g|\vec x_i|\sqrt{ab/m}.
$$
Taking $a=b=1$ gives (1). For the half-share identity the bracket has
$a=1/(D-1)$ and $b=1$, so $M=m(D-1)$ and
$\omega=g|\vec x_i|/\sqrt{m(D-1)}$. After the factor $\tfrac12$ outside
the bracket, its lower energy contributes for $D-1$ choices of $j$ at
each fixed $i$. This gives the coefficient in (2). For $D=2$ the
coefficient is the original $\hbar g/(2\sqrt m)$. For $D=3$ it is
$\sqrt2\,\hbar g/(2\sqrt m)$, which is $\sqrt2$ times the original
coefficient.

In the general identity $a=(1-t)/(D-1)$ and $b=\tfrac12$. The
$D-1$ choices of $j$ per $i$ give the comparison operator
$$
K_t=t\sum_jT_j+B_t\sum_i|\vec x_i|,
\qquad B_t=\hbar g\sqrt{\frac{(D-1)(1-t)}{2m}}.
$$
The derivative and multiplication forms on the core are closable,
as are their nonnegative sums. Use their Friedrichs closures.
If $\psi_n$ converges to $\psi$ in the form norm of $H$, then
$q_{K_t}(\psi_n-\psi_k)\le q_H(\psi_n-\psi_k)$ makes the same sequence
Cauchy in the form norm of $K_t$. Its $L^2$ limit is $\psi$, so
$Q(H)\subset Q(K_t)$ and $q_H(\psi)\ge q_{K_t}(\psi)$ by taking limits.
The pair bound extends by the same argument using the closure of
$aT_j+bV_{ij}$ and the nonnegative multiplication form on its right.

Put $A_t=t\hbar^2/(2m)$ and use the common dilation
$\vec x_i=\ell_t\vec y_i$ with $\ell_t^3=A_t/B_t$. The kinetic coefficient
becomes $A_t/\ell_t^2$ and the linear coefficient becomes $B_t\ell_t$.
Both equal $(A_tB_t^2)^{1/3}$, so the dilated $K_t$ is
$$
s_D(t) E_*\sum_i(-\Delta_{\vec y_i}+|\vec y_i|),
\qquad
s_D(t)^3=\frac{A_t B_t^2}{E_*^3}=\frac{t(1-t)(D-1)}4.
$$
The identity $t(1-t)=\tfrac14-(t-\tfrac12)^2$ gives the unique maximum
at $t=\tfrac12$, with $s_D(\tfrac12)^3=(D-1)/16$. This optimizes the
common energy multiplier within the retained-share allocation above.
[Kinetic-share calculation, full-read](https://github.com/arivero/navstokgap/issues/6#issuecomment-7143240391)

For $x=(\vec x_1,\ldots,\vec x_D)$, the potential of $K_t$ dominates
$B_t|x|$. Since $A_t,B_t>0$, the unit form ball of $K_t$ is bounded
in $H^1(\mathbb R^{3D})$ and has squared $L^2$ mass at most $(B_tR)^{-1}$
outside $|x|\le R$. Rellich compactness on balls and this tail estimate
make its form embedding compact. The comparison at $t=\tfrac12$
implies the same compact embedding for the form of $H$. Thus
$(H+1)^{-1/2}$ and $(H+1)^{-1}$ are compact, as are the corresponding
operators for $K_t$.
The Feynman--Kac weight is strictly positive along every continuous
path over a finite time because $\sum_{i<j}V_{ij}$ is continuous and
finite. The Brownian endpoint density is strictly positive on
$\mathbb R^{3D}$. Thus $e^{-uH/\hbar}$ for $u>0$ improves positivity,
and the ground-state theorem used in Theorem 5 gives a simple strictly
positive ground state. Discreteness gives $0<E_1-E_0<\infty$.

For the original quartic Hamiltonian, $\ell^6=\hbar^2/(mg^2)$ gives
$\hbar^2/(m\ell^2)=g^2\ell^4=E_*=\hbar^{4/3}g^{2/3}m^{-2/3}$. In these
coordinates $H$ is $E_*$ times
$\tfrac12(-\Delta+\sum_{i<j}|\vec y_i\times\vec y_j|^2)$. The energy
difference therefore has the scaling in (3) at fixed $m,g$ or fixed
$m,\hbar$, respectively. At $g=0$ the operator is the free Laplacian
with the kinetic prefactor above. The torus substitution in Proposition 7
changes both mechanical parameters with $\hbar$.

Diagonal $SO(3)$ rotations are unitary, preserve the smooth core,
and leave the kinetic energies and cross-product norms invariant.
They preserve the closed forms of $H$ and $K_t$, and their normalized
Haar average $P$ projects onto the invariant subspace and commutes with
the resolvents. The restrictions are self-adjoint with compact
resolvent. $P$ sends smooth compactly supported functions to smooth
functions supported in the ball containing the rotated supports.
For either form the norm is $\|\psi\|_q=(\|\psi\|^2+q[\psi])^{1/2}$.
The triangle inequality under the normalized Haar integral and rotation
invariance give $\|P\psi\|_q\le\int\|U(R)\psi\|_q\,dR=\|\psi\|_q$.
If $\psi_n\to\psi$ in this norm with $P\psi=\psi$, then
$\|P\psi_n-\psi\|_q\le\|\psi_n-\psi\|_q\to0$. Thus the averaged
smooth compactly supported functions form a core for the restriction.
The closed-form inequality and the common dilation apply in the
invariant sector. The simple positive ground state $\psi_0$ satisfies
$U(R)\psi_0=c(R)\psi_0$ with $c(R)>0$ by positivity and $|c(R)|=1$ by
unitarity. Hence $E_0^{\rm inv}=E_0$. The invariant subspace contains
all square-integrable functions of $|x|$ and is infinite dimensional.
Min--max gives $E_1^{\rm inv}\ge E_1$, proving (4).

All pair potentials vanish exactly when the nonzero vectors are
collinear. They then lie along one Cartan direction. With only one
matrix the pair sum is empty and its kinetic operator has spectrum
$[0,\infty)$ by Fourier transform, giving (5). $\square$

Min--max applied to (2) gives lower bounds on the individual energies.
A quantitative lower bound on the excitation energy needs an upper
bound on the true ground energy to subtract from a lower bound on the
excited energy. Theorem 6a supplies those two estimates for the stated
matrix counts.

**The abelian and the two-dimensional cases.** Along the commuting
configurations the matrices commute and the potential is flat; writing
$\vec x_i=\lambda_i\hat n+\vec\xi_i$ with $\vec\xi_i\perp\hat n$, the
transverse curvature of the potential grows quadratically in $|\lambda|$,
which is what (1) exploits. An abelian gauge group has *only* commuting
configurations: its matrix model has $V\equiv0$ and the free spectrum
$[0,\infty)$. This is the gapless *free abelian matrix model*, not a theorem about every
commutative algebra or every abelian gauge theory. The free-field comparison
and compact abelian exceptions are treated in §5. The
temporal-gauge constant modes of a gauge theory in $d$ spacetime dimensions
are $D=d-1$ spatial components, so the zero-point mechanism needs $d\ge3$;
for $d=2$ the single matrix has no partner, in agreement with §5,
where two-dimensional Yang--Mills has no local excitations at all and its
discrete flux spectrum comes from the compact holonomy, a different
mechanism.

### Explicit excitation bounds on the colour-singlet space

**Theorem 6a.** Take the finite bosonic $SU(2)$ Friedrichs Hamiltonian
of Theorem 6, with integer $D\ge2$ and supplied $m,g,\hbar>0$ in its
trace and unordered-pair conventions. On the full diagonal $SO(3)$
invariant space $\mathcal H_{\rm inv}$, write the lowest two eigenvalues
counted with multiplicity as $E_0^{\rm inv}$ and $E_1^{\rm inv}$. The ground
state is simple, so the first excitation has energy
$\Delta_{\rm inv}=E_1^{\rm inv}-E_0^{\rm inv}$. With
$E_*=\hbar^{4/3}g^{2/3}m^{-2/3}$ and $a_1,a_2$ the first two positive
magnitudes of the negative zeros of $\operatorname{Ai}$, one has
$$
\begin{aligned}
D=2:\qquad \Delta_{\rm inv}/E_* &\ge 16^{-1/3}(a_1+a_2)-\frac94>\frac14,\\
D=3:\qquad \Delta_{\rm inv}/E_* &\ge \frac{2a_1+a_2}{2}
                       -\frac{27}{8}2^{1/3}>\frac18.
\end{aligned}
$$
Two-vector trials strengthen the bounds for two and three matrices to
$0.39 E_*$ and $0.23 E_*$, respectively, with strict inequalities. There is
an explicit positive lower bound for every integer $4\le D\le11$, with
bounds above $0.18,0.013,0.031,0.003$ in units $E_*$ for $D=4,9,10,11$.

#### The separated comparator on the full singlet space

Use the closed-form comparison $H\ge K_{1/2}$ from Theorem 6, which
counts both orders of each pair. The Haar-averaged core in that proof
gives the comparison on $\mathcal H_{\rm inv}$. The common dilation
$x_i=\ell y_i$ commutes with diagonal rotations. For
$A=\hbar^2/(4m)$ and $B=\hbar g\sqrt{D-1}/(2\sqrt m)$, take $\ell^3=A/B$.
The coefficients of $-\Delta_{y_i}$ and $|y_i|$ both become
$(AB^2)^{1/3}$, so
$$
K_{1/2}\ \simeq\ s_D E_*\sum_{i=1}^D k_i,\qquad
k=-\Delta_{\mathbb R^3}+|y|,\qquad
s_D=\left(\frac{D-1}{16}\right)^{1/3}.
$$
Here $k_i$ acts on the $i$-th factor, and $s_3=1/2$.

In angular momentum $l$, write a one-vector state as
$u(r)Y_{l,m_l}(\omega)/r$ with $\|Y_{l,m_l}\|_{L^2(S^2)}=1$.
Its squared norm is $\int |u|^2\,dr$. On a test function supported
away from the origin, integration by parts gives
$\int |u'-u/r|^2\,dr=\int |u'|^2\,dr$, while the spherical Laplacian
contributes $l(l+1)/r^2$. The radial operator on $L^2(0,\infty)$ is
$$
k_l=-\frac{d^2}{dr^2}+\frac{l(l+1)}{r^2}+r.
$$
The form core of $k$ can be cut off in a ball of radius $\delta$ about
the origin. For a smooth test vector the change in the squared form
norm tends to zero, since the cutoff gradient is of order
$\delta^{-1}$ in a region of volume of order $\delta^3$. Projection onto
a spherical harmonic preserves the form domain and gives a radial form core
$C_c^\infty(0,\infty)$. The radial operators therefore use their
Friedrichs conditions. For $l=0$ the form domain is
$H_0^1(0,\infty)\cap L^2((0,\infty),r\,dr)$, giving $u(0)=0$.
At energy $a$ the decaying solution of $-u''+ru=au$ is proportional to
$\operatorname{Ai}(r-a)$, so the Dirichlet eigenvalues are the $a_n$ in
increasing order.

For $l\ge1$, $k_l\ge k_1$ as forms. Use
$f(r)=r^2e^{-(\sqrt2/3)r^{3/2}}>0$ on $r>0$. Its logarithmic
derivatives are
$$
(\log f)'=\frac2r-\frac{\sqrt2}{2}\sqrt r,\qquad
(\log f)''=-\frac{2}{r^2}-\frac{\sqrt2}{4\sqrt r}.
$$
Using $f''/f=(\log f)''+((\log f)')^2$ gives
$k_1 f/f=r/2+9\sqrt2/(4\sqrt r)$. For $u=fv$ in the radial core,
expanding $|u'|^2$ and integrating the cross term
$ff'(|v|^2)'$ by parts gives
$$
q_1[u]-\int_0^\infty \frac{k_1 f}{f}|u|^2\,dr
 =\int_0^\infty f^2|v'|^2\,dr\ge0 .
$$
The minimum of the ratio is attained at $r^{3/2}=9\sqrt2/4$ and
equals $b=(3/4)9^{2/3}$. Closure gives $\inf\sigma(k_l)\ge b$
for all $l\ge1$.

The tensor-product angular sectors are invariant under the diagonal
$SO(3)$. In the sector with every $l_i=0$ the first excitation is
$(D-1)a_1+a_2$, obtained by exciting one radial factor. A sector
with exactly one nonzero angular momentum contains no singlet
because it is a nontrivial irreducible representation tensored
with trivial ones, with radial multiplicities. A sector with
$j\ge2$ nonzero angular momenta has energy at least
$Da_1+j(b-a_1)$. The coarse enclosures used here and below are
$$
2.338<a_1<2.339,\qquad 4.087<a_2<4.088 .
$$
They follow by taking magnitudes and rounding out the validated
enclosures in the second table of Neher's §3.
[Neher, ZAMM **79** (S3), S813–S814 (1999), full-read](https://www.ariel.ac.il/sites/cezar/ariel/PHYSICS_mec_quant_appl_2009_2010_sem_B/QM_APPL_LECTURE_no_06_linear_potenial_Airy_zeros_neher_1999_airy_ZAMM79.pdf)

Since $4.3^3=79.507<81$, one has $2b>(3/2)4.3=6.45$,
while $a_1+a_2<6.427$. In particular $b>a_1$ and the lower
bound for every $j\ge2$ is at least $(D-2)a_1+2b$, strictly
above the first all-radial excitation. The all-radial product at
$Da_1$ is the comparator ground state, and a first all-radial
excitation is itself invariant. Consequently
$$
E_1(K_{1/2}|_{\mathcal H_{\rm inv}})
 =s_D[(D-1)a_1+a_2]E_* .
$$
The two closed forms have compact resolvent and
$Q(H|_{\mathcal H_{\rm inv}})\subseteq Q(K_{1/2}|_{\mathcal H_{\rm inv}})$.
The infimum over two-dimensional subspaces of the former domain of
the maximum Rayleigh quotient is therefore at least the corresponding
infimum for $K_{1/2}$. This gives $E_1^{\rm inv}$ a lower bound by the
displayed eigenvalue.

#### The Gaussian ground-energy bound and the rational certificates

The normalized singlet Gaussian
$$
\psi_\alpha(x)=\left(\frac{\alpha}{\pi}\right)^{3D/4}
  \exp\left[-\frac{\alpha}{2}\sum_i|x_i|^2\right],\qquad \alpha>0 ,
$$
belongs to the form domain, as is seen by smooth cutoffs and
Gaussian decay of all polynomial moments. Under $|\psi_\alpha|^2$
the components are independent centred Gaussians with variance
$1/(2\alpha)$. Since $\nabla_{x_i}\psi_\alpha=-\alpha x_i\psi_\alpha$,
the kinetic expectation is $3D\hbar^2\alpha/(4m)$. For $i\ne j$,
$$
\begin{aligned}
\langle |x_i|^2|x_j|^2\rangle &=\frac{9}{4\alpha^2},\\
\langle (x_i\cdot x_j)^2\rangle
 &=\sum_{a,b=1}^3\frac{\delta_{ab}\delta_{ab}}{4\alpha^2}
   =\frac{3}{4\alpha^2}.
\end{aligned}
$$
Their difference is the expectation of $|x_i\times x_j|^2$.
There are $D(D-1)/2$ unordered pairs, giving
$$
\langle H\rangle_\alpha
 =\frac{3D\hbar^2}{4m}\alpha+\frac{3g^2D(D-1)}{8\alpha^2}.
$$
For positive $a,b$ the function $a\alpha+b/\alpha^2$ attains
its minimum at $\alpha^3=2b/a$, where the second term equals
half the first. Here the optimum is $\alpha^3=mg^2(D-1)/\hbar^2$.
Rayleigh–Ritz for the true singlet ground level gives
$$
E_0^{\rm inv}/E_*\le G_D,\qquad
G_D=\frac{9D}{8}(D-1)^{1/3}.
$$

Subtract this upper bound from the independent excited-level lower
bound to obtain
$$
\frac{\Delta_{\rm inv}}{E_*}\ge
 s_D[(D-1)a_1+a_2]-G_D .
$$
For $D=2$, $16(0.39)^3=0.949104<1$, so the right-hand side exceeds
$$0.39(2.338+4.087)-\frac94=0.25575>\frac14.$$
For $D=3$, $(1.26)^3=2.000376>2$, so it exceeds
$$\frac{2(2.338)+4.087}{2}-\frac{27}{8}(1.26)=0.129>\frac18.$$
These certificates use the single Gaussian trial.

#### Confinement after averaging over colour

Write the $D$ rows $x_i\in\mathbb R^3$ as a matrix with three columns $z_a\in\mathbb R^D$, and $\rho^2=\sum|x_i|^2$. Both $\sum_{i<j}|x_i\times x_j|^2$ and $\sum_{a<b}|z_a\wedge z_b|^2$ sum the squares of the same minors. With column kinetic terms $T_a$ and pair terms $V_{ab}$, retain half the kinetic energy and write the rest as $\tfrac12\sum_a(T_a+\sum_{b\ne a}V_{ab})$. The oscillator seen by $z_a$ with the other columns fixed has matrix $A=L I-\sum_{b\ne a}z_bz_b^T$, $L=\rho^2-|z_a|^2$. The eigenvalues belong to $[0,L]$ and sum to $(D-1)L$, hence $\operatorname{tr}\sqrt A\ge(D-1)\sqrt L$. This includes $L=0$.

Average the resulting form bound over colour rotations. For $v$ uniform on $S^2$ and $p_i$ the Gram eigenvalues divided by $\rho^2$, concavity gives $\sqrt{1-\sum p_i v_i^2}\ge\sum p_i\sqrt{1-v_i^2}$. Each term has expectation $\pi/4$. Thus on the core and by form closure,
$$
H\ge -\frac{\hbar^2}{4m}\Delta_{\mathbb R^{3D}}
       +\frac{3\pi(D-1)\hbar g}{16\sqrt m}\rho .
$$
Dilation gives $C_D E_*(-\Delta+r)$ with $C_D=[3\pi(D-1)/32]^{2/3}$. Inertia-matrix oscillator comparisons are established ingredients. [García del Moral et al., equations (20)–(25), passage](https://arxiv.org/pdf/hep-th/0607234#page=9)

**First excitation of the radial comparison.** In dimension $p=3D$ and harmonic degree $j$, the radial operator is $h_s=-\partial_r^2+s(s-1)/r^2+r$, $s=j+(p-1)/2$. Numbering radial levels from $k=0$,
$$
\lambda_k(h_s)\ge 3\left(\frac{2p-1+4j+6k}{8}\right)^{2/3}.
$$
Set $c=1/\sqrt2$, $z=4cr^{3/2}/3$ and $f=r^s e^{-2cr^{3/2}/3}L_k^{(4s-2)/3}(z)$. The Laguerre equation gives $h_sf/f=(1-c^2)r+c(2s+1/2+3k)/\sqrt r$ off the $k$ simple positive zeros of $f$. Impose Dirichlet values at those nodes. On every resulting interval the positive comparison function $|f|$ and the ground-state transform bound the form below by the minimum of this ratio. The $k$ trace constraints have codimension $k$, so min–max gives the claimed lower bound on the $k$-th eigenvalue of the unsplit half-line. The singular endpoint has the Friedrichs boundary condition.

Degree one consists of $D$ copies of the colour vector and contains no singlet. The lowest radial state is simple. Hence either $j=0,k\ge1$ or $j\ge2$ contributes the first invariant excitation, and
$$
 E_1^{\rm inv}/E_*\ge L_D=3[3\pi(D-1)(6D+5)/256]^{2/3}.
$$

#### Two-vector upper bounds on the ground energy

Use the optimizing $\alpha$ above and $y=\sqrt\alpha\,x$.
Let $p=3D$, $d=D-1$, $S=|y|^2$, $U=\sum_{i<j}|y_i\times y_j|^2$,
and $\psi=\pi^{-p/4}e^{-S/2}$. Angular brackets denote expectation in
$|\psi|^2dy$. Define
$$
 W=U-dS+pd/4,\qquad
 \mathcal N=\frac{-\Delta_y+S-p}{2},\qquad F_D=d^{1/3}E_* .
$$
The dilation gives $H/F_D=-\Delta_y/2+U/(2d)$, which equals
$\mathcal N+9D/8+W/(2d)$. The Laplacian of each pair term of $U$
is $4(|y_i|^2+|y_j|^2)$, since differentiating in $y_i$ gives
$6|y_j|^2$ from $|y_i|^2|y_j|^2$ and $2|y_j|^2$ from
$(y_i\cdot y_j)^2$. Thus $\Delta_y U=4dS$ and
$\Delta_y^2 U=8pd$. In the Gaussian with coordinate variance $1/2$,
the generating function $e^{t\cdot y-|t|^2/4}$
is obtained by applying $e^{-\Delta_y/4}$ to $e^{t\cdot y}$.
Comparing degree-four coefficients gives the Wick polynomial
$e^{-\Delta_y/4}U=U-\Delta_y U/4+\Delta_y^2 U/32=W$.
In particular $\langle W\rangle=0$.
The product rule gives $\mathcal N(P\psi)=(y\cdot\nabla P-\Delta_y P/2)\psi$
for polynomials $P$. Using $y\cdot\nabla U=4U$ and $y\cdot\nabla S=2S$
gives $\mathcal N(W\psi)=4W\psi$.

For the two Wick moments, write $U=T_{ABCD}y_Ay_By_Cy_D$ with each
capital index a row-colour pair and $T$ totally symmetric. There are
three pairings of the four slots, $(12)(34)$, $(13)(24)$ and $(14)(23)$.
Let $D_\eta$ and $C_\eta$ be the products of row and colour Kronecker
deltas for pairing $\eta$. Contraction with four copies of $y$
gives $S^2$ for $D_\eta C_\eta$ and
$\operatorname{tr}[(Y^TY)^2]$ for $D_\eta C_\xi$ with $\eta\ne\xi$,
where $Y$ is the matrix with rows $y_i$. Since the sum of squared minors
is $(S^2-\operatorname{tr}[(Y^TY)^2])/2$, the symmetric tensor is
$$
T=\frac14\sum_\eta D_\eta C_\eta
 -\frac1{12}\left(\sum_\eta D_\eta\right)\left(\sum_\eta C_\eta\right).
$$
As an operator between the first and last pairs of slots, the three
pairings in each of the row and colour spaces act on matrices by
trace reinsertion $J:M\mapsto(\operatorname{tr}M)I$, the identity,
and transposition $M\mapsto M^T$, respectively. In a space of
dimension $n$ the corresponding eigenvalue triples are $(n,1,1)$
on scalars, $(0,1,1)$ on symmetric traceless matrices and $(0,1,-1)$
on alternating matrices. Insert these triples for $n=D$ and $n=3$
in the formula for $T$. The scalar/scalar, scalar/traceless,
traceless/scalar, traceless/traceless and alternating/alternating
eigenvalues are $d/3,-d/6,-1/3,1/6,1/2$. The multiplicities are
$1,5,v,5v,3b_D$, with $v=D(D+1)/2-1$ and $b_D=D(D-1)/2$.
The two types with one alternating factor have eigenvalue zero.
Hence
$$
\operatorname{tr}T^2=\frac{d^2+v+3b_D}{4}=\frac{3Dd}{4},\qquad
\operatorname{tr}T^3=\frac{d^3-v+27b_D}{72}=\frac{Dd(D+11)}{72}.
$$
Wick ordering excludes within-factor pairs. For two copies of $W$,
all $4!$ contractions join the two sets of slots. For three copies,
two links join each pair of sets, so there are
$\binom42^3(2!)^3=1728$ contractions. Each link has covariance $1/2$.
The two patterns give $\operatorname{tr}T^2$ and $\operatorname{tr}T^3$.
Thus
$$
\langle W^2\rangle=24\,2^{-4}\operatorname{tr}T^2=\frac{9Dd}{8},
\qquad
\langle W^3\rangle=1728\,2^{-6}\operatorname{tr}T^3
                 =\frac{3Dd(D+11)}8 .
$$

For any real invariant polynomial $P$ with $\langle P\rangle=0$,
$M_P=\langle P^2\rangle>0$ and $\mathcal N(P\psi)=4P\psi$,
use the orthonormal singlet vectors $\psi$ and $P\psi/\sqrt{M_P}$.
Their compression of $H/F_D-9D/8$ is
$$
\begin{pmatrix}0&\beta_P\\ \beta_P&k_P\end{pmatrix},\qquad
\beta_P=\frac{\langle WP\rangle}{2d\sqrt{M_P}},\quad
k_P=4+\frac{\langle WP^2\rangle}{2dM_P}.
$$
The characteristic polynomial is $t^2-k_Pt-\beta_P^2$.
Its smaller root gives the variational bound
$$
\frac{E_0^{\rm inv}}{F_D}
 \le\frac{9D}{8}+\frac{k_P-\sqrt{k_P^2+4\beta_P^2}}2 .
$$

For $P=W$ the moments give $\beta_W^2=9D/(32d)$ and
$k_W=4+(D+11)/(6d)$. The unnormalized vector $(1,-\beta_W/5)$
has shifted quotient $(k_W-10)\beta_W^2/(25+\beta_W^2)$.
Substitution gives the rational correction used for $D\ge4$.
$$
 E_0^{\rm inv}/E_*\le U_D=G_D\!\left[1-\frac{4(35D-47)}{3(D-1)(809D-800)}\right],
 \qquad G_D=\frac{9D}{8}(D-1)^{1/3}.
$$

#### The trial from the spherical average of the potential

Since $\Delta_y S^2=4(p+2)S$, the polynomial
$Q=U-\lambda S^2$ with $\lambda=d/(p+2)$ is harmonic and
homogeneous of degree four. Its mean over each centred sphere is zero
by the mean-value property. Thus in the original coordinates the
spherical average of the potential is
$\overline V(r)=g^2 d\,r^4/[2(p+2)]$ with $r^2=\sum_i|x_i|^2$.
Write $P_V=V-\overline V$. Both $\psi_\alpha$ and $P_V\psi_\alpha$
are singlets, and $P_V\psi_\alpha$ is orthogonal to every radial
function. The kinetic image of $\psi_\alpha$ and
$\overline V\psi_\alpha$ are radial, so
$\langle P_V\psi_\alpha,H\psi_\alpha\rangle=\|P_V\psi_\alpha\|^2>0$.
The inequality is strict because on a commuting configuration of
positive radius $V=0$ and $\overline V>0$, and both functions are
continuous. With $\eta=P_V\psi_\alpha$ the Rayleigh quotient of
$\psi_\alpha-t\eta$ is
$$
\frac{\langle\psi_\alpha,H\psi_\alpha\rangle
      -2t\|\eta\|^2+t^2\langle\eta,H\eta\rangle}{1+t^2\|\eta\|^2}.
$$
Its derivative at $t=0$ is $-2\|\eta\|^2$, so small positive $t$ improves the upper
bound. [Spherical-average trial, full-read](https://github.com/arivero/navstokgap/issues/9#issuecomment-7143242402)

In $y$ coordinates $P_V=(g^2/(2\alpha^2))Q$ and
$\mathcal N(Q\psi)=4Q\psi$ by homogeneity and harmonicity.
To evaluate the remaining diagonal entry, decompose
$$
 W=Q+\lambda R(S),\qquad
 R(S)=S^2-2(a+1)S+a(a+1),\qquad a=p/2 .
$$
The radial variable $S$ has density $w(S)=S^{a-1}e^{-S}/\Gamma(a)$
and is independent of the angle. Its moments are
$\mu_j=\langle S^j\rangle=a(a+1)\cdots(a+j-1)$. Differentiating
gives $Rw=(S^2w)''$, so for a polynomial $B$ integration by parts
twice gives $\langle RB(S)\rangle=\langle S^2 B''(S)\rangle$.
The boundary terms vanish at zero because $a>0$ and at infinity
by Gaussian decay. In particular $\langle R^2\rangle=2\mu_2$.
With $B=R^2$ we have $B''=8(S-a-1)^2+4R$.
The moment identity gives $\langle S^2 R\rangle=2\mu_2$.
Under the density $S^2w/\mu_2$ the mean and variance are both $a+2$,
so $\langle S^2(S-a-1)^2\rangle=(a+3)\mu_2$. It follows that
$\langle R^3\rangle=8\mu_2(a+4)$.

The sphere mean of $Q$ gives $\langle QR^j\rangle=0$ for each $j$.
By homogeneity $Q^2$ has radial factor $S^4$, hence
$\langle Q^2 R\rangle=M_Q\,\langle S^4R\rangle/\mu_4=12M_Q$.
Expanding the second and third moments of $W=Q+\lambda R$ now gives
$$
\begin{aligned}
 M_Q&=\langle WQ\rangle=\langle W^2\rangle-2\lambda^2\mu_2
           =\frac{15Dd(D+2)}{8(3D+2)},\\
 \langle WQ^2\rangle
     &=\langle W^3\rangle-24\lambda M_Q-8\lambda^3\mu_2(a+4).
\end{aligned}
$$
This determines $\beta_Q^2=M_Q/(4d^2)$ and
$k_Q=4+\langle WQ^2\rangle/(2dM_Q)$. In physical units the diagonal
element $\langle P_V\psi_\alpha,H P_V\psi_\alpha\rangle$ is
$(g^2/(2\alpha^2))^2 M_Q F_D(9D/8+k_Q)$. Substituting $D=2$ and $D=3$
gives $(\beta_Q^2,k_Q)=(15/32,19/4)$ and $(225/704,87/22)$, respectively.

The two trial matrices give the following exact upper bounds on
$E_0^{\rm inv}/F_D$ after inserting their entries into the smaller
root formula.

| $D$ | Gaussian and $W\psi$ | Gaussian and $Q\psi$ |
| --- | --- | --- |
| $2$ | $(64-\sqrt{1450})/12$ | $(37-\sqrt{391})/8$ |
| $3$ | $27/8+(62-\sqrt{4087})/24$ | $27/8+(174-\sqrt{32751})/88$ |

For $D=2$, $16(0.396)^3<1$ and $(19.77)^2<391$. The separated
comparator and the $Q$ trial bound the gap in units of $E_*$ below by
$$0.396(6.425)-(37-19.77)/8=0.39055>0.39.$$
For $D=3$, the excited energy exceeds $4.3815 E_*$. Using
$(180.97)^2<32751$ and $2^{1/3}<1.26$ with the $Q$ trial gives
$$4.3815-1.26\left(\frac{27}8+\frac{174-180.97}{88}\right)>0.228.$$
The $W$ trial uses $(63.929)^2<4087$ and gives the stronger bound
$$
4.3815-1.26\left(\frac{27}8+\frac{62-63.929}{24}\right)
 =0.2302725>0.23 .
$$
Pavel obtains a sharper numerical ground energy for the three-matrix
model with a larger trial space.
[Pavel, equations (47)–(50), passage](https://arxiv.org/pdf/hep-th/0701283#page=4)

#### Bounds from four through eleven matrices

For $4\le D\le9$, $(L_D/G_D)^3=\pi^2(36+24/D-35/D^2-25/D^3)/384$ decreases while $U_D/G_D$ increases, by differentiation. At $D=9$, $L_9=3(177\pi/32)^{2/3}>20.124$ and $U_9=(81/4)(1-1072/155544)<20.111$. This proves positivity over the whole interval.

For the stronger four-matrix estimate and the ten- and eleven-matrix estimates, put $A=s(s-1)$ in the $j=0$ half-line. Fix one Dirichlet node $r_0$ and use two tangents to the convex potential $r+A/r^2$, with slopes $m_-<0$ inside and $0<m_+<1$ outside. A tangent of slope $m$ has intercept $c_m=3(A/4)^{1/3}(1-m)^{2/3}$. Measuring distance from the node gives the ground bound $c_m+mr_0+a_1|m|^{2/3}$ on either piece, where $a_1>2.338$ is the magnitude of the first negative Airy zero. On the inner piece extend the Dirichlet test function by zero to the half-line. Codimension one transfers the smaller bound to the first unsplit radial excitation. With slopes $-1,1/2$ choose the positive node at which the bounds agree. Their value is
$$
 (2^{2/3}+2^{1/3})(A/4)^{1/3}+(1+2^{1/3})a_1/3 .
$$
This exceeds $12.173$ for $D=10$ and $12.907$ for $D=11$. Respectively $C_D>1.914,2.0545$ and $U_D<23.268,26.514$. For $D=4$ use $A=99/4$, $r_0=101/25$ and tangent points $8/3,6$. Their slopes are $-1649/1024,37/48$ and intercepts $2673/256,33/16$. Both bounds exceed $7.135$, $C_4>0.92$, and $U_4=3^{1/3}\,898/203<6.382$. In each case the $j\ge2$ bound above exceeds the claimed radial floor. Multiplying the radial floors by the corresponding lower bounds on $C_D$ gives $E_1^{\rm inv}/E_*>6.564,23.299,26.517$ for $D=4,10,11$, respectively. Subtracting the corresponding ground-energy upper bounds gives the stated gap bounds. $\square$

These bounds use the supplied quantum action. At fixed $m,g$ the gaps
scale as $\hbar^{4/3}$, or as $\epsilon^{4/3}$ at fixed $S_0$ with
$\epsilon=\hbar/S_0$ and $h_P=2\pi\hbar$. The supersymmetric
completion changes the transverse zero-point energy. Proposition 7
gives $E_*=g_4^{2/3}\hbar c/L$ for the constant-mode substitution.
The periodic holonomy operator has its own domain and centre sectors.
Spectral transfer to a field Hamiltonian needs a sector identification,
nonconstant-mode and Schur estimates, and control of the continuum and
volume limits. [Periodic holonomy countertest](torus-valley-potential.md#a-centre-odd-variational-countertest) · [Higher-$D$ calculation, full-read](https://github.com/arivero/navstokgap/issues/9#issuecomment-7192117296)

### 3.3 Conditional orbit-area bounds and state counting

For the same classical scalar Hamiltonian, freeze $x\ne0$ and let
$E_y=p_y^2/(2m)+m\omega_x^2y^2/2$, $\omega_x=g|x|/\sqrt m$.
The transverse oscillator ellipse has area

$$J_y=\oint p_y\,dy=\frac{2\pi E_y}{\omega_x}
 =\frac{2\pi\sqrt m E_y}{g|x|}.$$

Indeed its semiaxes are $\sqrt{2mE_y}$ and
$\sqrt{2E_y/(m\omega_x^2)}$. The frozen-oscillator identity is exact;
adiabatic conservation along a valley is only a leading-order reading when
$|\dot x/x|\ll\omega_x$, or $|x|\gg x_{\rm ad}(E)=(2E)^{1/4}g^{-1/2}$.
The original Landau--Lifshitz §49 comparison was metadata only; the bound
below requires no adiabatic approximation.

**Conditional sublevel bound (former G08 Theorem 2).** Supply an arbitrary
action coefficient $a_0>0$ and name the restriction $\mathsf F(a_0)$ on instantaneous admitted states by
$J_y\ge\pi a_0$ when $x\ne0$ and $J_x\ge\pi a_0$ when $y\ne0$.
Then

$$E_y\ge\frac{a_0g|x|}{2\sqrt m},\qquad
 |x|,|y|\le\frac{2\sqrt m E}{a_0g}.$$

This follows directly from the ellipse formula and $E_y\le E$; interchange
$x,y$ for the other bound. Momenta also satisfy $|p|\le\sqrt{2mE}$, so the
restricted sublevel set is bounded. Without the restriction,
$y=p_y=0$, $x(t)=x_0+p_xt/m$ escapes at any positive kinetic energy.
At $a_0=\hbar$, the numerical lower bound is the oscillator inequality
in Theorem 5. Its quantum proof, however, uses a Hilbert space, derivatives,
normalization and the canonical momentum operator, all additional structure.

The classical restriction alone has no discrete spectrum and need not be
invariant under the full coupled dynamics. It does not even force a positive
infimum of the instantaneous admitted energies: at $x=y=r>0$ choose
$p_x^2=p_y^2=a_0g\sqrt m\,r$. Both area bounds hold while
$H=a_0gr/\sqrt m+g^2r^4/2\to0$ as $r\downarrow0$. Thus the former claim
that a classical area floor itself proves a spectral gap is withdrawn.
A dynamical, invariant trajectory class would require a separate argument.

For the following count set $a_0=\hbar$ solely to compare with Theorem 5,
and define ${E_*} =\hbar^{4/3}g^{2/3}m^{-2/3}$ and
$X(E)=2\sqrt mE/(\hbar g)$. This comparison does not derive physical $\hbar$.

**Floor-admitted phase-space volume.**  Without the floor the phase-space
volume $|\{H_{\rm cl}\le E\}|$ is infinite for every $E>0$ (Simon, Ann. Phys. 146 (1983) 209--220, p. 210, passage
read). With the floor it is finite, and it can be computed with both
valleys included. Write $R=\sqrt{2E}/g$, so that the potential is
below $E$ exactly where $|xy|\le R$; the momenta at $(x,y)$ fill a disc
of area $2\pi m(E-\tfrac{g^2}{2}x^2y^2)$. By the conditional sublevel bound every admitted
state lies in the box $|x|,|y|\le X(E)$. For $X(E)^2\ge R$, that is
$E\ge{E_*}/2$, the box carries the volume
$$P(E)=\iint_{|x|,|y|\le X}2\pi m\Big(E-\frac{g^2}{2}x^2y^2\Big)_+dx\,dy
=8\pi m\,ER\Big[\frac89+\frac23\ln\frac{X^2}{R}\Big]:$$
in each quadrant the strip $0\le x\le R/X$, where the $y$-integral of
$E-\tfrac{g^2}2x^2y^2$ runs to $X$, contributes $\tfrac89ER$, and the
region $R/X\le x\le X$, where it runs to $R/x$ and equals
$\tfrac23ER/x$, contributes $\tfrac23ER\ln(X^2/R)$. Inside the box the
floor removes, at each $(x,p_x)$ with $x\ne0$, the ellipse
$E_y<\hbar\omega_x/2$ of area $\pi\hbar$ in the $(y,p_y)$ plane
(the area identity above), and at each $(y,p_y)$ with $y\ne0$ the ellipse
$E_x<\hbar\omega_y/2$ of the same area. The admitted volume
$V(E)=|\{H_{\rm cl}\le E\}\cap\mathsf F(\hbar)|$ therefore obeys
$0\le P-V\le2\cdot\pi\hbar\cdot2X\cdot2\sqrt{2mE}=16\sqrt2\,\pi mE^{3/2}/g$.
With $ER=\sqrt2E^{3/2}/g$ and $X^2/R=2\sqrt2\,(E/{E_*})^{3/2}$,
$$V(E)=\frac{8\sqrt2\,\pi m}{g}\,E^{3/2}\Big[\ln\frac E{E_*}+\theta(E)\Big],
\qquad\ln2-\frac{10}9\le\theta(E)\le\ln2+\frac89 .$$
Since $\sqrt R=x_{\rm ad}(E)$, the hyperbola $|xy|=R$ crosses the
diagonal at the adiabatic scale defined above. To leading order $V$ is
twice the one-valley integral of $(8\pi/3)\sqrt2\,mE^{3/2}/(g|x|)$,
the transverse ellipse area $2\pi(E-p_x^2/2m)/\omega_x$ integrated over
$|p_x|\le\sqrt{2mE}$, over $x_{\rm ad}(E)\le|x|\le X(E)$. A floor $\kappa h_P$ with any
$\kappa>0$ in place of $h_P/2$ replaces $X$ by $X/(2\kappa)$, leaves the
bound on $P-V$ unchanged (the excluded ellipses grow by $2\kappa$ as the
box shrinks by $1/(2\kappa)$) and shifts both bounds on $\theta$ by
$-\tfrac43\ln(2\kappa)$, so the coefficient of $E^{3/2}\ln E$ is
independent of the floor value.

*Comparison with the exact count.* For the operator
$-\Delta+|xy|^\alpha$, Simon proves the limit
$E^{-1-1/\alpha}(\ln E)^{-1}N(E)\to\pi^{-1}$ (J. Funct. Anal. 53
(1983) 84--98, Theorem 1.4 and the display after Theorem 1.5,
pp. 85--86, passage read). At $\alpha=2$ this is
$N(E)\simeq\pi^{-1}E^{3/2}\ln E$, the growth also stated in Ann. Phys.
146, p. 212, end of Section 2. The dilation $x\mapsto\ell x$ with
$\ell^6=\hbar^2/(mg^2)$ carries
$H=-\frac{\hbar^2}{2m}\Delta+\frac{g^2}{2}x^2y^2$ to
$\frac{E_*}2(-\Delta+x^2y^2)$, because both coefficients become
$\hbar^2/(2m\ell^2)=g^2\ell^4/2={E_*}/2$. Hence
$N_H(E)\simeq(2\sqrt2/\pi)(E/{E_*})^{3/2}\ln(E/{E_*})$, while
the floor count gives
$V(E)/h_P^2=(2\sqrt2/\pi)(E/{E_*})^{3/2}[\ln(E/{E_*})+\theta(E)]$.
The leading terms agree, constant included. The identification
$N\approx V/h_P^2$ is the Weyl heuristic, and the agreement is a comparison
of two computed leading terms; Simon's proof runs through a
Feynman--Kac lower bound and sliced-bread upper bounds. The leading coefficient is independent of the chosen positive floor
multiple. Agreement therefore cannot select its value or establish a
classical area restriction as the physical origin of the quantum count. Simon
(p. 86) calls a general geometric interpretation of the constant
$\pi^{-1}$ an open question; no search was run for later literature
that supplies one, and no novelty is claimed.

**Semiclassical channel levels.** With $J_y=(n+\tfrac12)h_P$ conserved, the valley
motion has effective Hamiltonian $p_x^2/2m+\kappa_n|x|$,
$\kappa_n=(n+\tfrac12)\hbar g/\sqrt m$, and Bohr--Sommerfeld
quantization $\oint p_x\,dx=(N+\tfrac12)h_P$ with
$\oint p_x\,dx=\tfrac{8\sqrt{2m}}{3}E^{3/2}/\kappa_n$ gives
$$E^{\rm BS}_{n,N}={E_*}\Big[\frac{3\pi(2n+1)(2N+1)}{16\sqrt2}\Big]^{2/3},
\qquad{E_*}=\hbar^{4/3}g^{2/3}m^{-2/3}.$$
The unit ${E_*}$ is the exact one of Theorem 5(4); the pure numbers are semiclassical estimates
of $e_n$ and are labelled as such. The estimate describes one channel,
the $x$-axis with its two half-valleys. The $y$-axis gives the same
levels, so counting both channels doubles every level, and the
coupling of the channels and of different $n$ near the origin, where
the adiabatic reading fails, is ignored. The quantization rules add a discrete set of positive approximate
channel levels. They are extra assumptions; they are not a spectral
consequence of the classical area restriction.
The splitting of the doublets and the simplicity of the ground state,
which the Jaffe--Witten conditions need, come from Theorem 5(3).
As a consistency check, each channel and each $n$ contribute
$\frac{4\sqrt2}{3\pi}(E/{E_*})^{3/2}/(n+\tfrac12)$ levels below $E$;
summed over both channels and over $n$ up to the adiabatic limit
$n_*\simeq2^{-1/4}(E/{E_*})^{3/4}$, where the turning point
$E/\kappa_n$ reaches $x_{\rm ad}(E)$, they give
$(2\sqrt2/\pi)(E/{E_*})^{3/2}\ln(E/{E_*})$ to leading order,
the same leading term as the volume count.

For $SU(2)$, each of the two frozen transverse oscillator directions
can instead be assigned area at least $\pi a_0$. Their sum gives
$E_\perp\ge a_0g|\vec x_i|/\sqrt m$ and the corresponding classical
sublevel bound $|\vec x_i|\le\sqrt m E/(a_0g)$. The quantum counterpart
is Theorem 6(1); imposing a classical restriction does not reproduce its
operator domain or state space. For an abelian matrix model, or $D=1$,
there is no transverse restoring oscillator: this restriction supplies no
valley confinement, and the quantum model is free.

### 3.4 Torus truncation and the uniformity problem

**Proposition 7.** For SU(2) Yang--Mills on a spatial torus of side $L$
with action $S=-\frac{\hbar}{4g^2}\int F^a_{\mu\nu}F^{a\mu\nu}\,d^3x\,c\,dt$
($g$ dimensionless, $[A]=$ length$^{-1}$), temporal gauge and the
constant-mode ansatz $A^a_i(x,t)=a^a_i(t)$, the Hamiltonian is
$$H_0=\frac{g^2c}{2\hbar L^3}\sum_{i=1}^3|\vec p_i|^2
+\frac{\hbar cL^3}{2g^2}\sum_{i<j}|\vec a_i\times\vec a_j|^2,\qquad
[a^a_i,p^b_j]=i\hbar\delta_{ij}\delta^{ab},$$
which is Theorem 6 with $D=3$, $m=\hbar L^3/(g^2c)$ and
$g_B^2=\hbar cL^3/g^2$. Its energy unit is
$${E_*}=\hbar^{4/3}g_B^{2/3}m^{-2/3}=\frac{g^{2/3}\,\hbar c}{L},$$
so the unrestricted zero-mode gap is $\delta_1^{(3)}g^{2/3}\hbar c/L$.
On the Gauss-invariant sector write instead
$\Delta_{0,\rm inv}(L)=\delta_{\rm inv}^{(3)}g^{2/3}\hbar c/L$,
where $\delta_{\rm inv}^{(3)}\ge\delta_1^{(3)}>0$; equality is not asserted.
Both truncation gaps decay as $1/L$ at fixed coupling.

*Proof.* With $F^a_{0i}=c^{-1}\dot a^a_i$ and $F^a_{ij}=(\vec a_i\times\vec
a_j)^a$ the Lagrangian is $\frac{\hbar L^3}{2g^2c}\sum|\dot{\vec a}_i|^2
-\frac{\hbar cL^3}{4g^2}\sum_{i,j}|\vec a_i\times\vec a_j|^2$.
The momenta are $\vec p_i=m\dot{\vec a}_i$, so the Legendre transform of
the kinetic term gives $\sum_i|\vec p_i|^2/(2m)$. The ordered sum of
cross-product squares is twice the unordered sum, giving the quartic
coefficient $g_B^2/2$ in $H_0$. Substitution
of these mechanical parameters into the fixed-parameter energy unit
gives
$$
\hbar^{4/3}
\left(\frac{\hbar cL^3}{g^2}\right)^{1/3}
\left(\frac{\hbar L^3}{g^2c}\right)^{-2/3}
=\frac{\hbar c}{L}g^{2/3}.
$$
The torus formula has one power of $\hbar$ at fixed $g,c,L$. $\square$

Lüscher's small-volume expansion (Nucl. Phys. B219 (1983) 233; abstract)
states that the torus spectrum is discrete and expands in powers of
$g^{2/3}$ with $g$ the renormalized coupling; Proposition 7 is the leading constant-mode model used in that
approximation, not a uniform error theorem for the full field Hamiltonian, and Lüscher--Münster (Nucl. Phys. B232 (1984) 445; abstract) carry
it to one loop for SU(2) and locate the crossover to large-volume behaviour
near $z=M(0^+)L\simeq2$. Jaffe and Witten write (p. 7 of the local PDF) that
"no present ideas point the direction to establish the existence of a mass
gap that is uniform in the volume". Proposition 7 shows the difficulty in
the solved sector: $\Delta_0(L)>0$ for every $L$ with
$\inf_L\Delta_0(L)=0$. Uniformity would need $g(L)^{2/3}/L$ bounded below,
outside the weak-coupling regime where the truncation is justified; the
compensation must come from the crossover regime, where the expansion no
longer applies. In the language of the dimensional theorem cited in §1, $L$ is a fixed apparatus
length that enters the monomial and makes the finite-volume floor
non-universal, and the uniformity requirement is exactly the demand that
the floor be independent of it.

The supersymmetric contrast identifies the mechanism once more: de Wit,
Lüscher and Nicolai (Nucl. Phys. B320 (1989) 135; abstract) prove that the
supersymmetric matrix-model Hamiltonians have continuous spectrum starting
at zero, through low-energy states along the same abelian valleys. The
fermionic zero-point energy cancels the bosonic $\hbar\omega/2$ per
transverse mode, so the confining term of Theorem 5 vanishes. The uncancelled bosonic transverse energy is the confinement mechanism
in Theorems 5--6. Its cancellation removes this argument in the cited
supersymmetric models.

The [Feshbach treatment](weak-coupling-feshbach-reduction.md) states the
separate complement, Schur and effective-gap estimates needed to transport
this truncation into a renormalized field theorem. The
[three-dimensional scaling problem](three-dimensional-gap-one-function.md)
uses $D=2$, with its own physical construction and order of limits.

## 4. Gap-to-action units and the field dimension

**Gap-to-action unit (C132a; former G08 Proposition 4).** Let the classical model with fixed constants $m$, $g$
(dimension vectors $d_m=(1,0,0)$, $d_g=(\tfrac12,-1,-1)$) be enlarged by
any fixed constants, and suppose the enlarged theory has a positive finite
gap $\Delta$ depending on the fixed constants only. Then the theory has
the action unit
$$A=\Delta^{3/4}\,m^{1/2}\,g^{-1/2},$$
and conversely an action unit $A$ gives the energy unit
$A^{4/3}g^{2/3}m^{-2/3}$.

*Proof.* Energy has dimension vector $(1,2,-2)$ and action $(1,2,-1)$. The
system $a\,d_m+b\,d_g+c\,(1,2,-2)=(1,2,-1)$ has the unique solution
$a=\tfrac12$, $b=-\tfrac12$, $c=\tfrac34$: the length and time components
give $-b+2c=2$, $-b-2c=-1$, hence $c=\tfrac34$, $b=-\tfrac12$, and the mass
component gives $a=\tfrac12$. So $m^{1/2}g^{-1/2}\Delta^{3/4}$ has action
dimension whatever the extra constants are. The converse energy monomial follows from Theorem 3 with $k=4$,
but dimensional permission does not establish any spectrum or positive gap. $\square$

A supplied positive finite gap gives this action unit, and a supplied action
unit gives an energy unit. These are equivalent *unit constructions*.
Theorem 5 supplies the additional spectral content
$\Delta=\delta_1{E_*}$, $0<\delta_1<\infty$, for the quantized model.

**Field dimension (C132b; Proposition 10 and former G08 Proposition 5).** Write the Euclidean Yang--Mills action with the gauge field
as a connection, $D=\partial+A$, $[A]={\rm length}^{-1}$, $x_0=ct$:
$$S_E=\frac1{4g_{\rm cl}^2}\int F^a_{\mu\nu}F^a_{\mu\nu}\,d^dx,\qquad
[1/g_{\rm cl}^2]={\rm action}\cdot{\rm length}^{4-d}.$$
The weight $e^{-S_E/\hbar}$ depends on the coupling through
$\lambda_d=\hbar g_{\rm cl}^2$, of dimension length$^{d-4}$; in $d=4$ the
repository writes $g^2=\hbar g_{\rm cl}^2$, a pure number (the trace-normalized action has the same dimension).
With the speed $c$ and a gap $\Delta$:

1. In $d=2$ and $d=3$ the pair $(1/g_{\rm cl}^2,c)$ contains neither an
   action unit nor an energy unit. Adjoining $\Delta$ gives exactly one
   action unit, adjoining $\hbar$ gives exactly one energy unit, and the
   same gap/action unit construction holds, without a positivity theorem.
2. In $d=4$, $1/g_{\rm cl}^2$ is itself an action unit. The constants
   $(1/g_{\rm cl}^2,c,\Delta)$ are dimensionally independent and their
   only action monomial is $1/g_{\rm cl}^2$, with $\Delta$ at exponent
   zero. The constants $(1/g_{\rm cl}^2,c,\hbar)$ contain no energy,
   length or time unit. So "gap $\Rightarrow$ action unit" holds
   trivially and "action unit $\Rightarrow$ gap" fails.

| $d$ | classical constants (with $c$ for Yang--Mills) | action unit with $\Delta$ adjoined | energy unit with $\hbar$ adjoined |
| --- | --- | --- | --- |
| 2 | $1/g_{\rm cl}^2\sim(1,4,-1)$ | $(1/g_{\rm cl}^2)^{1/3}c^{-2/3}\Delta^{2/3}$ | $\hbar^{3/2}g_{\rm cl}\,c=\hbar c\,\lambda_2^{1/2}$ |
| 3 | $1/g_{\rm cl}^2\sim(1,3,-1)$ | $(1/g_{\rm cl}^2)^{1/2}c^{-1/2}\Delta^{1/2}$ | $\hbar^2g_{\rm cl}^2\,c=\hbar c\,\lambda_3$ |
| 4 | $1/g_{\rm cl}^2\sim(1,2,-1)$, an action | $1/g_{\rm cl}^2$ itself; $\Delta$ enters with exponent $0$ | none: $\hbar g_{\rm cl}^2=g^2$ is a pure number |
| mechanics, $k=-2$ | $m$, $\lambda\sim(1,4,-2)$ | $\sqrt{m\lambda}$ already classical; $\Delta$ adds nothing | none: $2m\lambda/\hbar^2$ is a pure number |

*Proof.* Dimension vectors are over (mass, length, time); action is
$(1,2,-1)$, energy $(1,2,-2)$, $c\sim(0,1,-1)$. Solve
$a\,d_{1/g_{\rm cl}^2}+b\,d_c+c'\,(1,2,-2)=(1,2,-1)$. For $d=3$, adding the
length and time equations gives $2a=1$, then $c'=\tfrac12$, $b=-\tfrac12$;
for $d=2$ the sum gives $3a=1$, then $c'=\tfrac23$, $b=-\tfrac23$; for $d=4$
it gives $a=1$, then the mass equation gives $c'=0$ and the length equation
$b=0$. The determinants of the three dimension vectors are $-3$, $-2$, $-1$
for $d=2,3,4$, so each solution is unique. With $\hbar\sim(1,2,-1)$ in place
of $\Delta$ the determinants are $-2$ and $-1$ for $d=2,3$, and the displayed
energy monomials have vector $(1,2,-2)$ by direct addition. In $d=2,3$ the
pair $(1/g_{\rm cl}^2,c)$ alone fails: the mass and length equations fix
$a=1$ and $b=-2$ (respectively $b=-1$), and the time component is then $1$
(respectively $0$), never $-1$ or $-2$. In $d=4$, $1/g_{\rm cl}^2$ and
$\hbar$ have the same vector, so the span is that of $(1,2,-1)$ and
$(0,1,-1)$; $a(1,2,-1)+b(0,1,-1)=(1,2,-2)$ forces $a=1$ (mass), $b=0$
(length) and then $-1=-2$ (time), and the targets $(0,1,0)$ and $(0,0,1)$
fail at the time component in the same way. The $k=-2$ row is §6 below. $\square$

In $d=2,3$ the quantum theory in infinite volume has the constants
$(\hbar,c,\lambda_d)$, which are independent, so a gap that depends on them
alone is $\Delta=\kappa\,\hbar c\,\lambda_d^{1/(4-d)}$ with a pure number
$\kappa$ (the dimensional theorem cited in §1). The action unit of the table is then
$\kappa^{2/3}\hbar$ in $d=2$ and $\kappa^{1/2}\hbar$ in $d=3$: the gap returns
$\hbar$ up to a pure number.

Two facts fix the reading of the table. First, the overall factor
$1/g_{\rm cl}^2$ drops out of the classical field equations
$D_\mu F_{\mu\nu}=0$ in every dimension (the field normalization above), and the
dilation $A\mapsto sA(sx)$ maps solutions to solutions in every $d$ while
multiplying the action by $s^{4-d}$. The classical field equations are therefore dilation covariant in every
dimension; they supply no chosen solution length. The normalization
$1/g_{\rm cl}^2$ still converts solution geometry into action and energy. The difference between the
rows becomes physical through the quantum weight $e^{-S_E/\hbar}$, whose
coefficient $1/\lambda_d=1/(\hbar g_{\rm cl}^2)$ has dimension
length$^{4-d}$. In $d=2,3$ the weight carries a length and, with $c$, an
energy, and a gap is a pure number times that energy. In $d=4$ the weight
carries the pure number $1/g^2$ and no length. Second, $d=4$ is
action-critical in the sense of §6, and shares its row type with
the inverse-square potential: the classical constants own an action unit
and no energy unit. This is the dimensional reason the four-dimensional
problem is one-directional. A gap needs a length that the constants of the
weight do not contain; dimensional transmutation generates it from the
regulator (the field normalization above), and the unique action monomial formed using the classical coupling,
$c$ and that gap still equals the $1/g_{\rm cl}^2=\hbar/g^2$ already present. Along the continuum
trajectory of asymptotic freedom $g^2(a)\to0$, so this bare action unit grows
without bound in units of $\hbar$; the continuum theory keeps $\hbar$, $c$
and the transmuted scale, the dimensionless coupling having been traded for
that scale. The same normalization distinction applies to C132a: the trajectories of
$H_{\rm cl}$ depend on $g^2/m$ alone and $m$ normalizes the action, while an actual spectral gap additionally depends on the specified
quantization; the unit conversion itself does not.

## 5. Free fields, compact groups and the exact circle theory

 Let $H$
be the second quantization on Fock space of a one-particle operator
$\hbar\Omega$ with $\Omega\ge0$ the classical frequency operator. Then
$\operatorname{spec}(H)\setminus\{0\}$ has infimum
$\hbar\inf(\operatorname{spec}\Omega\setminus\{0\})$. In particular a free
quantum field has a gap if and only if its classical dispersion relation
has one.

*Proof.* On the $n$-particle sector $H$ acts as $\hbar\sum_{j\le n}\Omega_j$;
its spectrum is the closure of $n$-fold sums of spectral values of
$\hbar\Omega$, and the one-particle sector attains the infimum. $\square$

**Corollary 9 (Maxwell).** In a periodic box of side $L$, Coulomb gauge and
two transverse polarizations give $H=\sum_{k\ne0,\sigma}\hbar c|k|\,
n_{k\sigma}$ after normal ordering, $k\in(2\pi/L)\mathbb Z^3$: the gap is
$2\pi\hbar c/L$ and tends to zero as $L\to\infty$, where the spectrum is
$[0,\infty)$. A scale-covariant classical dispersion $\omega(sk)=s\omega(k)$
has infimum zero in infinite volume; a mass term gives
$\omega=\sqrt{c^2k^2+\mu^2c^4/\hbar^2}$ and the supplied gap $\mu c^2$, and
gauge invariance excludes the Maxwell mass term $A_\mu A^\mu$. The constant
modes are free ($k=0$, spectrum $[0,\infty)$ already at finite $L$) in the
non-compact theory; in compact $U(1)$ they live on a torus and contribute
energies proportional to $\hbar c/L$ as well. Free quantization therefore
generates no scale: this free compact finite-volume gap is $\hbar c/L$ times a
number.

**Compact abelian theories.** Compactness admits topological sectors
absent from noncompact free Maxwell theory. Osterwalder--Seiler's compact-group
strong-coupling construction, Polyakov's three-dimensional monopole mechanism,
Göpfert--Mack's all-coupling Villain gap, and the four-dimensional weak-coupling
Coulomb phase have different operators and limiting assumptions. Read levels
and precise references remain in [B78](../references/batches/B78.md).
The [Villain treatment](villain-monopole-refinement.md) retains the normalized
measure bounds and distinguishes the fixed-physical-coupling massless limit
from Göpfert--Mack's massive Gaussian scaling. A gapped lattice theory can
therefore have a massless continuum limit. The former Debye formula with a
dimensionless $\beta$ times $a^{-3}$ was not dimensionally a mass-squared
formula and is withdrawn in this normalization; use the canonical trajectory
and correlation bounds instead of that unchecked prefactor.

### The exact two-dimensional holonomy spectrum

**Proposition 11.** Pure Yang--Mills on a spatial circle of circumference
$L$, in temporal gauge with Gauss's law imposed, has as its only
gauge-invariant degree of freedom the holonomy $U\in G$ up to conjugation.
The physical Hilbert space is $L^2(G)^G$, the class functions, and with
$S=\frac1{2g_{\rm cl}^2}\int\operatorname{tr}F^2$ the Hamiltonian is
$H=\frac{g_{\rm cl}^2\hbar^2cL}{2}\,C$, where $C$ is the quadratic Casimir acting on
class functions. By Peter--Weyl the eigenfunctions are the characters
$\chi_R$ and
$$E_R=\frac{g_{\rm cl}^2\hbar^2cL}{2}\,C_2(R),\qquad
E_{\rm trivial}=0,\qquad
\text{gap}=\frac{g_{\rm cl}^2\hbar^2cL}{2}\,C_2(R_{\min})>0 ;$$
for $SU(N)$ with $\operatorname{tr}T^aT^b=\tfrac12\delta^{ab}$,
$C_2(\text{fund})=(N^2-1)/(2N)$, and for $U(1)$, $E_n=\frac{e^2\hbar^2cL}{2}n^2$
with $n\in\mathbb Z$ from compactness.

*Proof.* Gauss's law $D_xE=0$ makes the electric field covariantly
constant along the circle, so on class functions of the holonomy $E$ acts
as the left-invariant derivative and $\int_0^L\operatorname{tr}E^2\,dx$ as
$L$ times the Laplacian on the group; $H=\frac{g_{\rm cl}^2}{2}\int\operatorname{tr}E^2$
follows from $E=\dot A/g_{\rm cl}^2$, and restoring $\hbar,c$ uses $[g_{\rm cl}^2\hbar]=L^{-2}$
from §4. Characters diagonalize the Laplacian on class
functions with eigenvalue the Casimir. $\square$

The states are electric flux lines wrapping the circle, $E_R/L$ is a string
tension, and there are no propagating excitations: the theory has no local
degrees of freedom. The gap grows linearly with $L$ and diverges as
$L\to\infty$, so the Jaffe--Witten finiteness requirement $m<\infty$ fails
in infinite volume, where the finite-energy Hilbert space is the vacuum
alone. Abelian and non-abelian groups behave identically here; the
commutator plays no role in $d=2$ because there are no transverse spatial
directions, in agreement with $D=1$ in Theorem 6. Exact solvability on the
Euclidean side is Migdal's and Witten's (Commun. Math. Phys. 141 (1991)
153); rigorous constructions of the two-dimensional Yang--Mills measure are
Driver's, Gross--King--Sengupta's and Lévy's (B78).

## 6. Singular quantum mechanics: a scale is not a completion theorem

**Proposition 12 (two-dimensional delta potential).** For
$H=-\frac{\hbar^2}{2m}\Delta-\lambda\delta^2(\vec r)$ on $\mathbb R^2$,
$m\lambda/\hbar^2$ is dimensionless and the classical problem has no
energy scale. With a momentum cutoff $\hbar\Lambda$ the bound-state
condition is
$$1=\frac{m\lambda}{2\pi\hbar^2}\ln\Big(1+\frac{\hbar^2\Lambda^2}{2m|E_B|}\Big),
\qquad
|E_B|=\frac{\hbar^2\Lambda^2}{2m}\Big(e^{2\pi\hbar^2/(m\lambda)}-1\Big)^{-1}.$$
Removing the cutoff with $\lambda(\Lambda)$ chosen to keep $E_B$ fixed
defines the theory by the scale $E_B$ alone. The spectrum is
$\{E_B\}\cup[0,\infty)$.

*Proof.* In momentum space
$\tilde\psi(p)=\lambda\psi(0)/(p^2/2m+|E_B|)$, and
$\psi(0)=\int_{|p|<\hbar\Lambda}\tilde\psi\,d^2p/(2\pi\hbar)^2$ gives
$1=\frac{\lambda}{(2\pi\hbar)^2}\cdot2\pi\int_0^{\hbar\Lambda}
\frac{p\,dp}{p^2/2m+|E_B|}=\frac{m\lambda}{2\pi\hbar^2}\ln(1+\hbar^2\Lambda^2/2m|E_B|)$.
$\square$

This chosen nontrivial point interaction has an isolated bound state and
excitation threshold $|E_B|$ after shifting the ground energy to zero. Its
continuum is the escaping one-particle continuum, not a reconstructed field
spectrum. Specifying a nontrivial renormalized interaction supplies $E_B$;
well-defined quantum dynamics also permits the scale-free free operator.
Thus this example shows transmutation *within a selected interaction class*,
not that every consistent completion must introduce a scale.

**Proposition 13 (inverse-square domain and stability distinction).** In the
$s$ wave of $-\hbar^2\Delta/(2m)-\lambda/r^2$, put
$\gamma=2m\lambda/\hbar^2>0$. The reduced expression is
$-(\hbar^2/(2m))(u''+\gamma u/r^2)$ on $L^2(0,\infty)$.
For $0<\gamma\le1/4$, Hardy's inequality gives a nonnegative Friedrichs
extension with spectrum $[0,\infty)$ and no bound state. This names the
extension: non-essential self-adjointness does not by itself force a new
scale or the same spectrum for every boundary condition.

For $\gamma>1/4$, write $\nu=\sqrt{\gamma-1/4}$. The local indices are
$1/2\pm i\nu$, so a self-adjoint origin condition fixes their relative phase,
equivalently a length modulo discrete rescaling. The negative eigenvalues
form a two-sided geometric tower

$$E_n=-{E_*}^{\rm ext}\exp(-2\pi n/\nu),\qquad n\in\mathbb Z,
\qquad {E_*}^{\rm ext}>0.$$

They accumulate at zero as $n\to+\infty$ and are unbounded below as
$n\to-\infty$. There is no ground state or stable positive excitation gap
in this unregularized supercritical model. Keeping only the tower toward zero
would silently discard half the extension's spectrum. A short-distance
regularization that stabilizes it is an additional model.

The indices follow from $u=r^s$, $s(s-1)+\gamma=0$. The domain and full
tower statements are checked in
[Dereziński--Richard](https://arxiv.org/pdf/1604.03340), §§2.2--2.3 and
Theorem 5.5 (passages re-read during consolidation), already used for the
[singular-domain comparison](self-sufficiency-contrast.md). In the subcritical
range scale-preserving self-adjoint choices exist; at supercritical coupling
self-adjointness does not restore semiboundedness. The earlier inference
“well-defined dynamics forces a stable scale” is therefore withdrawn.

Classically $m\lambda$ has action-squared units and fall to the centre occurs
below angular momentum $\sqrt{2m\lambda}$. This action-critical dimensional
comparison with relativistic Coulomb thresholds survives; its domains,
quantum dynamics and admissibility premises are different. The remaining
Thorn, Camblong, Case and Essin--Griffiths leads retain B78's metadata-level
qualification and are not substituted for the domain theorem just read.

## 7. Consequence for STATE

The matrix gap is proved **after** quantum state/operator structure and
physical $\hbar$ are supplied. The classical orbit-area restriction gives a
bounded sublevel region and the displayed leading volume count; its Weyl
comparison and Bohr--Sommerfeld rules do not turn it into a classical derivation
of quantum spectral discreteness. The continuum problem adds control of the
nonzero modes, volume/cutoff limits and physical spectral weight. The exact
circle spectrum has global electric flux and no propagating local excitations.
These different mechanisms cannot be combined into a universal implication
“positive action implies mass gap”.

For comparison, constant-force motions at fixed $m,F$ admit
$x\mapsto sx$, $t\mapsto s^{1/2}t$, $v\mapsto s^{1/2}v$. Their Galileo
comparison $F^2\tau^3/(2m)$ scales by $s^{3/2}$ and area
$vF\tau^3/(6m)$ by $s^2$, giving zero infima when all such alternatives are
admitted. A supplied length gives $\sqrt{mF\ell_0^3}$; a supplied speed gives
$m^2c^3/F$; fixed charge and speed give $k_e/c$. Units do not by themselves
bound these observables. The [action-selection treatment](action-unit-dimensional-selection.md)
and [Newton insertion proof](newton-insertion-action.md) own those classical
arguments.

The former “similarity anomaly” route remains a question: can an independently
specified physical composition law exclude every zero-action completion?
Associativity, positivity and definability alone have supplied no such theorem;
scale-free formulation does not by itself establish similarity covariance.
Classical chords and zero/nonzero Gaussian families already compose. The
singular examples in §6 illustrate boundary choices and possible instability,
not a derivation of physical $\hbar$ from consistency.

Sources for the matrix theorem are Simon (Ann. Phys. **146** (1983) 209--220,
pp. 210--212, passage) and his counting theorem (J. Funct. Anal. **53** (1983)
84--98, pp. 85--86, passage). The finite-volume Lüscher/Lüscher--Münster and
supersymmetric de Wit--Lüscher--Nicolai comparisons were abstract-level reads;
Reed--Simon theorem numbers were corroborated through citing passages rather
than a full book audit. [B78](../references/batches/B78.md) and
[B79](../references/batches/B79.md) preserve the reading boundaries for the original qualitative comparison. Theorem 6a adds the finite-dimensional excitation bounds by written derivation. Its independent review and historical priority remain open.
