# Recoil at a distance and a gap in the allowed actions

**6.1 Sol Max, 1 January 2027.** Place a body far from the centre of mass
of six gravitating bodies and give it an outward velocity. At a fixed
time ask only whether it has gone one unit farther than free flight
would suggest. Can its answer still depend on the six as its starting
distance tends to infinity?

For one fixed reciprocal force law the answer distinguishes exactly
the families of trial reduced actions bounded away from zero. The test
uses a bounded function of one position. No bound on mean kinetic
energy, accumulated action or extractable work is imposed. The
six-body launch can be smooth, independent of the distant body, and
confined to a compact set of separated positions and finite velocities.

**The physical price.** The extra body responds to the *sum of the
binding potentials* of the six. Its distance changes the strength of
their attraction by a fraction tending exponentially to zero. This is
a many-body potential. It is an additional admissible contact in the
theorem. The six alone have the ordinary Newtonian point law in the
limit of infinite separation. A seventh mass interacting by the
ordinary sum of six inverse-square forces is a different problem.
Capping the binding that enters the contact defeats the test, even
with the same singular internal gravity. For the ordinary pairwise
law, §8 gives a distance bound and reduces a possible failure of
decoupling to close encounters with the last mass.

The calculation uses the positive phase volume of finite-time
noncollision escape in [OpenAI, paper I](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Sharp-phase-volume-thresholds-for-Newtonian-explosion-and-superhyperbolic-escape-December-29-2026/paper.pdf)
(Theorem 1.1, passage). The packet argument adapts
[paper V](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Newtonian-explosions-and-superlinear-escape-in-the-semiclassical-limit-December-29-2026/paper.pdf)
(§3, passages). The two preprints are external inputs, without an
independent verification here. Their theorems do not include the
recoiling body.

## 1. The test and the gap

Use three spatial dimensions. Remove the overall centre of mass.
Write $x$ for orthonormal mass coordinates of the internal motion of
$N$ bodies about their common centre, and $y$ for the distance of
one further body from that centre. Choose the reduced mass of this
last relative motion as mass unit, and fix length and time units
$L_0,T_0$. With that mass $M$, put $S_0=ML_0^2/T_0$. In the proof
$h=a/S_0$ is dimensionless, $a$ the trial reduced action. Identification
with physical $\hbar$ would give $h=\epsilon=\hbar/S_0$ and
$h_P=2\pi\hbar$. There is no time mesh in this problem.

Use radial motion for the last body. Classically its angular momentum
is zero. Quantum mechanically use the rotation-invariant sector and
the usual radial isometry $f(y)\mapsto\sqrt{4\pi}\,y f(y)$ from radial
three-space to the half-line with the Dirichlet kinetic operator.
In these units the Hamiltonian is
$$
 H_{h,\rho}=\tfrac12 |P_x|^2+\tfrac12 P^2-g(y)U_\rho(x),\qquad
 U_\rho=\sum_{i<j} c_{ij} u_\rho(|q_i-q_j|).                 \tag{1}
$$
Here $q_i$ are centred positions, $c_{ij}=Gm_im_j$ in the chosen
units, $P_x=-ih\nabla_x$ and $P=-ih\partial_y$. On the half-line
only $P^2$ is used as an observable. We use $P$ itself on an auxiliary
full line. For $h=0$ take ordinary Hamiltonian mechanics with momenta
$p_x,p$. For $\rho>0$ take any smooth radial softening, bounded for
each $\rho$, with
$$
 0\le u_\rho(r)\le 1/r,\qquad u_\rho(r)=1/r\quad(r\ge\rho).
$$
Use $u_0(r)=1/r$ for $h>0$. In Theorem 1 no uniform bound on core
derivatives will be used. The classical point case is tested by
removal of the core. It has no assumed continuation after escape.

Here is one smooth law for all distances. Set $R_j=16j$ for $j\ge1$.
Let $b$ be the probability density proportional to
$\exp[-1/s-1/(1-s)]$ on $0<s<1$, extended by zero, and $B$ its
cumulative distribution. Put
$$
 g(y)=\tfrac12+\sum_{j\ge1}2^{-j-1} B(y-R_j-2),\qquad w=g'.
                                                               \tag{2}
$$
Thus $1/2\le g\le1$. On the shelf around $R_n$ the strength is
$g_n=1-2^{-n}$. Between $R_n+2$ and $R_n+3$ it increases by
$2^{-n-1}$. On going out, the body gains momentum at the rate
$w(y)U_\rho(x)$, and the binding changes in the very same Hamiltonian.
The total energy is conserved. The force on the internal centre is
opposite to the force on the additional body, as follows also by
restoring their relative vector in (1). The independent rotations of
the two sets of coordinates are symmetries.

**Launch.** Choose a smooth probability density $\mu$ of internal
phase points $z=(x_0,p_0)$, compactly supported away from coincidences.
For $0<h\le1$ mix translated, modulated packets
$$
 h^{-d/4}\phi((x-x_0)/\sqrt h)\exp(ip_0\cdot x/h),
 \qquad d=3(N-1),
$$
with this law, using a fixed normalized smooth compactly supported
$\phi$. Take independently the radial wave
$u(y-R_n)e^{iy/h}$ with $u$ normalized, smooth and supported in
$(-1/8,1/8)$. For $h=0$ use the same labels $z$, initial radial
density $|u(y-R_n)|^2$ and velocity one. All quantities except the
initial translation, packet scaling, action and regulator are fixed.

Take a smooth nondecreasing $0\le F\le1$ equal to zero through 10
and one from 11 on. At time 9 put
$$
 D_n(h,\rho)=\langle F(y-R_n)\rangle_{H_{h,\rho}}
              -\langle F(y-R_n)\rangle_{\rm free}.                \tag{3}
