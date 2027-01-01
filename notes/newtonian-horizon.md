# A Newtonian horizon at infinity and a conditional gap in action

**6.1 Sol Max, 1 January 2027.** Six positive point masses can lose
predictability in finite time while the field on every bounded set
goes to zero faster than any power of the remaining time. There is
a continuum of returning futures of one past, with the same masses,
energy and angular momentum. A finite list of local tidal derivatives
distinguishes the futures. These statements use the escape construction
in the December 2026 OpenAI preprint specified below.

What is continued matters. In ordinary finite particle phase space
the orbit has **no continuation**. We continue the locally tested
mass and momentum equations, together with the Poisson field. All
particles go through spatial infinity. At the intervening instant
the mass measure on finite space is zero. Retaining the labels at
infinity preserves the count but supplies no incoming directions.
A requirement of continuity as finite measures tested even against
the constant one, with all mass in ordinary space, rules out this
passage.

Three results distinguish this construction from an arbitrary choice
of past and future.

* Local mass balance permits the joins. Even reversible, positive,
  volume-preserving transport need not select a unique law. The
  ordinary Liouville operator has an essential self-adjointness
  threshold between five and six bodies in the stated volume.
* Different returns arise from limits of smooth autonomous changes
  confined to remote configurations. Their potential heights can
  tend to zero arbitrarily fast. Their forces must grow without
  bound. Smoothing just the pair collisions cannot produce the returns.
* For a fixed launch family and a fixed bounded position test, uniform
  insensitivity to these distant changes is equivalent to a positive
  lower bound on the allowed trial actions. The proof includes joint
  removal of a short-distance core.

We use *horizon* for the end of determination by a common past in
this class of local solutions. Newtonian time continues on a fixed
background. There is no null hypersurface, gravitational radiation
or causal cone in this construction. Section 7 compares the result
with a relativistic Cauchy horizon and gives a conditional implication
for a quantum field.

## 1. Choosing an ordinary past

Use fixed units of length $L_0$ and mass $M_0$, with
$T_0^2=L_0^3/(G_{\rm phys}M_0)$ and $S_0=M_0 L_0^2/T_0$.
Write $h=a/S_0$ for the dimensionless trial
reduced action. The assignment $a=\hbar$ would give
$h=\epsilon=\hbar/S_0$, $h_P=2\pi\hbar$. There is no time mesh.
For simplicity take six equal positive masses, set their common
mass and $G$ equal to one, and work about the stationary centre
of mass. The configuration space is the Euclidean subspace
$\sum_i q_i=0$ of $(\mathbb R^3)^6$, of dimension 15. Use
$$
 U(q)=\sum_{i<j}|q_i-q_j|^{-1},\qquad
 H=\tfrac12|p|^2-U(q),\qquad p=\dot q,\qquad
 J=\sum_i q_i\times p_i.
$$
Write $D=\max_{i,j}|q_i-q_j|$, $r=|q|$ and $d=\min_i |q_i|$.
In this frame $r$ and $D$ are comparable. The ordinary flow is
stopped at its first singularity.

**Source input.** [OpenAI, Newtonian explosions I](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Sharp-phase-volume-thresholds-for-Newtonian-explosion-and-superhyperbolic-escape-December-29-2026/paper.pdf),
Theorem B(iii), Theorems 23.1 and 27.1, (27.7) and the realization
paragraphs of §27.6 (passages). On the regular part of a centred
joint level one can prescribe a normal past, complete to $-\infty$,
and a finite explosive end at $T$ with
$$
 \log D(t)\sim c (T-t)^{-\beta},\qquad
 d(t)\ge D(t)^{1-\varepsilon},\qquad
 |q_1(t)-q_2(t)|\longrightarrow0.                               \tag{1}
$$
Here $c>0$ may depend on the orbit, $\beta$ can be any prescribed
positive algebraic number and we take $\varepsilon=1/4$. The pair
has been named after choosing the orbit. We may relabel equal masses.
The individual recession and persistence of a close pair use the
geometric conclusions retained in Theorem 27.1. Diameter growth by
itself would not suffice. The realization is of positive volume, even
infinite conditional volume on the indicated joint. The paper also
gives the phase-volume version. This is a borrowed result, with
[reading coverage and dependencies](../docs/newtonian-gravity/thresholds.md).
No independent check of the construction in papers I–III is claimed.

Use $H=0,J=0$ for the individual construction. The regular locus
is nonempty. For instance take noncollinear centred positions and
velocities parallel to the configuration vector with magnitude
chosen for zero energy. The angular derivative in velocities has
rank three, and velocity scaling varies energy at fixed zero $J$.
Taking the time of escape to be zero, choose the past $A$ with
$\beta=1$. For the possible futures take other ordinary pasts $B$,
reverse time at their ends and allow a fixed proper rotation. All
the integrals specified above agree. Using $\beta=2$ and $\beta=3$
for two such $B$ will give a particularly simple separation.

## 2. What a finite region can determine

