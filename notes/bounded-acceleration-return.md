# A sharp mechanical cost for a finite-duration reversal

A return with prescribed endpoint velocities $+u$ and $-u$ and acceleration
ceiling $a$ requires duration at least $2u/a$. Its minimum kinetic action is
$mu^3/(3a)$, independent of any additional waiting time. Meanwhile its sampled
polygon action converges with a sharp quadratic mesh bound. The endpoint
reversal cost and the refinement error therefore have different limits. For a short orbit in one specified central force, freeing all interior polygon vertices preserves the leading full-action defect $(m h^2/24)\int|\ddot q|^2dt$. The rational-time counterexample admits a realization by a nonnegative spherical mass.

## 1. Model and sharp minimum (C043)

Fix $m,a,T>0$ and $0<u<c$ in a specified inertial frame. The admissible paths
are $X\in W^{2,\infty}(0,T)$, with continuous velocity representative $v=\dot X$,

$$
X(0)=X(T)=0,\quad v(0)=u,\quad v(T)=-u,\quad
|v|\le u,\quad |\dot v|\le a\quad\hbox{almost everywhere}.
$$

The functional is the kinetic cost $S_K[X]=(m/2)\int_0^T v^2dt$, in action
units. The acceleration is an admissible external control, with force $m\dot v$.
This is a bounded-control mechanics problem; a prescribed autonomous potential,
its potential contribution to Hamilton's action and a dynamical momentum
receiver would specify additional physical data.

**Proposition.** The class is nonempty exactly when $T\ge2u/a$. For such $T$,
the unique minimizing velocity is, with $\tau=u/a$,

$$
v_*(t)=\begin{cases}
u-at,&0\le t\le\tau,\\
0,&\tau\le t\le T-\tau,\\
-a(t-T+\tau),&T-\tau\le t\le T.
\end{cases}
\qquad S_{K,\min}=\frac{mu^3}{3a}.
$$

**Proof.** Lipschitz continuity gives $2u=|v(T)-v(0)|\le aT$.
For a feasible duration the intervals $[0,\tau]$ and $[T-\tau,T]$ have
disjoint interiors. On the first, $v(t)\ge u-at\ge0$; on the last,
$v(t)\le-u+a(T-t)\le0$. Hence

$$
\int_0^T v^2dt\ge
\int_0^\tau(u-at)^2dt+
\int_{T-\tau}^T[u-a(T-t)]^2dt=\frac{2u^3}{3a}.
$$

The displayed $v_*$ has zero total integral and therefore returns to the
starting position. It obeys both ceilings and attains equality. Equality
forces each endpoint ramp and zero velocity in the middle almost everywhere;
continuity gives uniqueness. Integration with $X(0)=0$ fixes the path.
The maximum excursion is $u^2/(2a)$, reached at the waiting segment.

At $T=2u/a$ the velocity is $u-at$ throughout. Indeed equality in the total
velocity-change bound forces $\dot v=-a$ almost everywhere, so the whole
admissible class is then a singleton. At longer durations the admissible
class includes variations even though the minimizing path remains unique.

## 2. Which premises hold the cost above zero?

The bound depends on prescribed nonzero endpoint speed and a finite
acceleration ceiling. At fixed force ceiling $F_{\max}=ma$ it becomes

$$
S_{K,\min}=\frac{m^2u^3}{3F_{\max}}.
$$

For fixed $m,a,T$, choosing successively smaller positive $u$ eventually
preserves feasibility and gives $S_{K,\min}\to0$. An upper speed ceiling
allows this family. Likewise, increasing the permitted acceleration at fixed
$m,u,T$ drives the minimum to zero. Uniform positivity over a preparation
class requires corresponding lower bounds on mass and endpoint speed and an
upper bound on acceleration, or another premise controlling their combination.

For $T>2u/a$, choose a nonzero smooth function $\phi$ supported strictly
inside the waiting interval, with $\int\phi=0$. Such functions are obtained
by differentiating a nonconstant smooth compactly supported bump. For small
$b\ne0$, $v_b=v_*+b\phi$ satisfies the same speed/acceleration bounds and
all endpoint conditions. Since the supports of $\phi$ and the nonzero part
of $v_*$ are disjoint,

$$
S_K[v_b]-S_K[v_*]=\frac{mb^2}{2}\int\phi^2dt\longrightarrow0.
$$

Thus the positive minimum total cost coexists with positive excess costs
accumulating at zero. Its source is the endpoint-conditioned motion, rather
than a discrete spacing of admissible action values. The cost is frame-specific:
the endpoint velocities and return condition already select that frame.

## 3. The sampled polygon error (C044)