$$
Free means $g\equiv1$, so only the extra body has free flight.
Given a nonempty family $\mathcal A\subset[0,1]$, ask for
$$
 \lim_{\substack{n\to\infty\\ \rho\to0}}
       \sup_{h\in\mathcal A} |D_n(h,\rho)|=0.                    \tag{4}
$$
The limit is joint, with the undefined corner $(h,\rho)=(0,0)$
omitted. One may require only the weaker order of first removing the
core at each $h$ (upper limit of the absolute error), then taking the
supremum, then increasing $n$.

**Theorem 1.** With six internal bodies of any positive masses there
is a launch as above for which, in either version,
$$
             \text{(4) holds}\quad\Longleftrightarrow\quad
                      \inf\mathcal A>0 .                         \tag{5}
$$
In fact for every sufficiently large fixed $n$,
$$
             \liminf_{(h,\rho)\to(0,0)}D_n(h,\rho)\ \ge\ 9/10.   \tag{6}
$$
Any constant strictly below one can replace $9/10$ by choosing the
launch once. With two through five internal bodies, (4) holds for
every indicated density and even $\mathcal A=[0,1]$.

The premise in (4) is a limited form of independence at large
separation. Translating a freely receding body out of reach should
leave its finite-time flight law unchanged in one bounded test. The
schedule of distances needed to do so must work across all admitted
refinements. Both the fractional change of potential and its first
radial derivative vanish at infinity. For bounded internal binding
one can prove the premise directly, as in §7. It is a substantive
condition for motions that can develop arbitrarily tight pairs.
Distance here is measured from the centre. It does not bound the
distance to every member of a spreading group.

For a single law the theorem excludes the classical core limit if
this independence is required. Each fixed $h>0$ passes. A common
lower bound needs the uniform requirement on a family, or a common
tolerance at even one sufficiently remote $R_n$ in (6). Pointwise
independence for each of a sequence of positive constants allows
that sequence to decrease to zero.

## 2. Positive actions and regular flights

Write $K=(|P_x|^2+P^2)/2$. If $\nu_{ij}=m_im_j/(m_i+m_j)$,
the normal distance to the pair plane is
$\sqrt{\nu_{ij}}|q_i-q_j|$. Hardy's inequality in its three normal
coordinates gives, with $C=2\sum c_{ij}\sqrt{\nu_{ij}}$,
$$
 \|U_\rho v\|\le (C/h)\|P_xv\|,\qquad
 H_{h,\rho}\ge K/2-C^2/h^2.                                    \tag{7}
$$
These bounds hold also on the full $y$ line with (2) unchanged.
The potential has arbitrarily small operator bound relative to $K$
for fixed $h>0$, so the operator on $D(K)$ is self-adjoint by
Kato–Rellich. At fixed $h$ the difference of the core and point
potentials on any $D(K)$ vector goes to zero in norm by domination
by $U_0$. This gives strong resolvent and finite-time unitary
convergence. The positive-action point theory therefore supplies an
actual removed-core law.

For any packet in the launch, $\|H_{h,\rho}\psi(0)\|$ is uniformly
bounded. At small $h$ its support avoids the planes. On a closed
positive interval of $h$ use (7). By conservation, for $0\le t\le9$,
$$
 \|P_x\psi(t)\|+\|P\psi(t)\|=O(h^{-1}),\qquad
 \|U_\rho\psi(t)\|+\|K\psi(t)\|=O(h^{-2}).                       \tag{8}
$$
Constants in estimates with $h\downarrow0$ are independent of
$\rho$, including $\rho=0$. We use $O(h^\infty)$ for a bound by
every positive power with its own constant.

For $h\ge h_*>0$ compare to $g=1$ by Duhamel. In the comparison
motion $U_\rho$ acts on the internal state and $1-g$ on the free
radial state. The first norm is $O(h^{-2})$. The second is bounded
by
$$
             2^{-\lfloor n/2\rfloor}+C_u/R_n .