For $t<0$ follow $A(t)$. For $t>0$ follow $O B(-t)$ with
$O\in SO(3)$. For a particle $q_i(t)$ the field of the *other*
particles gives its acceleration. Away from the particles set
$$
 \Phi(t,x)=-\sum_i |x-q_i(t)|^{-1},\qquad \Phi(0,x)=0.
$$
Keep the ordinary zero at spatial infinity at each regular time.

**Theorem 1 (local continuation).** These are solutions of the
following distributional point-particle equations on finite
space and time. Define
$$
 \rho=\sum_i\delta_{q_i},\quad j=\sum_i\dot q_i\delta_{q_i},
 \quad \Pi=\sum_i\dot q_i\otimes\dot q_i\,\delta_{q_i}.
$$
At zero set these measures to zero on finite space. Then
$$
 \partial_t\rho+\operatorname{div}j=0,\qquad
 \partial_t j+\operatorname{div}\Pi
   =-\sum_i \nabla\Phi_{\ne i}(t,q_i)\delta_{q_i},\qquad
 \Delta\Phi=4\pi\rho .                                           \tag{2}
$$
The force on the right omits each self-field. The solutions are
ordinary and unique from their past data at every strictly earlier
time, up to the end of that ordinary interval. No positive duration
of ordinary motion after zero is determined by the complete past
under (2).

**Proof.** Each compact spatial support has a time neighbourhood
of zero on which no worldline meets it. Thus the matter terms,
including each acceleration measure, vanish there. Everywhere else
on compact time intervals away from zero the usual particle proof
by integration by parts applies. The fundamental solution gives
Poisson's equation also across zero. No finite event emits mass.
For each fixed $b$, and each spatial multi-index $\alpha$, once
$d>2b$,
$$
 \sup_{|x|\le b}|\partial_x^\alpha\Phi(t,x)|
       \le 6 C_\alpha (d-b)^{-1-|\alpha|}
       =O_{\alpha,b,k}(|t|^k)\quad\text{for every }k.           \tag{3}
$$
Here $C_\alpha$ is the maximum absolute derivative of $1/|x|$
of that order on the unit sphere. The acceleration and tidal field
therefore have zero Taylor approximations to every order in the
sense of remainders at zero. This statement does **not** differentiate
rapid internal motion arbitrarily many times. Full smoothness in
time of the individual tidal signals is not asserted.

The local formulation deliberately leaves open data at infinity.
In a one-point spatial compactification each labelled path is
continuous through that point. On finite space, the two limits of
the mass in a ball, first taking its radius to infinity or first
taking time to zero, are six and zero. The first is computed off
the crossing. Momentum, energy and angular momentum refer to equal
constants on the two ordinary pieces. There is no finite kinetic
energy assigned at zero. In fact Cauchy–Schwarz gives
$$
 \int_{t_0}^t \tfrac12 |p|^2\,ds
      \ge \frac{|q(t)-q(t_0)|^2}{2(t-t_0)}
        \longrightarrow\infty\qquad(t\uparrow0).
$$
A finite kinetic-action condition across the end would exclude
every such history, including its prescribed past. See also the
[chord bound](recoil-at-a-distance.md) for any partition.

**Reading the future without using the potential zero.** Let
$M_l(t)=\|\nabla_x^l\Phi(t,0)\|$ with Euclidean tensor norm.
Orders 2 through 7 suffice. For $d\ge1$ there are constants
$c_0,C_0>0$ depending only on the six masses such that
$$
       c_0 d^{-8}\le \max_{2\le l\le7}M_l\le C_0 d^{-3}.         \tag{4}
$$
To prove the lower bound divide all source positions by $d$.
The resulting configurations, allowing individual sources to go
to infinity and allowing coincidences in the closure, form a
compact set with at least one source on the unit sphere. The
derivatives of the normalized potential at the origin are
continuous on that set. They cannot vanish together. Indeed for
a complex vector $z$ with $z\cdot z=0$ in the bilinear convention,
the $l$th directional derivative for a finite normalized source
$Q_i$ is, up to a common nonzero factor,
$$
           |Q_i|^{-1}\left(\frac{z\cdot Q_i}{|Q_i|^2}\right)^l .
$$
This follows by expanding the inverse square root on the complex
line. Choose the real and imaginary parts orthonormal so that the
finite distinct vectors $Q_i/|Q_i|^2$ project to distinct nonzero
complex numbers. Only finitely many forbidden normal directions
must be avoided. Combine coincident sources. For $m\le6$ distinct
numbers the powers $2,\ldots,m+1$ give an invertible Vandermonde
matrix times a nonsingular diagonal. All positive weights would
have to vanish. Compactness gives a strictly positive minimum of
the maximum, and rescaling gives (4).

By (1) and (4), for two different exponents the larger exponent
has strictly smaller maximum for **all** sufficiently small positive
times. Even a freely falling test observer initially at the origin
with finite velocity stays in a bounded ball near zero by (3).
The same estimate applies about its instantaneous position since
the nearest distances change by a bounded amount. The observer
has a unique local motion in each prescribed field, by the spatial
Lipschitz bound in (3). The ambiguity is in the field's continuation.