For any partition $\pi:0=t_0<\cdots<t_N=T$, write $d_i=t_{i+1}-t_i$,
$|\pi|=\max_i d_i$, and define the chord kinetic action

$$
S_\pi=\frac m2\sum_i\frac{[X(t_{i+1})-X(t_i)]^2}{d_i}.
$$

For every admissible path, and more generally every velocity with Lipschitz
constant at most $a$,

$$
0\le S_K-S_\pi\le\frac{ma^2}{24}\sum_i d_i^3
\le\frac{ma^2T}{24}|\pi|^2.
$$

**Proof.** The chord velocity on each cell is its average $\bar v_i$.
Square completion and the pair-variance identity give

$$
S_K-S_\pi=\frac m2\sum_i\int_{t_i}^{t_{i+1}}(v-\bar v_i)^2dt,
$$

$$
\int_I(v-\bar v_I)^2dt
=\frac1{2d}\int_I\int_I[v(s)-v(t)]^2ds\,dt
\le\frac{a^2}{2d}\int_0^d\int_0^d(s-t)^2ds\,dt
=\frac{a^2d^3}{12}.
$$

Summing proves the claim. The constant $1/24$ is sharp: the feasible
minimum-duration return has affine velocity with slope $-a$ on every cell,
and attains the first upper bound for every partition. Equal-width cells
also attain the mesh bound. In the longer-duration minimizer, cells contained
inside a ramp saturate the local bound and cells inside the waiting interval
have zero error.

At fixed $m,a,T$ this convergence is uniform over the admissible class.
For families with increasing acceleration bound $a_N$, the estimate still
forces the defect to vanish if $a_N|\pi_N|\to0$ (fixed $m,T$). Maintaining
a positive defect along shrinking meshes therefore requires loss of this
uniform acceleration control. This is a necessary condition, not a
construction of a positive remainder.

## One central force and the action of a stationary polygon

Dirac compared the short-time transformation function with the exponential of
the action between successive endpoints. He composed the quantum functions by
integrating over the intermediate coordinates. In the classical comparison
those coordinates make the total action stationary. Here the spatial
interpolation on each time interval is straight and the potential is
integrated exactly along it. For endpoints $x,y$ and physical duration
$h$, the resulting edge action is
$$
 L_d(x,y;h)=\frac{m}{2h}|y-x|^2
       -h\int_0^1 V((1-u)x+uy)\,du .
