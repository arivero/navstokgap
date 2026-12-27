# Uniform polygon action under one spherical force and the sharp cost of a reversal

Under one fixed finite nonnegative spherical source, the full action of
sampled chords converges uniformly to the orbital action at bounded speed
and energy. This includes eccentric orbits approaching a singular centre
and the sum of the least actions between successive samples. A stationary
polygon following the same orbit in position has the same limit if its
speed is also bounded. On a regular short arc, freeing the interior
vertices preserves the leading defect $(m h^2/24)\int|\ddot q|^2dt$.

A separate constrained return with prescribed endpoint velocities $+u$
and $-u$ and acceleration ceiling $a$ requires duration at least $2u/a$.
Its minimum kinetic action is $mu^3/(3a)$, independent of additional
waiting time. Its sampled kinetic action has a sharp quadratic mesh
bound. The endpoint cost and the refinement error have different limits.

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
The calculation below concerns the stationary value of the sum over edges. [Dirac (1933), pp. 68–70, equations (8)–(11) and their classical interpretation](https://www.informationphilosopher.com/solutions/scientists/dirac/Lagrangian_1933.pdf#page=5)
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

## A Newton orbit certified by a stationary polygon

Can two prescribed positions and a stationary polygon identify an orbit even when the action has negative directions? The following estimate gives a neighbourhood containing exactly one orbit using quantities evaluated on the polygon. Fix $m,T>0$, both endpoint positions, a partition of maximum step $h$, and a polygon $p$ stationary for the exact chord integrals above. Let $X=H^1_0(0,T;\mathbb R^d)$ with $\|v\|_X=\|\dot v\|_2$. Assume $V$ is $C^{2,1}$ on a spatial neighbourhood of the paths under consideration. A local Lipschitz bound on the Hessian suffices.

**The residual.** Put $G(t)=\int_0^t\nabla V(p(s))\,ds$. Integration by parts gives $S'(p)v=\int_0^T(m\dot p+G)\cdot\dot v\,dt$. Derivatives of endpoint-fixed polygon variations are all cellwise constants of global mean zero. Stationarity therefore makes the cell means of $m\dot p+G$ equal. Derivatives of the full space $X$ are all square-integrable functions of global mean zero. Orthogonal projection onto that space, followed by the mean-zero Poincaré inequality on each cell $I$, gives the exact dual norm
$$
 \eta^2=\|S'(p)\|_{X^*}^2
 =\sum_I\int_I|G-G_I|^2\,dt
 \le {h^2\over\pi^2}\int_0^T|\nabla V(p)|^2\,dt ,
 \qquad G_I={1\over |I|}\int_I G\,dt .
$$
This formulation includes velocity jumps at the vertices. A related smooth-path calculation imposes endpoint conditions on a force residual. [Das-Ghosh and Patankar, Appendix B.3](https://arxiv.org/html/2612.07416v1#A2.SS3) (reading: passage).

**Local theorem.** Suppose $A=S''(p):X\to X^*$ is invertible with $\|A^{-1}\|\le\beta$. On the closed ball $p+B_R$ let $C$ bound the Lipschitz constant of $S''$ in these norms. If
$$
 \beta C R<1,\qquad \beta\eta+\tfrac12\beta C R^2\le R ,
$$
then this ball contains exactly one solution of the fixed-endpoint Newton equation. Indeed $q\mapsto q-A^{-1}S'(q)$ is Lipschitz with constant $\beta CR$. Taylor expansion about $p$ bounds its distance from $p$ by the second left-hand side. The contraction theorem gives a unique zero of $S'$. Its weak equation $m\ddot q=-\nabla V(q)$ has continuous right-hand side, so the solution is classical. For $\eta>0$ the choice $R=2\beta\eta$ suffices whenever $\beta CR<1$ on that ball.

**Checking the inverse at a saddle.** Split $X$ orthogonally in the derivative norm into vertex hats and functions vanishing at every vertex, using nodal interpolation. Write $a=S''(p)$. On the latter space its lower bound is $c=m-\|\nabla^2V(p)\|_\infty h^2/\pi^2$. Split the hat space into the negative and positive eigenspaces of its symmetric form, with margins $a_-,a_+>0$ in the derivative norm. Flip the sign of the negative component by an isometry $J$. In $a(v,Jv)$ all mixed terms with that component cancel. If positive hats are present and their coupling to a cell variation is bounded by $d$ times the two norms, the positive block is bounded below by the least eigenvalue of the two-by-two matrix with diagonal $(a_+,c)$ and off-diagonal $-d$. This is positive when $c>0$ and $d^2<a_+c$. For example one can take $d=\|\nabla^2V(p)\|_\infty Th/\pi^2$ by the two Dirichlet inequalities. When all hats are negative, $a(v,Jv)\ge\min(a_-,c)\|v\|_X^2$. In either case a positive lower bound $\gamma$ gives $\|Av\|_{X^*}\ge\gamma\|v\|_X$ and $\beta\le1/\gamma$. Under the Riesz identification the operator is self-adjoint, so its closed range with zero orthogonal complement is all of $X$.

**A finite spherical source with three negative directions.** In units $m=T=1$ take $V(x)=8|x|^2+|x|^4/4$ in the unit ball. A smooth nonnegative spherical density proportional to $48+5|x|^2$ there can taper to zero outside, with an additive potential constant fixing the displayed convention. Take two equal time cells and $p(t)=(t-1/2)e_1/10$. The kinetic variation vanishes. The force term integrates an odd function against the even midpoint hat, so the polygon is stationary. Along $p$ the potential Hessian lies between $16I$ and $16.0075I$. Each hat has $\|v\|_2^2=\|\dot v\|_2^2/12$, hence all three hat directions have $a(v,v)\le-\|v\|_X^2/3$. The fine directions have $c\ge1-16.0075/(4\pi^2)>0.594$. Thus $\beta\le3$, and the negative index is three because a positive subspace has codimension three.

On either cell the nonconstant part of $G$ is $g(z)e_1$, with $z=|t-1/2|$ and $g(z)=4z^2/5+z^4/4000$. Writing $E z^k=2^{-k}/(k+1)$ for the uniform mean on $[0,1/2]$, the exact variance $E g^2-(E g)^2$ gives $\eta<0.059633$. Endpoint vanishing gives $|v(t)|\le\sqrt{t(1-t)}\,\|\dot v\|_2$ by subtracting the mean from the indicator of $[0,t]$. On the ball $R=0.183$, all paths consequently satisfy $|q|\le0.1415$. Here $\|D^3V(q)\|\le6|q|$, so the embedding and two Dirichlet bounds give $C\le 6(0.1415)/(2\pi^2)<0.044$. In particular $3CR<0.025$ and
$$
 3(0.059633)+\tfrac32(0.044)(0.183)^2 <0.182< R .
$$
The ball contains a unique orbit. The Hessian stays invertible on the segment from $p$ to the orbit since $\beta CR<1$. Continuity of the self-adjoint forms preserves the index three.

At a conjugate time take $V(x)=m\omega^2 x^2/2$, $T=\pi/\omega$ and zero endpoints. The zero polygon has $\eta=0$ while $x(t)=a\sin(\omega t)$ gives distinct orbits arbitrarily close to it. Its amplitude direction is in $\ker S''(0)$. Thus the inverse check carries information even for an exactly vanishing residual.

## Uniform action refinement under one spherical source

Fix the particle mass $m$, the gravitational constant $G$, the physical
duration $T$ and the entire spherical source. Write $M(r)$ for its
nondecreasing enclosed mass, $M_\infty<\infty$ for its total mass, and
use the same zero at infinity and the same units on every trial. The inward
acceleration and the potential **per unit mass** are
$$
 g(r)=\frac{GM(r)}{r^2},\qquad
 \Phi(r)=-\int_r^\infty g(s)\,ds,\qquad V(q)=m\Phi(|q|).
$$
These are the [spherical shell laws](balaban-ode-lesson.md#what-a-nonnegative-spherical-source-supplies).
Newton's source result concerns the attractions inside and outside a shell.
The uniform action limit below is a consequence for a family of orbits.
[Newton, *Principia*, 1713, Book I, Propositions LXX–LXXI](https://www.newtonproject.ox.ac.uk/view/texts/diplomatic/NATP00082#par469)
(reading: passages).

Let $q$ follow this force on $[0,T]$, with $|\dot q|\le B$ and conserved
specific energy
$$
 e=\tfrac12|\dot q|^2+\Phi(|q|)\ge e_* .
$$
These bounds are common to the family. The upper bound $e\le B^2/2$
already follows from the energy zero. No lower bound on angular momentum,
pericentre, period or the number of cells per revolution is required.
Classical noncollisional orbits suffice. The estimate also admits Lipschitz
continuations through a finite-depth centre that solve the equation on each
open excursion from zero. At a positive-radius mass shell the force estimates
allow a radial field between its two one-sided values.

**Theorem.** For arbitrary partitions $\pi$ of $[0,T]$, the linear sample
interpolant $I_\pi q$ satisfies
$$
 \sup_{q,\,|\pi|\le h}|S[I_\pi q]-S[q]|\longrightarrow0
 \qquad(h\downarrow0).                                               \tag{2}
$$
There are two distinct possibilities at the centre.

**Finite central potential.** Suppose $\Phi(0)>-\infty$. Monotonicity gives
$$
 \frac{GM(r)}{2r}\le\int_r^{2r} g(s)\,ds\longrightarrow0 .
$$
In particular a circular orbit at radius $r$ has squared speed $rg(r)\to0$
as $r\to0$. For eccentric trajectories the corresponding estimate is
$$
 \int_{\{|q|\le b\}}|\dot q|^2dt\ \le\ 2bB+T H(b),\qquad
 H(b)=\sup_{r>0}\min(r,b)g(r)\longrightarrow0 .                       \tag{3}
$$
Indeed, for $r\le d$ the term in the supremum is at most
$\sup_{s\le d}sg(s)$, and for $r>d$ it is at most $bGM_\infty/d^2$.
First take $d$ small, then $b$ small. To prove the integral bound, use
the convex radial function $F_b(r)=r^2/2$ for $r\le b$ and
$F_b(r)=br-b^2/2$ for $r>b$. Its gradient has size at most $b$.
Along the orbit,
$$
 \frac{d}{dt}\big(\nabla F_b(q)\cdot\dot q\big)
 =\dot q^{\mathsf T}D^2F_b(q)\dot q-\min(r,b)g(r).
$$
The Hessian term equals $|\dot q|^2$ inside and is nonnegative outside.
The identity holds almost everywhere, including the tangential contribution
on an interval at $r=b$. Integration proves (3). At a central passage the
boundary term is zero from either side. Summing over the open excursions is
legitimate since both integrands are bounded, and $\dot q=0$ almost
everywhere on the zero set. Thus repeated passages require no counting.

The cell variance in §3 is bounded by the cell's integral of $|\dot q|^2$.
Every cell meeting $|q|\le b$ is contained in $|q|\le b+Bh$. On all
other cells the acceleration is at most $A_b=GM_\infty/b^2$. Therefore
$$
 \|\dot q-\partial_t(I_\pi q)\|_2^2
 \le 2(b+Bh)B+T H(b+Bh)+T A_b^2h^2/12.                              \tag{4}
$$
Take $Bh\le b$, then let $h\downarrow0$ and $b\downarrow0$ in that order.
The kinetic action deficit is $m/2$ times the left side. The radial function
$\Phi(|x|)$ is uniformly continuous on all of space, since it is continuous
at zero and tends to zero at infinity. Its modulus of continuity
$\omega_\Phi$ bounds the full potential error by $mT\omega_\Phi(Bh)$.
This proves (2) in the finite-depth case using the speed bound alone.

**Infinite central depth.** If $\Phi(0)=-\infty$, the energy and speed imply
$\Phi(|q|)\ge e_*-B^2/2$. Choose $b>0$ with $\Phi(b)<e_*-B^2/2$.
Every orbit stays outside $b$, and for $Bh<b/2$ all chords stay outside
$b/2$. The kinetic estimate on the orbit uses $A_b$. On each cell the
chord differs from the orbit by at most $A_bh^2/8$, by the zero-endpoint
Green kernel. The scalar radial Lipschitz bound therefore yields
$$
 |S[I_\pi q]-S[q]|
 \le mT\left(A_b^2/24+A_{b/2}A_b/8\right)h^2 .
$$
The estimate is uniform at exterior radii of arbitrary size.

### One-step actions and stationary polygons

For two samples $x,y$ separated by $d$, denote the least continuous
action on that interval by $s(x,y;d)$. This specifies a classical
one-step value even when there are several stationary arcs. On a
regular short interval with a unique minimizing classical arc it
is the action of that arc. The exact action on the particular solution
$q$ always adds to $S[q]$ when that same branch is used on every cell.
[Marsden and West, §1.6, equation (1.6.1)](https://www.cds.caltech.edu/~marsden/bib/2001/09-MaWe2001/MaWe2001.pdf#page=31)
(reading: definition and local uniqueness theorem).

In the family of (2), even allowing the least action on each cell gives
$$
 0\le S[q]-\sum_{[t_i,t_{i+1}]\in\pi}s(q(t_i),q(t_{i+1});d_i)
 \longrightarrow0 \quad\hbox{uniformly}.                              \tag{5}
$$
Indeed $-\Phi$ on the chords has a common upper bound $C$ in either
case of the theorem. A minimizing leg $\gamma$ costs at most its chord,
so $\int|\dot\gamma|^2dt\le (B^2+2C)d$, since $-\Phi\ge0$. Such a
minimizer exists by weak kinetic lower semicontinuity, uniform path
compactness on a bounded action sublevel and Fatou's lemma for
$-\Phi$, extended by $+\infty$ at an infinite-depth centre. Put
$D=(B^2+2C)^{1/2}$. The leg stays within $Dd$ of $x$ and hence
within $(B+D)d$ of the chord. In the infinite-depth case both stay
outside $b/2$ for all sufficiently small $h$. The chord minimizes
kinetic action between its endpoints, giving
$$
 0\le L_d(x,y;d)-s(x,y;d)\le md\,\omega_\Phi((B+D)d),
$$
where the modulus is taken on the occupied radial range. Sum and
apply (2) to get (5). In the infinite-depth case the one-step error
also has a quadratic mesh bound. On a leg write $w=\gamma-I_\pi q$.
The kinetic excess over the chord is $m\|\dot w\|_2^2/2$, and the
potential difference is at most $mA_{b/2}\int|w|dt$. Integration by
parts against $t-d/2$ on the cell in local time gives
$\int|w|dt\le d^{3/2}\|\dot w\|_2/\sqrt{12}$. Completing the square
yields $L_d-s\le mA_{b/2}^2d^3/24$.

Dirac's quantum composition integrates over
the intermediate positions and uses a supplied action in the phase.
Equation (5) estimates the classical action on a specified set of samples.

For the variational problem with **only the two outer endpoints fixed**,
if $q$ is a global minimizing orbit and $p_\pi$ is a global polygon
minimizer, then
$$
 0\le S[p_\pi]-S[q]\le S[I_\pi q]-S[q].
$$
Thus (2) applies with no Hessian bound, speed hypothesis on the polygon
or uniqueness of either minimizer.

There is a separate conclusion for a stationary branch, including a saddle.
Suppose $h_n=|\pi_n|\to0$, $p_n$ is stationary for the straight-edge
action with the same outer endpoints as $q_n$, $\sup|\dot p_n|\le B_1$,
and $\|p_n-q_n\|_\infty\to0$. Stationarity means vanishing first
variation for fixed-endpoint nodal tests. Away from zero we use the
edge integral of the potential gradient against each affine vertex
weight. A constant edge on a mass shell requires the indicated
first variation to exist. At a finite-depth central contact the only
test needed below has nodal values $\eta(t_i)p_n(t_i)$, and its
derivative is justified explicitly. Then
$$
 \|\dot p_n-\dot q_n\|_{L^2(0,T)}\longrightarrow0,\qquad
 S[p_n]-S[q_n]\longrightarrow0.                                      \tag{6}
$$
Positional convergence here identifies the orbital branch. It does not
assume convergence of either kinetic energy or velocity.

**Proof.** Where the acceleration magnitude is bounded by $A$, variation
of one vertex gives $|v_+-v_-|\le A(d_-+d_+)/2$ for its adjacent
polygon velocities and cell durations. The factors $d_\pm/2$ are the
integrals of the affine vertex weights. On intervals away from the centre,
the polygon velocities therefore have oscillation at most
$A(|t-s|+2h_n)$ between times $s,t$ in an interior subinterval.
The exact velocities have modulus $A|t-s|$. If initial positions escape
to infinity, both paths stay there up to their common bounded travel
distance. One can take $A\to0$, and each velocity is uniformly close
to the common end-to-end average velocity. Otherwise extract a subsequence
with both paths converging uniformly to one Lipschitz path $x$. On
$\{x\ne0\}$ the local velocity bounds and convergence of displacement
give convergence of both velocities to $\dot x$, uniformly on compact
subintervals. In the infinite-depth case the common central exclusion
already finishes the argument.

For a finite-depth centre the following discrete virial identity controls
velocity on $Z=\{t:x(t)=0\}$. Let $\eta$ be a smooth test function
supported inside $(0,T)$, let $\eta_h=I_\pi\eta$, and vary a stationary
polygon $p$ by $I_\pi(\eta p)$. On a cell write $u=(t-t_i)/d_i$ and
$\Delta$ for the right endpoint value minus the left. Then
$$
 I_\pi(\eta p)-\eta_hp=u(1-u)\Delta\eta\,\Delta p .
$$
Its derivative pairs to zero with the constant cell velocity. In the
potential term the same difference pairs with the potential gradient through
$d\Phi(|p|)/du$. Integration by parts in $u$ gives
$$
 \int_0^T\!\left[\eta_h|\dot p|^2+\dot\eta_h\,p\cdot\dot p
              -\eta_h b_p\right]dt=R_\pi,\qquad
 |R_\pi|\le hT\|\dot\eta\|_\infty\operatorname{osc}\Phi,               \tag{7}
$$
where $b_p=p\cdot\nabla\Phi(|p|)$ equals $rg(r)$ at regular radii and is
taken as zero at the centre. Indeed the error on a cell is
$d_i\Delta\eta\int_0^1u(1-u)d\Phi(|p|)/du\,du$. The radial distance is
monotone on at most two parts of a straight chord and $\Phi$ is absolutely
continuous in radius down to zero, which justifies this integration also
for a chord through zero. To justify the variation itself there, the
perturbed chord at $u$ equals
$$
 (1+\varepsilon\eta_h(u))\,
 p\!\left(\frac{u(1+\varepsilon\eta(t_{i+1}))}{1+\varepsilon\eta_h(u)}\right)
$$
in the local cell coordinate. This is a smooth reparametrization fixing
both ends followed by radial scaling. After changing variables, the
radial derivative is bounded by a constant times $\sup_r rg(r)$, and
the Jacobian differentiates against the bounded potential. A constant
central edge contributes zero. The exact orbit obeys (7) with $\eta$ and zero remainder
by the product rule, with zero boundary terms at central passages.

For either sequence of paths, extract weak-star limits $k$ of $|\dot p|^2$
and $b_0$ of $b_p$ in $L^\infty$, using $q$ in place of $p$ for the
exact path. The squared speed is bounded by hypothesis and $rg(r)$
is bounded and tends to zero at the centre. Hence $b_0=0$ almost
everywhere on $Z$. Since $p\cdot\dot p=(|p|^2)'/2$, (7) gives
$(|x|^2/2)''=k-b_0$ in distributions. The first derivative of
$|x|^2/2$ is thus Lipschitz and vanishes on its zero-radius set $Z$.
A Lipschitz function has derivative zero almost everywhere on each
of its level sets, so $k=0$ almost everywhere on $Z$. Both kinetic
integrals over $Z$ tend to zero. On the complement local convergence
and bounded speeds give convergence in $L^2$ by dominated convergence.
This proves (6) on every extracted sequence. Uniform continuity of the
occupied potential then gives the full action limit.

For a fixed nonradial launch with enclosed mass continuous at positive
radii, the initial data themselves identify the branch. Suppose the
first vertex and first chord velocity tend to the given position and
velocity. Take two nested annuli around the collision-free orbit. The
gravitational field is continuous and bounded by some $A$ on the
outer one. Up to the first exit from the inner annulus the speed bound
keeps even the entire current cell in the outer one for small $h_n$. Summing
the interior vertex equations makes the affine vertex weights add to
one, except on the first and current cells. Thus
the polygon velocity differs from its initial value plus the
time integral of the field along the polygon by at most $2Ah_n$.
Compactness gives the Newton equation in the limit. The
[nonradial uniqueness result](balaban-ode-lesson.md#what-a-nonnegative-spherical-source-supplies)
identifies that limit with the given orbit and rules out a first exit.
This verifies the position hypothesis in (6) on this physical branch.

Outer endpoints alone cannot identify the branch in (6). For instance,
take $\kappa>0$, $M(r)=\kappa r^5/G$ up to $R$ and constant outside. In the core
$\Phi(r)-\Phi(0)=\kappa r^4/4$. Launch a radial orbit from zero to a
turning point below $R$ and back to zero, taking $T$ to be that finite
return time. The zero polygon is stationary for every partition. The
moving orbit has the same endpoints and obeys
$\int|\dot q|^2dt=\kappa\int|q|^4dt$ by integration of
$(q\cdot\dot q)'$. Its action exceeds the zero polygon's by
$m\kappa\int|q|^4dt/4>0$ on every mesh. Both have bounded energy and
speed in the fixed field. This finite difference is between distinct
classical motions.

### What the physical bounds exclude

**Unresolved circles with a fixed speed.** A finite spherical source
can have infinite central potential without any point mass. Fix $R,c>0$
and take $GM(r)=c^2\min(r,R)$. Its inner potential is
$\Phi(r)=c^2[\log(r/R)-1]$. Every inner circle has speed $c$. Let
$h=T/N$ and choose $0<a<\pi/2$. A regular polygon turning by $2a$
at each step is stationary in every interior vertex at radius
$$
 \rho=\frac{ch}{2\sin a}.
$$
To see this, its chord speed is $2\rho\sin a/h$. Its mean potential
per edge is $\Phi(\rho)+c^2(a\cot a-1)$, since
$$
 \int_0^1\tfrac12\log(1-4u(1-u)\sin^2a)\,du=a\cot a-1 .
$$
Reflection about a vertex radius cancels the tangential variations
of the adjacent edges. The radial derivative from those two edges is
the derivative of one edge when both endpoint radii vary together,
by their reflection symmetry. That derivative is
$mh(4\rho\sin^2a/h^2-c^2/\rho)$, giving the stated radius.

The exact circle at this same radius advances by $2\sin a$ per step.
Given any $0<a_0<\pi/2$, choose integers $k_N$ with
$\pi k_N/N\to a_0-\sin a_0$, and solve
$a_N-\sin a_N=\pi k_N/N$. Strict monotonicity gives $a_N\to a_0$.
Start the circle and polygon together. Their terminal angles differ
by $2\pi k_N$, so both outer endpoints coincide. Their speeds equal
$c$ and their positions differ by at most $2\rho\to0$. The ratio of
the time step to the circle's period tends to $\sin a_0/\pi>0$.
The kinetic actions agree exactly. Consequently
$$
 S[p_N]-S[q_N]=mc^2T(1-a_N\cot a_N)
 \longrightarrow mc^2T(1-a_0\cot a_0)>0.                              \tag{8}
$$
The specific orbital energy $c^2[\log(\rho/R)-1/2]$ tends to
$-\infty$ at the fixed zero. The same source permits a resolved sequence
by taking $k_N=1$, for which $a_N\to0$ and the defect tends to zero.
The comparison in (8) uses different winding counts. The actual
sampled circle also retains a defect with the original winding.
Take the circle radius $ch/(2a)$ so that its true sample angles differ
by $2a$. Its chord speed is $c\sin a/a$, and the same edge integral gives
$$
 \frac{S[I_\pi q]-S[q]}{mc^2T}
 =\tfrac12\left[1+(\sin a/a)^2\right]-a\cot a
 =a^2/6+O(a^4).
$$
This is positive for any sufficiently small fixed $a>0$ and tends to
zero as the orbital period is resolved. Both comparisons depend on the
angular resolution and the physical duration.

**Eccentric Kepler orbits at one energy.** The speed hypothesis has
separate content for sampled chords. Use one point mass with
$\mu=GM_\infty$ and fix a semimajor axis $A$. As the eccentricity
$e_K\uparrow1$, write $\ell=A(1-e_K^2)$ and
$r(\nu)=\ell/(1+e_K\cos\nu)$ at true anomaly $\nu$.
All the specific energies equal $-\mu/(2A)$. For any fixed
dimensionless $\lambda>0$, take one cell with endpoints at
$\pm\nu_\ell$, where $\cos\nu_\ell=\exp(-\lambda\sqrt{A/\ell})$.
Write $b_\ell=r(\nu_\ell)\cos\nu_\ell$ for the closest chord radius
and $y_\ell=r(\nu_\ell)\sin\nu_\ell$ for its half-length.
By $r^2\dot\nu=\sqrt{\mu\ell}$ its duration is
$$
 d_\ell=\frac{\ell^{3/2}}{\sqrt\mu}
 \int_{-\nu_\ell}^{\nu_\ell}\frac{ds}{(1+e_K\cos s)^2}
 \sim \frac{4\ell^{3/2}}{3\sqrt\mu}.
$$
The limiting integral is $4/3$ by the substitution $\tan(s/2)$.
Both the exact action on this cell and the chord kinetic action are
$O(m\sqrt{\mu\ell})$, since the orbital radius is at least $\ell/2$
and $y_\ell\sim\ell$. The chord stays clear of zero, but its integrated
potential contribution to the action is
$$
 \frac{m\mu d_\ell}{y_\ell}\operatorname{arsinh}(y_\ell/b_\ell)
 \longrightarrow \frac43m\lambda\sqrt{\mu A}.                         \tag{9}
$$
Indeed $\log(y_\ell/b_\ell)=\lambda\sqrt{A/\ell}+o(1)$.
Place the pericentre inside one fixed physical time interval. Outside
this cell each individual orbit is smooth and collision-free, so its
remaining partition may be made fine enough to give a total absolute
error at most $m\sqrt{\mu\ell}$ there, with mesh at most $d_\ell$.
The full sampled defect has the limit (9). The pericentre speed
diverges. This example tests chord interpolation. It makes no
stationarity claim about the near-central chord.

### Kepler scattering on a uniform time mesh

Can the full action converge while the return angle retains a mesh
dependence? The [scattering calculation](../papers/kepler-verlet-scattering.tex)
([PDF](../out/papers/kepler-verlet-scattering.pdf)) gives such a family
for one fixed point source. It uses velocity Verlet, with the potential
averaged at the two ends of each edge. Equation (6) uses the potential
integrated along the edge.

Here $\ell$ denotes specific angular momentum. At radius $R$ prescribe
an inward velocity with tangential component $\ell/R$ and zero specific
energy in the potential $-k/r$. Put $A=Rk/\ell^2$ and $d=hk^2/\ell^3$
for the physical time step $h$. As $\ell\downarrow0$, one can tune $h$
so that $d$ tends to any sufficiently small positive constant and the
orbit reflects at a vertex. On returning to $R$ the specific energy
is again exactly zero. For the unwrapped angle
$\Theta$, trapezoidal specific action $S_h$ and nodal specific energies
$E_j$, the estimates are
$$
\begin{aligned}
 \Theta-2\arccos(A^{-1}-1)
   &=-5\pi d^2/8+O(d^4+d^2 A^{-7/2}),\\
 S_h-4\sqrt{2kR-\ell^2}
   &=-3\pi\ell d^2/4+O(\ell d^4+\ell d^2 A^{-5/2}),\\
 \max_j |E_j|
   &=\frac{k^2}{\ell^2}\bigl(2d^2+O(d^4+d^2 A^{-4})\bigr).
\end{aligned}
$$
Thus the angle defect survives while the action defect vanishes.
In this small-step family a common bound $|E_j|\le E_*$ would force
$d=O(\ell\sqrt{E_*}/k)$, hence a vanishing angle defect. A uniform
speed bound also excludes these passages since the tangential speed
near periapsis is of order $k/\ell$.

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

With physical speed and energy bounded, concentrating orbits of one
fixed finite spherical source cannot retain a full-action discrepancy
under subdivision. The conclusion now includes the sampled one-step
least actions, the global minimizing polygon and bounded-speed
stationary polygons following their orbital branch. The singular
examples identify the independent physical bounds used in this
closure. The remaining selection question is which dynamics could
require a common positive phase action even on the regular trajectories
where these action differences vanish.
On a regular force tube the residual and Hessian test also identifies a
local orbit directly from the stationary polygon, including the saddle
above. Selecting a physical action unit remains open.