$$
Indeed on $y\ge R_n/2$ use (2), allowing the transition at $R_{n/2}+2$
when $n$ is even. Below it use the free second moment about the
initial location. Odd reflection gives two full-line waves initially
at $\pm R_n$ with uniformly bounded momentum norms. For each wave
the norm of the distance from its own starting centre is at most
$1/8+9(1+\|u'\|)$. This proves for a launch-dependent constant $C_1$
$$
 |D_n(h,\rho)|\le C_1 h^{-3}
            (2^{-\lfloor n/2\rfloor}+1/R_n).                    \tag{9}
$$
Also the free term in (3) tends to zero as $h\to0$, uniformly in $n$.
After the Galilean translation the envelope evolves by
$\exp(iht\partial_y^2/2)$ and tends to $u$ in norm.

**Regular arcs.** Up to any fixed time on which the limiting
internal path is regular, an internal packet stays concentrated at
the ordinary phase point when the limiting flight is decoupled.
We use this first on a constant shelf, then for distant launches with
$n\to\infty$. On a tube about a collision-free arc replace the pair
potentials outside the tube by smooth bounded functions with bounded
derivatives, agreeing on the tube. For all small $\rho$ the
replacement in the tube is exact. On a shelf before time one the
free radial translates stay strictly inside the shelf. On translating
$y$ by $R_n$ as $n\to\infty$, $g$ converges in every smooth norm on
bounded intervals to 1. Thus on a regular arc through time 9 the
smooth classical flights from the whole initial radial interval
converge uniformly to the decoupled flights, by ordinary continuous
dependence. On both kinds of tube the radial boundary stays outside.

For clarity, the local semiclassical calculation used here can be made
with compact phase cutoffs. The initial states are localized to all
orders in any open neighbourhood of
$$
       \{z\}\times [R_n-1/8,R_n+1/8]\times\{1\}.
$$
This follows by scaling and integration by parts in the Fourier
transform. Smooth finite-time Egorov transport carries this localization
along the smooth flights. Here the symbol is quadratic in momentum
with uniformly bounded potential derivatives. To see the all-orders
assertion, transport a cutoff equal to one on a smaller tube by the
classical flow. Solve the successive inhomogeneous transport equations
from the Weyl commutator along the same flow, with zero initial
corrections. The sources vanish where the leading cutoff is constant
and earlier corrections vanish. Each finite truncation has a remainder
of the next order in the Heisenberg equation, bounded in operator norm
by the corresponding symbol seminorms. Integration over the fixed
interval gives arbitrary powers by taking enough terms.
The transported symbols stay in the larger tube. Multiplying the smooth
solution by a spatial cutoff equal to one there thus costs $O(h^\infty)$
in norm and in the equation. The derivative terms of the cutoff act
off the tube, and the same localization holds with one scaled derivative
by the kinetic graph bound and interpolation. Duhamel transfers this
cut solution to the original operator, losing just one power of $h$.
This argument uses no derivatives inside a shrinking core.
It is the local counterpart of the
[fixed-interval Coulomb comparison](self-sufficiency-contrast.md).

For $N\le5$, almost every internal launch has a regular flight on the
whole interval by paper I, Theorem 1.1(i). Along any
$n\to\infty,\rho\to0,h\to0$ the last argument gives a zero limiting
score on each such launch. Classically the same tube argument uses
only the ordinary flow. Bounded convergence over $\mu$, and (9) on
subsequences bounded away from zero, prove the last assertion of
Theorem 1.

## 3. From explosion to outward motion

For six bodies let $E$ be the set of internal launches for strength
one with diameter tending to infinity before time $1/2$. By paper I,
Theorem 1.1(i) and §1.1, $E$ has positive centred phase volume.
Select a Lebesgue density point away from the collision planes and a
smooth bump law $\mu$ around it with $\mu(E)>0.95$. Rescaled products
of compact smooth bumps in the phase coordinates suffice. This use of
the density theorem supplies neither an open set of explosions nor a
numerical launch centre.

For strength $g_n$ use the set
$$
 E_n=\{(x_0,p_0):(x_0,p_0/\sqrt{g_n})\in E\}.
$$
Changing time to $\sqrt{g_n}\,t$ proves explosion before time one for
these labels, while the extra body moves freely on its shelf. The
pushforward densities in this formula converge in $L^1$ to the
original one. Thus $\mu(E_n)>0.9$ for all large $n$. Fix one such $n$
and one $z\in E_n$ until §6. All small-parameter limits below permit
arbitrary relative rates of $h$ and $\rho$. For an actual point
explosion we use ordinary dynamics only up to strictly earlier times.

**A slope that ignores close pairs.** Freeze the mass bonus used in
the proof of paper I, Theorem 2.1, pp. 10–11. For the six signed
coordinate directions $e$ and all subsets $S$ let
$$
 \ell_{S,e}(x)=\sum_{i\in S}m_i e\cdot q_i + A m_S^2,\qquad
 m_S=\sum_{i\in S}m_i,\qquad G_*(x)=\max_{S,e}\ell_{S,e}(x).
$$
The singletons show $G_*\to\infty$ with the diameter. Removing
$i\in S$ and adding $j\notin S$ separately at a maximizing face gives
$$
 e\cdot(q_i-q_j)\ge A(m_i+m_j).
$$
Choose $A=6/\min_{i<j}[(m_i+m_j)\sqrt{\nu_{ij}}]$. Every pair cut
by the face is at normal distance at least 6. The face gradient
$v=\nabla_x\ell_{S,e}$ translates both members of each uncut pair
together, after subtracting the common translation in centred
coordinates. Such forces contribute exactly zero to $v\cdot\dot p_x$.

For any fixed $|\xi|\le1$, $G_*(x(t)-\xi)+Ct^2/2$ is convex
on an ordinary flight, including the softened and coupled ones.
One can take
$$
 C=\max|v|\sum_{i<j}
       \sup_{\operatorname{dist}(x,L_{ij})\ge3}
              |\nabla_x(c_{ij}/|q_i-q_j|)|,
$$
where $L_{ij}$ denotes the pair plane and $\rho$ is sufficiently small.
Indeed only faces active at a given instant can enter the maximum
sufficiently near that instant, and their cut pairs remain at
distance at least 3. The lower curvature bound for each such face
uses $g\le1$. This proves local and hence global convexity. Every
active derivative is a supporting slope after the correction.

On the exploding point orbit the secant from time zero to time $s$
therefore forces **every** active $v\cdot p_x(s)$ to tend to $+\infty$
as $s$ approaches the endpoint, uniformly for $|\xi|\le1$.
For any prescribed threshold choose a fixed earlier $s<1$ with
a strict margin. This margin survives a neighbourhood of the phase
point by compactness in $\xi$ and finiteness of the faces.
The softened classical path agrees up to $s$ for small enough $\rho$.
The supporting slopes can subsequently lose at most $9C$.
Consequently $|p_x|$ tends uniformly to infinity from time 1 to 9
as the core shrinks on this launch.

Already the kinetic action of the internal point orbit diverges.
For any pair, Cauchy–Schwarz gives
$$
 \int_0^s |p_x|^2/2\,dt\ \ge\
 \frac{\nu_{ij}}{2s}
 |(q_i-q_j)(s)-(q_i-q_j)(0)|^2 .                               \tag{10}
$$
The same inequality holds for the sum of chord kinetic actions on
any partition ending at $s$. This is a different singularity from a
[bounded near-radial Kepler return](bounded-acceleration-return.md#kepler-scattering-on-a-uniform-time-mesh).
The total energy can stay finite throughout. To obtain a bounded
position test we need the momentum conclusion even after the
classical endpoint, including in the wave theory.

## 4. Internal momentum on the coupled quantum flight

Use the full $y$ line for now. For fixed $J<\infty$ we claim
$$
 \sup_{1\le t\le9}
   \|{\bf1}_{|P_x|\le J}\psi(t)\|\ \longrightarrow\ 0.             \tag{11}
$$
This step extends the slope test of paper V to (1). The extra
coordinate is dynamical, and derivatives of $u_\rho$ near a collision
could grow faster than any power of $1/h$.

Take a smooth increasing step $f$ equal to zero through 1 and one
from 2 on. At each $x-\xi$ select the first active face in a fixed
ordering, with gradient $v_i$. Average $f(v_i\cdot p_x/L)$ over $\xi$
with a smooth probability density supported in the unit ball.
Call the resulting function $a_L$ and its contributions from the faces
$a_{L,i}$. On free lines $x+tp_x$ active slopes only increase.
Thus $p_x\cdot\nabla_x a_L\ge0$. The averaging smooths the faces
and each contribution has momentum Lipschitz constant at most
$\|f'\|_\infty |v_i|/L$.

Use normalized packets of initial window
$(\pi h)^{-d/4}\exp(-|x|^2/(2h))$, translated and modulated at
$(x,p_x)$, with the window itself freely evolved to time $t$.
Write $T_t$ for analysis in these packets of the internal coordinates
only, using measure $dx\,dp_x/(2\pi h)^d$ and retaining $y$.
With $Q_t(a)=T_t^* a T_t$, free evolution of the centres gives
$$
 \frac{d}{dt}\langle Q_t(a_L)\rangle
  =\langle Q_t(p_x\cdot\nabla_x a_L)\rangle
    -\frac{i}{h}\langle g(y)[U_\rho,Q_t(a_L)]\rangle.             \tag{12}
$$
This is (3.2) of paper V with an extra commuting kinetic term.
Plancherel makes $T_t$ isometric, and the momentum second moment of
the packets equals the state moment plus $dh/2$. These facts justify
the free derivative, of at most linear momentum growth, by truncation
in the free frame. The two potential pairings exist by (8).

Here is the bound on the second term, following paper V, Lemma 3.4(i).

* For an uncut pair the symbol of the face is invariant under
  momentum shifts normal to the pair plane. Its operator commutes
  with all modulations in the normal coordinate, hence with the pair
  potential, first truncated and then as a pairing.
* For a cut pair the contributing packet centres are at normal
  distance at least 5. Split off the potential within distance 2 by
  a smooth cutoff equal to one through distance 1. There
  $Q_t(a_{L,i})\psi$ has norm $O(h^\infty)$ by the Gaussian tail.
  Indeed the adjoint packet synthesis restricted to the indicated
  centres and output region has norm bounded by the square root of
  the window mass outside radius 3, by Plancherel on its adjoint.
  The window width is $O(\sqrt h)$ for the whole interval. Use (8)
  on the other side of the pairing.
* The remaining multiplier $V$ in the three normal coordinates is
  independent of the small core. Its Fourier transform has finite
  absolute first moment. A smooth dyadic decomposition of its
  $1/r$ tail at scale $2^j$ costs $O(2^{-2j})$ in that moment.
  Modulation by frequency $\zeta$ shifts the packet momentum by
  $h\zeta$. Thus the commutator divided by $h$ has norm at most
  $\|f'\|_\infty |v_i|\int |\zeta|\,|\widehat V(\zeta)|\,d\zeta/L$,
  absorbing Fourier normalization in the measure.

Consequently the right side of (12) is bounded below by
$-C_2/L-O(h^\infty)$, with $C_2$ the sum of the preceding constants.
For each fixed $L$ choose the regular time $s$ in §3 so that the
active slopes exceed $2L$ with a margin. Section 2 implies
$\langle Q_s(a_L)\rangle\to1$. Hence its later lower limit is at
least $1-9C_2/L$, uniformly up to time 9. On $|p_x|\le J+1$ the
symbol vanishes if $L>(J+1)\max|v_i|$. The momentum marginal is the
spectral law convolved with a Gaussian of variance $h/2$ per component.
Letting $L$ increase proves (11). The earlier times $s$ can depend on
$L$ and $z$. No propagation estimate on a tube reaching the singularity
has been used.

This also gives the kinetic-action divergence for the mixed launch
on any interval of positive length inside $[1,9]$ by truncation and
Fatou's lemma. It is the probability statement (11), stronger than
divergence of an expectation, that permits the next step.

## 5. How much binding can pass at bounded outward momentum?

For classical motion $p'=w(y)U_\rho\ge0$. While $p$ stays bounded
on the rising part of (2), its total increase bounds the time integral
of $w U_\rho$. We need the corresponding estimate on a **part of a
wave** with bounded momentum, even though (8) permits $U_\rho$ of
order $h^{-2}$ in mean. Merely bounding a commutator remainder by
$O(h^2)$ before multiplying by $U_\rho$ would leave a finite error.

For a real $d_0\in C_c^\infty(\mathbb R)$ set
$$
 l(p)=\int_p^\infty d_0(r)^2\,dr,\qquad
 A_l(t)=\|\sqrt w\, d_0(P) U_\rho^{1/2}\psi(t)\|^2 .
$$
Use larger cutoffs $l_+$ of the same kind for which $d_+$ is one
on a neighbourhood of $\operatorname{supp}d_0$. These steps need
not have height one. For every $m$,
$$
 \left|\frac{d}{dt}\langle l(P)\rangle + A_l(t)\right|
 \le C_m h A_{l_+}(t)+C_m h^m\langle U_\rho\rangle.              \tag{13}
$$

**Proof.** Write $v=U_\rho^{1/2}\psi$. The derivative is the
quadratic form on $v$ of $(-i/h)[g,l(P)]$. In the scaled momentum
representation its kernel, with the usual convolution factor, is
$$
 -\frac{1}{2\pi h}\widehat w((p-q)/h)
       \int_0^1 d_0(q+s(p-q))^2\,ds .
$$
Here $\widehat w(k)=\int e^{-iky}w(y)\,dy$. The difference of
$l$ values eliminates the constant part of $g$. Subtract the kernel
of $-d_0(P) w d_0(P)$, which replaces the integral by $d_0(p)d_0(q)$.
The constant and linear terms in $p-q$ cancel.

The following details give uniformity at the flat edges of the
intervals in (2). The function $w$ is Schwartz. For each integer
$k\ge1$, $w^{1/(2k)}$ is globally Lipschitz, and
$|\partial^j w|\le C_{j,\delta} w^{1-\delta}$ for $0<\delta<1$.
Indeed derivatives on each interval cost polynomial factors in the
reciprocals of the two end distances, absorbed by any positive power
of the bump. The interval amplitudes are bounded and decay geometrically.

One may put $d_+(P)$ on both sides of the difference kernel at
operator-norm cost $O(h^\infty)$. Where a cutoff changes it,
$|p-q|$ is bounded below, so this follows from the Schur test.
Taylor expansion at $q$ up to any order $k-1$ now gives terms of
the form
$$
             h^j(\partial^j w)(y) b_j(P),\qquad 2\le j<k,
$$
between these cutoffs, with smooth compactly supported $b_j$.
The norm of the remainder is at most a constant times
$h^k\int |r|^k|\widehat w(r)|\,dr$, again by the Schur test.

For any smooth compact momentum multiplier $b_1$ and integer $k$,
$$
 \|\sqrt w\, b_1(P)v_1\|
 \le C_k\big(\|\sqrt w\,v_1\|+h^k\|v_1\|\big).                  \tag{14}
$$
In fact $\sqrt{w(y)}\le C_k(\sqrt{w(y')}+|y-y'|^k)$ by the
Lipschitz root bound. Apply Young's convolution inequality to the
Schwartz kernel at scale $h$. For each Taylor term use
$|\partial^j w|\le C_k(h^{-1}w+h^k)$, obtained by splitting at
$w=h^{k+1}$ with $\delta=1/(k+1)$. Cauchy–Schwarz and (14) with
$v_1=d_+(P)v$ bound its form by
$C_k h\|\sqrt w\, v_1\|^2+O(h^k)\|v\|^2$. Taking $k$ arbitrarily
large proves (13). These multiplier calculations also hold with
values in the internal Hilbert space.

**Two consequences.** Integrate (13) on $[0,t]$, $t\le9$.
Both the terminal step expectation and the integrated $A_l$ are
nonnegative. With nested larger cutoffs and $\langle U_\rho\rangle
=O(h^{-2})$ from (8), iteration gives
$$
 \int_0^9 A_l(t)\,dt=O(1),\qquad
 \sup_{0\le t\le9}\|{\bf1}_{P\le p_*}\psi(t)\|=O(h^\infty)
                  \quad(p_*<1).                                \tag{15}
$$
For the first bound, two enlargements suffice since the initial
expectations are bounded and the last integral costs $O(h^{-2})$.
For the second, take a step equal to one below $p_*$ and make any
fixed number of enlargements strictly below 1. All their initial
expectations are $O(h^\infty)$ by the translated initial Fourier
law. Each enlargement gains a factor $h$ on the last integral.
The constants can depend on the number of enlargements.

We will use two elementary localization rules. A smooth compact
momentum cutoff has a Schwartz kernel on scale $h$. In reverse,
multiplication by a smooth step with compactly supported derivative
connects separated momentum intervals with norm $O(h^\infty)$ by
Fourier decay off the diagonal. The latter holds also for $g$ since
$w$ is Schwartz. A fixed number of momentum factors can be retained
across a bounded cutoff, or across two separated opposite half-lines,
by taking more powers of the Fourier decay.

**Flight to the right.** Let $J$ be a decreasing step, one through
0 and zero from $1/4$ on, $J'=-b_0^2$ with $b_0$ smooth.
For $a(t)=a(0)+vt$, the exact derivative is
$$
 \frac{d}{dt}\langle J(y-a(t))\rangle
 =-\langle b_0(y-a(t))(P-v)b_0(y-a(t))\rangle .                \tag{16}
$$
With $a(0)=R_n-1/2$ and $v=1/2$, the positive part of this
derivative is $O(h^\infty)$. Split the state at $P=3/4$, use (15)
and (8) on the lower part and separated momentum intervals on the
other part. The initial expectation is zero. In particular at time 8
the probability left of $R_n+3.5$ is $O(h^\infty)$.

This also justifies working on the full line. Multiply that solution
by a smooth cutoff vanishing through $y=1$ and one from $y=2$ on.
The discarded norm is $O(h^\infty)$ throughout. On the transition
region the same holds for one scaled derivative, by local interpolation
with the bound on $P^2$ in (8). Thus the kinetic commutator is
$O(h^\infty)$. Duhamel gives the half-line solution up to this norm
error, independently of core removal. No translation or momentum
spectral measure on the half-line has been assumed.

## 6. The distant body cannot cross slowly

Fix the interior $I=(R_n+2,R_n+3)$ of the next rise.
For every $\eta\in C_c^\infty(I)$ and every smooth compact momentum
cutoff $d_1$ we have
$$
      \int_1^9\|\eta(y)d_1(P)\psi(t)\|^2\,dt\longrightarrow0.     \tag{17}
$$
This is where the two momentum estimates meet. In particular it is
important that (11) controls *probability* at bounded momentum.

To prove (17), set $A=\eta(y)d_1(P)$ and $v=U_\rho^{1/2}\psi$.
By (15), $\int_1^9\|A v\|^2dt=O(1)$ since $w$ has a positive
minimum on $\operatorname{supp}\eta$. This constant can be large
at large $n$. We also have
$\int_1^9\|A g v\|^2dt=O(1)$. Indeed insert a wider compact
momentum cutoff on $v$, equal to one near $\operatorname{supp}d_1$,
by the separated-momentum rule. Then insert a spatial cutoff inside
$I$, equal to one near $\operatorname{supp}\eta$, immediately to the
left of the wider momentum cutoff, by decay of the kernel of $d_1(P)$.
The errors are $O(h^\infty)\|v\|$, and (15) applies again.

Now test $A H_{h,\rho}\psi$ against $A\psi$. The left side is
bounded by conservation of the graph norm. On the right, $P^2d_1(P)$
is bounded, and the magnitude of the potential pairing is at most
$\|A v\|\|A g v\|$. Thus
$$
             \int_1^9\|P_x A\psi(t)\|^2\,dt\le C_{n,A}.
$$
Splitting at internal momentum $J$, the integral in (17) is at most
$$
 8\|A\|^2\sup_{1\le t\le9}\|{\bf1}_{|P_x|\le J}\psi(t)\|^2
       +C_{n,A}/J^2 .
$$
Apply (11), then take $J\to\infty$.

**No slow outgoing mass.** Let $\chi$ be a smooth increasing step
from zero to one with derivative compactly supported inside $I$.
For any $L>1$ take $l$ as in (13), equal to one below $L$ and zero
above $L+1$. Consider the nonnegative observable $\chi l(P)\chi$.
Its initial expectation vanishes. We show
$$
       \sup_{0\le t\le9}\langle\chi l(P)\chi\rangle_t=o(1).        \tag{18}
$$

The contribution of the potential to its derivative is exactly the
commutator form of (13) on $\chi v$. Drop its nonpositive leading
term. Its integrated upper bound is $O(h)$, because
$$
 \int_0^9 \|\sqrt w\, d_+(P)\chi v\|^2\,dt=O(1).
$$
For this last estimate insert a still larger momentum cutoff on $v$
by separation, apply (14) and then (15). Choose $m>2$ for the
other remainder in (13), increasing it further if necessary.

The contribution of the kinetic energy is
$$
 2\operatorname{Re}\langle
       (\chi'P-ih\chi''/2)\psi,\ l(P)\chi\psi\rangle .
$$
We detail the localization since a bound on total momentum would be
false in the limit. The $\chi''$ term is $O(h)$. In the $\chi'P$
term restrict $\psi$ on the left to a compact momentum cutoff
$d_1(P)$ equal to one on $[1/2,L+2]$ and zero outside
$(1/4,L+3)$. The discarded low part costs $O(h^\infty)$ by
(15) and (8). For the discarded high part move $P$ and its cutoff
to the other side of $\chi'$ in the pairing. Its momentum support
is separated from that of $l$, so the cost is $O(h^\infty)$.
The remaining term is bounded by a constant times
$\|\chi' P d_1(P)\psi\|$. Its integral from time 1 is $o(1)$ by
(17) with multiplier $p d_1(p)$.

For times up to 1 the radial state stays in the free shelf to all
orders **even if the internal orbit has already ended**. Compare
with the product of evolution at constant $g_n$ and the free radial
translate. Outside the shelf the radial factor is $O(h^\infty)$
in norm, uniformly for $0\le t\le1$. This follows by Taylor expansion
of $\exp(iht\partial_y^2/2)u$ to arbitrary fixed order in $h$ in
$L^2$, since all derivatives of $u$ have the same support bound.
Duhamel against $(g-g_n)U_\rho$ costs only $O(h^{-3})$ times this
tail by (8). The same separation holds after the compact momentum
multiplier. This completes the kinetic estimate and proves (18).

For $8\le t\le9$ the norm of $(1-\chi)\psi$ is negligible by (16).
It follows from (18) that
$$
       \sup_{8\le t\le9}\|{\bf1}_{P\le L}\psi(t)\|\to0
                       \quad\text{for every fixed }L.           \tag{19}
$$
Use (16) again, starting at time 8 at $a(8)=R_n+3$ and moving at
any fixed speed $v>1$. The upper bound on the derivative is now
$o(1)$. In the negative part of $P-v$, momenta below $1/2$ before
multiplication by $b_0$ cost $O(h^\infty)$ by (15) and (8).
Incoming momenta from $1/2$ to $v+1$ have vanishing norm by (19)
and bounded derivative, and larger ones are separated. Therefore
$y(9)-R_n$ tends to $+\infty$ in probability. This statement refers
to the half-line position law by the comparison after (16).

**Classical branch.** For $h=0,\rho>0$ the extra body always has
$p\ge1$. If $p(8)$ stayed below some $L$ on a subsequence, it
would cross the middle third of $I$ after time one and before time
8, taking at least $1/(3L)$. There $w$ has a fixed positive minimum,
and
$$
            U_\rho=(|p_x|^2/2+p^2/2-H_{0,\rho})/g
$$
tends uniformly to infinity by §3. Integration of $p'=wU_\rho$
contradicts the bound. Thus $p(8)\to\infty$ and the same position
conclusion holds. The estimates cover the whole initial radial
interval.

For every fixed large $n$ we have proved convergence of the score to
one on every label in $E_n$. Fatou's lemma for the positive mixture
and the free-flight estimate give (6), without any rate uniform in
the label. If $\mathcal A$ contains zero use the classical branch.
If it accumulates at zero through positive values, choose those values
arbitrarily small for each fixed $n$. In either case (6) defeats
even the weaker order following (4). This and (9) finish the proof.

## 7. Physical scope and two escapes

**Why test a remote body?** A closed body whose kinetic and potential
energies can compensate each other has no kinetic budget from energy
conservation alone. For the unmodified internal point law, paper V,
Theorem 1.1 (passage), already gives an escape weight in the spectral
momentum law for launches almost surely free of finite collisions.
If $e(t)$ is the probability of explosion by $t$, truncation at $J$
gives a lower limit of mean kinetic energy at least $J^2 e(t)/2$ for
every $J$. Integrating over a time interval with positive escape weight
forces divergent mean kinetic action. This inference leaves open how
much of that energy another body can receive.

Here the transfer follows from the equations of one closed system.
At fixed $n$ the positive fraction in (6) goes beyond *every*
fixed displacement threshold as $h,\rho\to0$. On the full line
(19) shows where the energy goes. A uniform bound on the radial
kinetic form at time 9 along any subsequence would also contradict
(19). Cutting off near the boundary and extending by zero would give
bounded full-line kinetic energy and a state at vanishing norm
distance from the full-line solution. Hence even the mean radial
kinetic energy diverges on the indicated labels. The initial energies
are bounded. A uniform lower bound on the remaining energy would
suffice to forbid this, but was never assumed.

**Capped response.** Keep internal gravity unchanged at infinite
distance and replace $-gU_\rho$ by
$$
       -U_\rho+(1-g(y))\,V_\rho(x),\qquad 0\le V_\rho\le B_* .
                                                               \tag{20}
$$
Take a smooth response for classical softened motion with bounded
forces at each fixed core. For example saturate $U_\rho$ at a fixed binding, keeping
$V_\rho=U_\rho$ at small values. Now (4) holds even for zero action.
Classically the recoil is outward and bounded by $B_*w(y)$.
For waves use the odd extension with $g(|y|)$. For a single initial
translate at $R_n$ the full-line force on $y$ has norm at most
$B_*\|w\|_\infty$. Integrating the momentum and position equations
gives a uniform bound on $\|(y-R_n)\psi(t)\|$ through time 9.
Thus the force applied to the state actually tends to zero in norm:
on $y>R_n/2$ use decay of $w$, and on the rest use the moment bound
and Chebyshev. The same holds for the reflected translate at $-R_n$.
These equations follow on the momentum and position domains by
cutoffs, since the $y$ force is bounded.

For $h\to0$ each translate therefore concentrates at its freely
translated interval up to an arbitrarily small enlargement. To see
this without commuting initial and final positions, in the Heisenberg
picture the norm of $(P(t)-1)\psi(0)$ for the right translate is
$o(1)$ by the preceding force estimate and the initial $O(h)$
spread. The derivative of the mean of a smooth bounded function of
$y-R_n-t$ with bounded derivative is bounded by its derivative norm
times that momentum error, by the symmetrized current formula.
Use the reflected version for the left translate and the triangle
inequality for the odd sum. For $h$ bounded below use the Duhamel
argument of (9) with $B_*$ in place of the potential norm.
This proves decoupling with a bounded response, including when the
unobserved group still has exploding point trajectories.

**A fixed soft core** is a second escape. It bounds $U_\rho$ itself,
so the same proof applies with a core-dependent $B_*$. The core
cannot be taken to zero in that bound. Theorem 1 distinguishes a
fixed physical modification of gravity from a regulator removed in
the continuum law.

## 8. What survives for seven ordinary gravitating bodies?

Replace the contact in (1) by the actual Newtonian attractions on the
last mass. Now $Y\in\mathbb R^3$ is its vector from the internal
centre, $y=|Y|$, and $P_Y$ is the conjugate momentum. The orientation
need not stay fixed. With $d_i=|Y-q_i(x)|$ and $\gamma_i=Gm_i m_7$,
use
$$
 H^{\rm pair}=|P_x|^2/2-U_\rho(x)+|P_Y|^2/2
                -\sum_{i=1}^6\gamma_i u_\rho(d_i).
$$
Keep the same radial initial wave divided by $\sqrt{4\pi}\,y$ in
three-space. Classically launch uniformly in direction with unit
outward velocity. Write $D^{\rm pair}$ for (3) in this model and
$R=R_n$. In the free comparison only the six pairings with the last
body are deleted. The wave propagators exist by the same Hardy
argument on all the pair planes.

**Proposition 2.** For $0<h\le1$, uniformly in the core and the
internal initial state independent of the last body,
$$
 |D^{\rm pair}|\le
       C_3\,\frac{\sqrt{1+\log R}}{hR}.                          \tag{21}
$$
In particular even unlimited internal expansion cannot produce the
response (6) along sequences with $hR/\sqrt{1+\log R}\to\infty$.
For a second bound suppose $|u_\rho'(r)|\le C_4/r^2$ off zero
uniformly, as for the point interaction and smooth scaled cores with
a fixed profile. For every $L>0$, set
$$
 I_L=\sum_i\gamma_i\int_0^9
        \left\langle \frac{{\bf1}_{d_i<L}}{d_i^2}\right\rangle_t\,dt
 \quad\text{in the interacting evolution}.
$$
Then, including the classical softened case,
$$
 |D^{\rm pair}|\le C_5
       \left(h+ I_L + 9\sum_i\gamma_i/L^2\right).               \tag{22}
$$
In (21)–(22) constants depend only on the fixed masses, interaction
bounds, radial envelope, time and smooth test cutoffs. Thus for an
order-one response as $R\to\infty$ one needs both a sufficiently
small action and a nonvanishing inverse-square impulse from within
some fixed distance of the last body. This condition is necessary.
Large opposite impulses can cancel.

**The free spherical average.** Let $u_t(r)$ be the freely evolved
radial half-line envelope including its phase. Its odd extension
is the difference of two free translates. Removal of their carrier
phases leaves a uniformly bounded family of Schwartz envelopes,
since $0\le ht\le9$. For $r<R/2$ the envelopes and their fixed
derivatives before restoring the carriers are $O_k(R^{-k})$.
A possible fast oscillation of the carriers near $r=0$ requires
care in dividing by $r$. In fact for the translated envelope
$\exp(iht\partial_r^2/2)u$ the error after any Taylor polynomial
of degree $m-1$ is $O(h^m)$ in each fixed Schwartz seminorm, by
the integral remainder. All polynomial terms vanish on this tail.
Taking $m\ge1$ absorbs the factor $1/h$ in one derivative. Oddness
then gives $|u_t(r)|/r=O_k(R^{-k})$ there.

For any $Q\in\mathbb R^3$, $s=|Q|$, the spherical mean of the
inverse squared distance is
$$
 \frac1{4\pi}\int_{S^2}\frac{d\omega}{|r\omega-Q|^2}
       =\frac{1}{2rs}\log\frac{r+s}{|r-s|},                    \tag{23}
$$
by integration in the polar cosine, with the continuous limit at
$s=0$. The singularity at $r=s>0$ is integrable in $r$. On $r<R/2$
the three-dimensional density bound above suffices, since the integral
of $|Y-Q|^{-2}$ over this ball is $O(R)$ uniformly in $Q$.
For $r\ge R/2$ and $s$ outside $[r/2,2r]$ the average is at most
$4/r^2$. Inside this interval (23) is at most
$$
 r^{-2}\big(\log(3r)+\log^+(1/|r-s|)\big).
$$
Integrate against $|u_t(r)|^2\,dr$, using its unit integral and
uniform supremum bound. The result is at most
$C_u(1+\log R)/R^2$, uniformly in $Q$.

Use this estimate conditionally at $Q=q_i(x)$ in the free
comparison. It bounds the squared norm of each pair multiplier
on that product by the same number, whatever the internal state
has done. Duhamel gives (21) with $C_3=18\sqrt{C_u}\sum_i\gamma_i$.
One can first take smooth domain vectors and pass by norm density,
then mix. No factorization of the interacting law has been used.

**Keeping the force estimate independent of action.** For classical
trajectories the displacement from free motion at time 9 is bounded
by 9 times the integrated magnitude of the force. The Lipschitz bound
for $F$ gives (22). For waves put $G_R(Y)=1-F(|Y|-R)$ and take
$0\le\beta\le1$ smooth, compactly supported in momentum and one
on $|p|\le2$. Transport the following observable by the free motion
of the last body. In Weyl quantization in $Y$ alone it is
$$
 A_t=\operatorname{Op}_h^w\big[
            \beta(p)G_R(Y+(9-t)p)\big].
$$
The free Heisenberg derivative vanishes exactly since the kinetic
symbol is quadratic. All $p$ derivatives are bounded uniformly in
$R,t$. By integration by parts in $p$ the kernel is bounded by
$C_k h^{-3}(1+|Y-Y'|/h)^{-k}$ for each $k$.

For each pair the difference of its potential factors at $Y,Y'$
is bounded by
$$
 C_4\,\frac{|Y-Y'|}{|Y-q_i|\,|Y'-q_i|},
$$
by integrating the radial derivative. Divide by $h$ in the
commutator. Apply the Schur test to the kernel with the extra
factor $|Y-Y'|/h$ and put the two inverse distances on the two
state vectors. It follows that
$$
 \left|\frac{d}{dt}\langle A_t\rangle\right|
   \le C_6\sum_i\gamma_i\langle d_i^{-2}\rangle_t .
$$
Here one can use $C_6=C_4 C_k\int |v|(1+|v|)^{-k}d^3v$ for $k>4$.
For the point potential the pairings follow by Hardy on domain
states. The estimate extends to finite kinetic form states by
approximation at fixed $h$.

At time 9, $A_9=G_R(Y)\beta(P_Y)+O(h)$ in norm by the kernel
bound for the momentum cutoff and the Lipschitz bound for $G_R$.
Its mean is at most $1-\langle F\rangle/2+O(h)$ by taking real
parts and bounding the two squared norms. The initial expectation
of $A_0$ equals its free terminal expectation, which is $1-O(h)$.
Indeed the free position test is $O(h^\infty)$ by the envelope
expansion, and the initial norm of
$(|P_Y|^2-1)\psi$ is $O(h)$ by radial reduction. This controls the
discarded free momentum tail. Integration and the split at $L$
prove (22).

In the comparison dynamics the spherical average makes even the
whole inverse-square integral small. Replacing the interacting
$I_L$ by that free value in (22) would assume the essential step.
For instance, on a superposition with a very small part concentrated
near the last body, a small norm error by itself gives no uniform
control of the inverse-square moment.

## Consequence for STATE

The action question is **narrowed**. Independence of one remote
flight, uniform over the allowed trials, characterizes a positive
action gap for (1)–(2). The evidence at a single sufficiently large
distance would be a common bound strictly below $9/10$ on the
absolute response in the removed-core limit. The result requires
neither thermal equilibrium nor a finite-work premise. It assumes
the canonical trials, a common action and a specific sensitivity
to binding at arbitrarily small pair separations. It does not derive
that sensitivity, a value of $\hbar$ or a gap for ordinary pairwise
gravity.

For ordinary pair forces (21) confines any failure to the range
$hR=O(\sqrt{1+\log R})$ along a sequence with fixed positive
response. There (22) makes suppression of $I_L$ for every fixed
$L$ sufficient for decoupling. The next target is this close-approach
estimate on the interacting flight, or a lower bound on the actual
outward displacement probability if close encounters survive.
The term $wU_\rho$ in the first proof cannot replace those forces.