$$
The calculation below concerns the stationary value of the sum over edges. [Dirac (1933), pp. 68–69, equations (8)–(11)](https://www.informationphilosopher.com/solutions/scientists/dirac/Lagrangian_1933.pdf#page=5)
(reading: passage); [Marsden and West, §§1.6 and 2.6, exact discrete Lagrangians and variational integrators](https://www.cds.caltech.edu/~marsden/bib/2001/09-MaWe2001/MaWe2001.pdf)
(reading: constructions).

Let $S[q]=\int_0^T(m|\dot q|^2/2-V(q))\,dt$, with fixed endpoints,
$m>0$ and globally $K$-Lipschitz $\nabla V$. Take $KT^2<m\pi^2$.
Let $q$ solve $m\ddot q=-\nabla V(q)$ with the given endpoints.
On $N$ equal steps of duration $h=T/N$, let $I_hq$ interpolate its
samples. Let $p_h$ be the polygon with the same two outer endpoints
whose interior vertices stationarize the sum of the chord integrals.
Both approximate paths obey
$$
 \lim_{h\downarrow0}\frac{S[I_hq]-S[q]}{h^2}
 =\lim_{h\downarrow0}\frac{S[p_h]-S[q]}{h^2}
 =\frac m{24}\int_0^T |\ddot q|^2\,dt .                         \tag{1}
$$
In particular this coefficient is positive on an accelerated orbit.
For fixed $\hbar>0$ the additional phase angle is of order $h^2/\hbar$.
The time step, its phase error and the action unit have different physical dimensions or roles.

**Proof.** Write $d=I_hq-q$. Stationarity on the fixed-endpoint path
space cancels the terms linear in $d$. The remaining kinetic term is
$m\|\dot d\|_2^2/2$ and the potential remainder has magnitude at most
$K\|d\|_2^2/2$. Interpolation gives
$\|d\|_\infty\le h^2\|\ddot q\|_\infty/8$, by the zero-endpoint
Green kernel on each cell. The polygon velocity is the mean velocity
on that cell. Expanding $\dot q(t_j+s)=\dot q(t_j)+s\ddot q(t_j)+O(h^2)$
uniformly and subtracting the mean gives a cell kinetic term
$m h^3|\ddot q(t_j)|^2/24+O(h^4)$. Here $\ddot q$ is Lipschitz on the
path since the force is Lipschitz and the speed is bounded on $[0,T]$.
Sum the Riemann series. The potential remainder summed over the entire
interval is $O(h^4)$.

Freeing the interior vertices preserves the leading term. On variations
$w$ with zero endpoints, the action is strongly convex in the velocity
norm with constant $c=m-KT^2/\pi^2>0$. This follows from the quadratic
Taylor bound for $V$ and $\|w\|_2\le(T/\pi)\|\dot w\|_2$. In particular
the finite-dimensional polygon problem has a unique minimizer. For a
piecewise affine $w$, $\int\dot d\cdot\dot w=0$ cell by cell. Subtract
$S'[q]w=0$ from $S'[I_hq]w$ to obtain
$$
 |S'[I_hq]w|\le K(T/\pi)\|d\|_2\|\dot w\|_2 .
$$
Completing the square in the strong convexity inequality gives
$0\le S[I_hq]-S[p_h]\le (K T\|d\|_2/\pi)^2/(2c)=O(h^4)$.
This proves (1). For a constant force the path is parabolic, the
interpolating polygon is stationary in its trial space, and the defect
on a cell is exactly $|F|^2h^3/(24m)$. The kinetic action by itself
has the opposite ordering, as the cell variance in §3 shows.

**A single spherical source for the rational-time orbit.** In reference
units consider the existing central-force trajectory for $0\le t\le1/4$,
$$
 s=t^2,\quad x=(1+s)^{-1},\quad P(s)=1+2s/3+s^2/5,\qquad
 q(t)=\big(x,xtP(s)\big).
$$
It satisfies $\ddot q=(6x-8x^2)q$. Consequently
$k=8x^2-6x>0$ on this arc. The original extension used the first
Cartesian coordinate to specify the scalar multiplier. The same
orbit is produced by a radial strength depending only on $r=|q|$.
Indeed $r^2=(1+sP^2)/(1+s)^2$ implies
$$
 (1+s)^3\frac{d r^2}{ds}=(1-s)P^2+2s(1+s)PP'-2.
$$
On $0\le s\le1/16$, $P\le17/16$ and $P'\le7/10$.
The derivative is less than $-1/2$ using these bounds. Thus $r$
decreases from one, $|dr/ds|\ge1/4$, and $k$ increases with $r$,
with $0\le dk/dr\le40$ since $|dk/ds|=x^2(16x-6)\le10$.
[NewtonLean, rational-time orbit and the separate slope obstruction](https://github.com/arivero/newtonlean/blob/30034a52c2829d50854e13325c1c91e3e8a25144/research/PROP_I_PATH_DEFECT.md#rational-times-and-the-image-of-a-slope-chart)
(reading: orbit, arithmetic argument and scope of the Lean certificate).

Extend $k$ constantly inside the minimum radius and by $k(r)=2/r^3$
for $r\ge1$. The acceleration $-k(r)q$ is continuous and globally
42-Lipschitz, by the radial and tangential derivative bounds on the
three regions. It comes from enclosed Newtonian mass $M(r)=r^3k(r)/G$.
This is continuous, nondecreasing, vanishes at zero and is constant in
the exterior. It therefore defines a finite nonnegative spherical
source, with no point mass or shell atom. Embedding the planar orbit in
three dimensions gives a unique motion for its specified launch. Its
rational-time positions are unchanged. For potential energy
$V(r)=m\int_0^r k(u)u\,du$, one may take $K=42m$, and $T=1/4$
satisfies the short-window condition. Thus (1) holds for a stationary
polygon in this *same* central field. The geometric sampling obstruction
coexists with a vanishing dynamical action error and a strictly positive
quadratic coefficient. The argument uses the Lagrangian integral along
each edge. A different potential quadrature changes the discrete
variational problem.

## Consequence for STATE and source comparison

[Liberzon's double-integrator example](https://liberzon.csl.illinois.edu/teaching/cvoc/node85.html)
provides the bounded-acceleration control framework and a minimum-time problem
with running cost one. Here the endpoint data and running cost $mv^2/2$ are
different; the endpoint-envelope proof above establishes the exact result.
[B21](../references/batches/B21.md) records the bounded prior-art search.

The next mechanical question is to realize finite-duration turns with a
specified conservative receiver or interaction, then derive its correlation
law. A07's external-control class provides a benchmark for such a realization.
In the companion G02 task, the receiver's internal degrees of freedom also
test which modes the available observables detect.

The written proofs establish the general minima and uniform convergence.
Earlier integral and partition scripts remain historical artifacts, outside
the active verification workflow.

On a regular one-force arc the stationary polygon therefore has arbitrarily small positive action error. A dynamical positive common action scale still requires a premise beyond refinement of this trajectory.