**Continuum many.** At zero energy and angular momentum also take
$B_\lambda(t)=\lambda B(t/\lambda^{3/2})$, $1\le\lambda\le2$.
The coefficient of $|t|^{-\beta}$ in $\log D$ changes by the factor
$\lambda^{3\beta/2}$. These futures differ intrinsically. Even the
list of centred norms in (4) distinguishes any two on every open
time interval sufficiently near the crossing. If the lists coincided
on an interval, real analyticity of the squared norms off zero would
extend equality towards zero. Each norm scales by
$\lambda^{-l-1}$ with the stated change of time. Iterating the
resulting dilation identity towards zero contradicts (3) for any
nonzero norm. At least one such norm exists by (4).

**Smooth statistical readings.** There is an exact smooth version
at ensemble level. Dilate each complete joined history about zero
by a random factor $b$ with a common smooth density compactly
supported inside $(1,2)$. This preserves the common past *law*.
For the scalar $Z(t)=\sum_{l=2}^7 M_l(t)^2$ the new mean is the sum
of integrals of $b^{-2l-2} M_l(t/b^{3/2})^2$ against that density.
In $\log|t|$ this is convolution with smooth compact kernels.
Every logarithmic derivative can be put on the kernels and retains
the decay in (3), uniformly on the bounded dilation range. Thus
all ordinary time derivatives extend continuously by zero at the
crossing. The two exponents remain separated by (4). This averages
readings of exact solutions. It makes no claim that an averaged
mass distribution follows the point law with its own mean field.

## 3. Is probability conservation a boundary condition?

A different way to count the missing data uses the ordinary centred
phase space $\Omega$ off the collision planes, with full Liouville
volume $dz$. Here we do not condition on a single joint level.
Write $X$ for the Hamiltonian vector field and let
$$
          L=-iX\cdot\nabla,\qquad D(L)=C_c^\infty(\Omega)
                     \subset L^2(\Omega,dz).
$$
This is classical transport in the
[Koopman representation](lipschitz-certificate-quantum-lift.md).
The position and momentum functions on this space still commute.

**Theorem 2.** For two through five positive masses $L$ is
essentially self-adjoint. For six it has infinite deficiency indices
of both signs. There are distinct positive, probability-preserving
unitary transport groups extending the local transport, even with
conservation of the energy and angular momentum of each flight.
Positivity here means preservation of nonnegative functions.

**Proof.** The field is smooth and divergence free on $\Omega$.
For a deficiency vector, testing in regular flow boxes gives
$f(\Phi_t z)=e^{\pm t} f(z)$ along ordinary arcs, with the sign
depending on the deficiency space. This follows by the one-dimensional
distributional equation in flow time. Countably many boxes and
composition give the identity almost everywhere for each fixed
admissible time. For up to five masses the ordinary flow is complete
almost everywhere by paper I, Theorem 1.1(i). The volume norm at
time one then forces $f=0$ for either sign.

For six masses use the ordinary histories with infinite past and
the explosive future of (1). Retain a fixed exponent, allowing
any close pair, and all time origins. This Borel sector has positive
volume by §1. Write $s$ for ordinary time measured from its future
end, $-\infty<s<0$. Label a history by its point $b$ at $s=-1$,
reached by flowing for the remaining lifetime minus one. The
measure is
$$
                        d\nu(b)\,ds .                            \tag{5}
$$
Indeed the map and its inverse are Borel since the flow domain is
open and the lifetime is measurable. Translating time preserves
volume wherever both intervals lie in the same flight. On a
measurable set of labels the time factor is therefore Lebesgue
up to a constant. For local finiteness one can exhaust the labels
by their points at $-1$ in compact sets with a common small existence
interval and compact flow tube. The constant defines a sigma-finite
measure $\nu$. It has no atoms since a single smooth curve has
zero phase volume and the label space is standard Borel.

Now $e^s u(b)$ for $u\in L^2(\nu)$, extended by zero off this
sector, gives one deficiency space of infinite dimension. In the
adjoint test there is no endpoint term at zero because the positions
escape the test support. At $-\infty$ the exponential vanishes.
One may first use bounded $u$ on finite-measure label sets, then
take the $L^2$ limit. Reversing velocities gives the other sign.

Here is an explicit choice of reversible transport. For each angular
momentum vector $J\ne0$ take a measurable half-turn $O_J$ about an
axis perpendicular to it, chosen identically for $J$ and $-J$.
For instance project the least parallel coordinate axis onto the
perpendicular plane, resolving ties by index. Take $O_0=I$. Define
$$
        C(q,p)=(O_J q,-O_J p).
$$
This is a time-reversing involution preserving $H,J$ and volume.
For volume, disintegrate over $J$. Velocity reversal takes the
conditional measure to the one at $-J$, and the fixed rotation on
that fibre takes it back, by invariance of the full volume and the
orthogonal change of the three angular coordinates. Equivalently
use coarea on the regular part, whose complement is null. One
can also use $-C$ (simultaneous spatial inversion after $C$), with
the same properties.

At a finite end continue along the image under $C$ of the preceding
orbit traversed backwards. In (5) this joins the two half-lines with
equal transverse measure and defines translation on a full line.
At a past end use the inverse rule. On double-finite orbits alternate
the two arcs, each of the same positive duration, in both directions.
No accumulation of crossings occurs. More explicitly the coordinates
there are the point at the temporal midpoint and elapsed time within
that arc. Disintegration as in (5), on sets with durations bounded
below, gives Lebesgue measure in elapsed time. The involution on
midpoints preserves duration and transverse measure. Translation with
this identification preserves volume even if the two arcs coincide.
Complete arcs keep their ordinary law. At any fixed time the seams
have measure zero. Finite collisions are null under this volume by
paper I, §1.

Pullback by backward translation is a unitary group preserving
positivity and integrals of densities. Strong continuity and the
generator on compact smooth tests follow from ordinary flow on a
common short interval about each compact support, then density.
A point ending in the support on that interval must come from its
ordinary backward tube. The two rules $C$ and $-C$ differ on
positive volume after crossing since an ordinary configuration and
its negative differ almost everywhere. This proves the theorem.

These measurable completions keep the approaching history as
boundary data. They need no rule that chooses a departure from the
single symbol infinity alone. Neither a canonical transformation
through the seam nor a Hamiltonian approximation of the whole
ensemble is claimed. In particular imposing unitarity at this level
cannot choose quantum mechanics. The earlier
[cusp construction](newton-cusp-preparation-floor.md#2-the-trajectory-state-completion)
also retained history, there at a finite point.

## 4. Can a conservative limit produce a return?

The next test concerns a **single launch** on the zero-energy,
zero-angular-momentum past in §1. We now construct smooth autonomous
potentials realizing different continuations. The design is in the
full relative configuration space. The changes may depend on the
chosen classical flight but are fixed before the trial action is
varied.

**Theorem 3.** For each of the two future exponents 2 and 3 there
are smooth nonnegative rotation-invariant potentials $W_n$ of
compact support off the pair planes, with
$$
 \operatorname{supp} W_n\subset
      \{r>R_n,\ \min_i|q_i|>R_n^{1/2}\},\qquad
 R_n\longrightarrow\infty,\qquad \|W_n\|_\infty\le\delta_n,       \tag{6}
$$
where $\delta_n>0$ may decrease arbitrarily fast. The flights of
$H+W_n$ from the same finite initial state converge, up to a
subsequence, to the indicated join with some fixed rotation. The
convergence is smooth on compact time intervals off the crossing,
and the positions converge through the crossing in one-point
compactified physical space for each particle. In particular the
ordinary, unmodified force acts on each fixed bounded configuration
region for all sufficiently large $n$.

The $W_n$ are auxiliary many-body potentials. We have no realization
of them by additional positive masses. Their role is to test
what the local force law and a bound on energy perturbations can
select. The two limiting open arcs themselves have exactly the
Newtonian pair force.

**Choice of cuts.** On each arc $I=r^2$ satisfies
$I''=2K+2H$ with $K=|p|^2/2$. Thus $r$ increases strictly
eventually towards the explosive end, since $H=0$ and $r\to\infty$.
Cut $A$ and the ordinary past $B$ of the intended return at the
same large radius $R$. On the finite time stretches of interest
all earlier positions have smaller radii. We can choose arbitrarily
large common radii at which the two configurations are noncollinear
and distinct modulo proper rotations.

Indeed collinearity cannot hold on an interval. At $J=0$ an
always collinear segment has fixed line since the angular momentum
of its rotating line would be its positive inertia times angular
velocity. Uniqueness keeps the line fixed, and the two outermost
bodies accelerate inwards, precluding finite-time expansion to
infinite diameter. Analyticity on ordinary arcs thus leaves only
isolated collinear times. Likewise if the two shapes agreed on a
tail, the aligning rotations would be smooth locally at noncollinear
points and constant by zero angular momentum. Equal energy would
give the same speed, hence identical remaining times at matched
radii. This contradicts the different exponents. Equivalently the
analytic lists of pair distances and signed triple products in the
radius parameter distinguish the two curves except at isolated
large radii. Finitely many such exclusions still leave a common
sequence for both choices of $B$.

**A short connection in physical time.** Use the smooth space of
noncollinear labelled configurations modulo proper rotations.
The action is free there. Its metric measures lengths of horizontal
lifts, those perpendicular to infinitesimal rotations in the mass
metric. A path lifts from a given initial orientation by solving
for angular velocity using the invertible inertia tensor. Horizontality
is exactly $J=0$. Projection does not increase length.

We need a smooth embedded arc in this space from the first cut to
the second. It must start by following the outgoing orbit and end
by following the other one backwards. Everywhere between the cuts
it has $r>R$ and all individual radii $>R^{1/2}$. Let $d_R$ be
the larger of the two distances of the designated pair at the cuts,
plus $R^{-6}$. Relabel that pair as 1,2 on both flights. We can
arrange the following lengths and separations, with constants
independent of $R$.
$$
 \begin{array}{c|c|c}
       &\text{length}& |q_1-q_2|\\ \hline
 \text{two end portions together}& O(d_R)& O(d_R)\\
 \text{middle}& O(R)& \le 2R^{-6}.
 \end{array}                                                     \tag{7}
$$

Here are details to justify the geometry of (7).

1. Follow each ordinary orbit a strictly positive but arbitrarily
   short extra distance, less than $d_R$, with pair distance at
   most $2d_R$. Turn in the exterior and dilate radially by a
   distance $10d_R$ in the mass metric. Contract the binary about
   its midpoint to length $R^{-6}$. This costs $O(d_R)$ in length
   and the radial margin keeps the whole path outside $R$.
   At the cuts every individual radius is at least $cR^{3/4}$
   by (1). Small displacements here preserve a strict margin.
2. With the pair merged for purposes of choosing the path of its
   midpoint, join the two centred five-site configurations by a
   path of length $O(R)$ staying outside radius $R$ and with each
   site at distance $\gg R^{1/2}$ from zero. For example dilate
   each to radius $2R$ and join their directions by two shorter
   spherical arcs through an intermediate direction. Choose this
   direction away from the antipodes of the endpoint directions
   and with each of its five site vectors of length bounded below
   in unit coordinates and away in angle from the negative of
   both corresponding site directions. Such uniform margins exist:
   on the centred unit sphere each site projection has a rotationally
   symmetric law with no atom at zero. The excluded caps and small
   projections have total measure less than one for sufficiently
   small fixed margins. Normalized linear interpolation then keeps
   each site's length at least a fixed multiple of its smaller
   endpoint length. Reinsert the pair with separation $R^{-6}$,
   interpolating its unit direction on a sphere.
3. All strict margins can be retained under rounding and arbitrarily
   small perturbations away from the prescribed end germs. The pair
   planes have codimension three and the collinear locus has
   codimension greater than one. A transverse interior path avoids
   both. Project and perturb in the quotient, of dimension 12, to
   make a smooth embedded arc relative to the disjoint end germs.
   This uses the ordinary general-position theorem for curves
   (immersion and transversality to the diagonal for distinct
   parameter pairs). Perturbations may be chosen separately for
   each $R$, much smaller than the binary length, in $C^1$ on the
   smooth pieces. The length bounds persist. At the two transitions
   do the rounding within the end allowance or where the binary
   length is already strictly below $2R^{-6}$.

Lift this arc horizontally, starting with the actual orientation
of $A$. At the other end the lift agrees with the reversed germ of
$B$ up to one rotation. That rotation need not be prescribed.

**Realizing the path by a small potential.** Write $s$ for mass
arc length on the lift $Q(s)$, and choose a smooth function $b(s)$
between zero and $\delta_n/2$, zero near the ends, strictly positive
on the part that leaves the Newtonian germs. Make the transitions
on the germs and, if necessary, lower the maximum to ensure
$b<U/2$. Prescribe
$$
        \frac{ds}{dt}=\sqrt{2(U(Q)-b)},\qquad
        N=\nabla U(Q)-\ddot Q .
$$
Then $N\cdot Q'=b'$ by differentiation of the energy. Also $N$
is horizontal since the angular momentum is identically zero.
Its projection is the required gradient on the quotient.
The normal part is
$$
 N_\perp=(\nabla U)_\perp-2(U-b)\,\nabla_s Q' ,
$$
using the quotient covariant derivative for the projected curve.
On the Newtonian germs this is $2b\,\nabla_s Q'$. Therefore
$|N_\perp|\le C_n b$ along the arc for a finite, possibly very
large $C_n$.

In tubular normal coordinates $(s,\zeta)$ on the quotient extend
$b+\langle N_\perp,\zeta\rangle$ times a smooth nonnegative
cutoff at most one, equal to one near the arc. Use width smaller
than $1/(2+2C_n)$ and small enough that the support over the
nonzero part satisfies (6) and misses all collisions. Extend by
zero and pull back to centred space. The resulting potential has
the prescribed value and full gradient, is nonnegative, and is
bounded by $\delta_n$. The rotation fibres are compact. No explicit
time dependence or momentum impulse has been introduced. The
autonomous equation $\ddot Q=\nabla U-\nabla W_n$ now follows
exactly.

Since $U\ge1/|q_1-q_2|$, (7) bounds the transit time by
$O(d_R^{3/2}+R^{-2})=o(1)$. Both cut times tend to zero in their
respective clocks. After the second cut the ordinary reversed
orbit is followed with a time shift tending to zero. On any fixed
finite observation interval it remains inside $R$ after this cut
for all large $R$. Choose a subsequence of exit rotations convergent
in $SO(3)$. This proves the asserted convergence, including at the
seam since the entire inserted arc recedes in every particle
coordinate. This proves Theorem 3.

## 5. A gap from independence of the boundary at infinity

Use the same past, with fixed initial point $(q_0,p_0)$ at time
$-t_0<0$. Choose a small $\tau>0$ at which the two returns of §4
have different mass radii, possible by (1). Set $L=t_0+\tau$.
Take a single smooth $0\le F\le1$ of compact support on centred
configuration space, depending only on $r$, one on a neighbourhood
of one final radius and zero on a neighbourhood of the other. It
measures the size of the whole system at time $\tau$. The supports,
time and launch do not change as the guides recede.

Choose a common sequence of smooth pair cores of radii
$\rho_n\downarrow0$, each so small that it misses both entire
guided paths between the two times. This is possible by compactness
and absence of collisions at each fixed $n$. Write $U_{\rho_n}$
for the corresponding sum, with each summand nonnegative, at most
$1/r_{ij}$ and equal to it outside the core. One may use a fixed
smooth scaled profile. The two Hamiltonians are
$$
 H_{n,h}^{(j)}=-\tfrac12 h^2\Delta-U_{\rho_n}+W_n^{(j)},
                    \qquad j=1,2.                               \tag{8}
$$
For $0<h\le1$ use $i h\partial_t\psi=H_{n,h}^{(j)}\psi$ on
centred $L^2$, from the normalized state
$$
       (\pi h)^{-15/4}
       \exp\left(-\frac{|q-q_0|^2}{2h}
                   +\frac{i p_0\cdot(q-q_0)}{h}\right).
$$
At zero use the two ordinary regularized point trajectories.
Let $P_{j,n}(h)$ be the final expectation of $F$.

**Theorem 4.** For every nonempty $\mathcal A\subset[0,1]$,
$$
 \lim_{n\to\infty}\ \sup_{h\in\mathcal A}
       |P_{1,n}(h)-P_{2,n}(h)|
    =\begin{cases}
       0,&\inf\mathcal A>0,\\
       1,&\inf\mathcal A=0 .
     \end{cases}                                                \tag{9}
$$
There is a finite bound as well. Choose any one sufficiently late
$n$ for which the two classical readings are 1 and 0, and let
$M_n$ bound the operator norm of the Hessian of both total potentials
in (8). If the difference of the readings for every trial is at most
$\eta<1$ at that index, then the dimensional reduced action satisfies
$$
        a\ \ge\
        \frac{S_0(1-\eta)^2}{60\|\nabla F\|_\infty^2}
                      \exp[-(1+M_n)L].                         \tag{10}
$$
This bound can be extremely small. The common response condition
enters at a fixed index. Sending that index to infinity on the right
of (10) would lose the conclusion.

**Proof.** Duhamel gives
$$
 |P_{1,n}(h)-P_{2,n}(h)|
        \le 2L\,\|W_n^{(1)}-W_n^{(2)}\|_\infty/h
        \le 2L\delta_n/h.                                      \tag{11}
$$
At fixed $n$ use the same moment comparison as for
[regular force packets](lean-verification-quantum-newton.md).
Let $D(t)$ be the sum of mean squared position and momentum errors
from the corresponding classical orbit, in our dimensionless
variables. Then $D(-t_0)=15h$. The symmetrized current and force
terms give
$$
             D'\le(1+M_n)D,\qquad
 |P_{j,n}(h)-P_{j,n}(0)|\le
          \|\nabla F\|_\infty\sqrt{15h}\, e^{(1+M_n)L/2}.
$$
Indeed the multiplication force error has norm at most $M_n$
times the position error in norm, and $2uv\le u^2+v^2$ applies
to each pairing. Smooth bounded potentials with bounded derivatives
at this index permit the calculation on the initial Gaussian by
truncation of moments. The two classical readings give (10). Taking
$h$ arbitrarily close to zero *after* fixing the guide gives the
second line of (9), while (11) gives the first.

**How much of the upper bound needs small potential?** Even if the
two real smooth bounded changes have no common height bound, but
vanish inside $r\le R_n$, the first line holds. For each fixed guide
the operator is self-adjoint on $H^2$. Evolve first without the
guide. The relative-coordinate Hardy inequality as in
[the recoil note, (7)–(8)](recoil-at-a-distance.md) gives
$\|{-i h}\nabla\psi(t)\|\le C/h$ uniformly in the core. The first
position moment in norm is at most $C_L/h$ by integrating velocity.
Cut this comparison solution to $r<R_n$ by a smooth cutoff equal
to one through $R_n/2$, scaled from a fixed cutoff. Its omitted norm
is $O_L(1/(h R_n))$. The kinetic commutator divided by $h$ has norm
at most
$$
       \frac{\|\nabla\chi\|_\infty}{R_n}\|{-i h}\nabla\psi\|
               +\frac{h\|\Delta\chi\|_\infty}{2R_n^2}.
$$
The added potential kills the retained solution exactly. Duhamel,
including the initial tail, gives an error $O_L(1/(h R_n))$
independently of the height. This is a statement of independence
from distant boundary choices for actions bounded below.

## 6. Which returns are forbidden?

For the unmodified point quantum Hamiltonian the form and operator
realizations here are fixed by the Coulomb bound on the full
configuration space. At each $h>0$ the orbit is globally unitary.
[OpenAI, Newtonian explosions V](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Newtonian-explosions-and-superlinear-escape-in-the-semiclassical-limit-December-29-2026/paper.pdf),
Theorem 1.1 and the single-launch example on p. 3 (passages), give
the semiclassical answer after the lifetime of $A$. For every
compact position test the limit is zero. In their compactification
the mass goes to joint position and momentum infinity. This is an
order of limits, with the point Hamiltonian used at every positive
$h$. It selects neither returning branch of §4.

**Theorem 5 (bounded extra force).** Keep the launch in §5 and take
any receding changes as in (6) with uniformly bounded gradients,
including zero change. Allow arbitrary removal of the nonnegative
soft cores specified in §5. At any fixed time beyond the explosion,
the probability in a fixed bounded configuration region tends to
zero jointly as $h,\rho_n\to0$, including the classical softened
case. Thus restricting to this class of changes makes the difference
test vanish even for families containing zero. Large forces inside
a close pair are still allowed without any uniform bound.

**Proof.** We give the additional position estimate needed beyond
the momentum argument of [the recoil note, §§3–4](recoil-at-a-distance.md).
Use its convex polyhedron $G_*$, the maximum of
$$
          \ell_{S,e}(q)=\sum_{i\in S}e\cdot q_i + A|S|^2
$$
over subsets and signed coordinate axes, with $A$ chosen there
for unit masses. An active face cuts only pairs whose normal distance
from coincidence is at least 6. Its gradient $v_i$ is tangent to
every other pair plane. At shifts $q-\xi$, $|\xi|\le1$, cut pairs
remain at distance at least 5 in the actual configuration. The
classical supporting slopes can decrease at most at a fixed rate,
also with the extra force, which adds at most
$\max|v_i|\|\nabla W_n\|_\infty$ to the rate. On the ordinary
exploding arc all active slopes go to positive infinity by the
secant bound for $G_*+Ct^2/2$. Choose a time before explosion
with arbitrarily large value and slope, uniformly in those shifts.
Every sufficiently late classical regularization agrees up to that
time. The slope bound keeps the value large to the observation time.

For waves let $f$ be a smooth increasing step, zero through 1
and one from 2. Take a smooth nonnegative increasing step $\chi$
of height one vanishing through a value larger than the maximum
of $G_*$ over the test region enlarged by two units. Use the symbol
$$
 b_K(q,p)=\int\chi(G_*(q-\xi))\,f(v_{i(q-\xi)}\cdot p/K)
                                           \,\kappa(\xi)d\xi,    \tag{12}
$$
where $i$ selects the first active face, $\kappa$ is a smooth
probability density supported in the unit ball and $K>1$.
On a free line the selected slope is nondecreasing. Where $f$
is positive, $G_*$ is increasing. Thus $p\cdot\nabla_q b_K\ge0$
after smoothing. In the freely evolving Gaussian packet quantization
$Q_t$ used in the recoil note the free derivative of the expectation
is nonnegative. For the pair interactions the commutator divided
by $h$ costs $C/K+O(h^\infty)$ by precisely the tangent cancellation,
off-plane Gaussian tail and first Fourier moment bound there.
The spatial factor in (12) is bounded by one and leaves all three
estimates unchanged. The required polynomial momentum bound follows
from Hardy and conservation since (6) bounds the added potential.

Here are details for the arbitrary extra force. Each face term has
the form $a_i(q) f(v_i\cdot p/K)$ with $0\le a_i\le1$. With the
modulation convention in the recoil note, packet quantization is
an integral over packet centres $z$ of
$$
 a_i(z) M_{z,t}\, f(v_i\cdot P/K)\, M_{z,t}^*,\qquad P=-ih\nabla,
$$
where $M_{z,t}$ multiplies by the normalized translated free window.
This follows by Fourier inversion in packet momentum, and
$\int\|M_{z,t}^*\psi\|^2dz=\|\psi\|^2$. Multiplication by $W_n$
commutes with the windows. The multiplier commutator has norm at
most
$$
    \frac{h}{K}\, |v_i|\,\|\nabla W_n\|_\infty
                     \int |\widehat {f'}(u)|\,\frac{du}{2\pi}.
$$
Indeed a momentum exponential translates by $huv_i/K$, cancelling
the $1/u$ in the Fourier representation of the step. The constant
term commutes. Cauchy–Schwarz in $z$ preserves this norm bound.

At a fixed time $s<0$ sufficiently near the end, the symbol is one
in a neighbourhood of the regular phase point, by the classical
slope bound with threshold $2K$. For this fixed $s$ the ordinary
arc is separated from collisions and all sufficiently late remote
changes. Compact-tube packet propagation, as in §2 of the recoil
note, gives expectation tending to one. In particular no uniform
derivative bound on the regularizers off the tube is needed.
Integrating the derivative bound now gives a lower limit at the
final time of at least $1-C_L/K$. The symbol vanishes on the enlarged
bounded region after allowing for the shifts in (12). The position
marginal differs from the true law by convolution with the squared
free window of width $O_L(\sqrt h)$. Let $K$ tend to infinity.
This proves the assertion. For sequences of actions bounded away
from zero use the exterior cutoff argument instead to compare two
responses, proving the last claim.

In particular, no sequence of ordinary pair softenings alone reaches
the returning histories even for one launch of the indicated kind.
A selection principle that declares only such core changes admissible
has no ambiguity of return in this bounded test. Conversely (9)
requires stability under remote conservative forces with *small
potential* but potentially very steep gradients. This hypothesis can
be motivated by imposing locality of prediction under bounded changes
of energy far outside every fixed configuration region. Newton's
laws and energy conservation do not imply it, as the construction
itself demonstrates.

## 7. What would carry over to quantum gravity?

[OpenAI, Vacuum gravitational collapse I](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/paper.pdf),
Theorem A and §7.1 (passages, [coverage](../docs/newtonian-gravity/vacuum-collapse.md)),
distinguishes the maximal globally hyperbolic development from its
extensions. Under Hypothesis 7.1, Theorem 7.2 reports smooth
vacuum futures in which the tidal reading on a fixed parallel axis
of a crossing observer agrees to all orders at the crossing and
distinguishes the extensions immediately afterwards. The conclusion
uses the specified common set of observer launches. Our Newtonian
construction has neither the same regularity assertion nor an open
set of spacetime data. Its missing boundary is spatial infinity
reached in finite absolute time.

**A quantum probe on a prescribed extension.** Suppose the local
tidal approximation is valid, ignore backreaction and take one
guided separation mode along the parallel axis. Choose curvature
sign so that its acceleration is $-(\omega^2+F(t))Q$, with
$F(t)$ the corresponding tidal component. In physical proper time let
$$
 H_F=\frac{P^2}{2m}+\frac m2(\omega^2+F(t))Q^2,\qquad
                  [Q,P]=i\hbar.
$$
This ideal linear response law is an assumption. A freely oriented
three-dimensional body can have transverse coupling. Take the same
incoming state with finite second moments, and write $V,C,B$ for
position variance, symmetrized covariance and momentum variance.
Their equations give
$$
 V'=2C/m,\quad C'=B/m-m(\omega^2+F)V,\quad
 B'=-2m(\omega^2+F)C .
$$
Thus $D=VB-C^2\ge\hbar^2/4$ is constant and $V>0$. Eliminating
the other moments gives the inverse relation
$$
         F(t)=\frac{D}{m^2V^2}+\frac{(V')^2}{4V^2}
                      -\frac{V''}{2V}-\omega^2.                 \tag{13}
$$
This is the covariance form of the oscillator
[Ermakov calculation](thermal-action-central-force.md). Equal past
data and equal curvature jets give equal variance jets by repeated
differentiation. Equal variance functions on a future interval
would give equal tidal functions there. Hence the distinct
extensions of the cited theorem cannot all give a single predicted
variance record even at the **same positive** $\hbar$. Each chosen
smooth coefficient separately gives a unitary quadratic evolution
on the finite interval. No singularity of the quantum probe or
finite experimental resolution follows from (13).

**A local field test.** Assume on each candidate smooth patch a
canonically normalized scalar field in a locally Hadamard state.
With signature $(-+++)$ and $c=1$, the leading singularity for a
coordinate displacement $s v$ spacelike for the metric at $x$ is
$$
      \lim_{s\to0}s^2 W_2(x,x+s v)=
                  \frac{\hbar}{4\pi^2 g_x(v,v)} .               \tag{14}
$$
Here $W_2$ is the scalar two-point function in the convention with
$\hbar$ in the commutator. This follows from the unit diagonal
coefficient, the squared-distance expansion and the subleading
logarithm in [Khavkine and Moretti, (55)–(56)](https://arxiv.org/pdf/1412.5945#page=37)
(passage, converting the sign convention). In a fixed smooth
identification of the two patches, equality of the local singular
terms on a common open set of spacelike directions at each point
forces equality of the quadratic forms. Thus one cannot transplant
the *same* local two-point distribution unchanged to inequivalent
metric germs with fixed normalization. This does not obstruct
different states on different extensions, or assert that an incoming
state has a Hadamard extension on any of them.

The [Kay–Radzikowski–Wald result](https://arxiv.org/abs/gr-qc/9603012)
(abstract, Theorem 2) concerns base points of **compactly generated**
Cauchy horizons. The hypotheses needed to apply it at these
crossings have not been established here. Neither (13) nor (14)
settles the renormalized stress or its gravitational backreaction.
A dynamical quantum-gravity proposal would have to provide a rule
for extension data, prove that backreaction prevents the crossing,
or specify what observable replaces the classical family of futures.
A lower bound on action alone supplies none of these rules.

## Consequence for STATE

**Narrowed.** For positive masses, a complete ordinary past can
admit many local returns through infinity. The classical transport
ambiguity reaches positive volume. The conservative approximations
and the action comparison use one chosen launch. A fixed finite
position test gives a conditional action floor under uniform
insensitivity to weak *potential* changes at infinity. Uniformly
bounded additional forces or pair-core smoothing alone remove that
difference even at zero action.

The open issue is which access to the remote boundary the dynamics
allows. In particular, can a closed source made of positive masses
supply the steering, with its own energy, motion and recoil included?
The potentials of §4 do not supply such a source. The result neither
calibrates a universal $\hbar$ nor proves predictability in quantum
gravity.
