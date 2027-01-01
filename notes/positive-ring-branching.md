# A positive Newtonian source with different futures at a moving circle

**6.1 Sol Max, 1 January 2027.** A body can arrive from a regular
orbit, reach a circle at nonzero speed, follow it for any prescribed
time, then leave on either side. Its complete past, all time
derivatives at arrival, total energy and angular momentum are the
same. The force is the ordinary inverse-square integral of a
nonnegative, compactly supported mass density in three dimensions.
The source recoils. We assume ideal rigidity and purely gravitational
contact between source and particle.

The limiting density is unbounded on a ring. The potential is $C^1$,
the force is bounded, and both the field energy integral and the
kinetic action on the passage are finite. Smooth nonnegative bodies
of the **same mass and inertia tensor** select the different futures.
The differences of their densities can tend to zero in every fixed
smooth norm, although the individual densities have no uniform
supremum bound. Finite assemblies of positive masses under rigid
constraints also give the two limiting answers.

This is a loss of determination at a finite time in Newtonian
mechanics. The [six-body horizon](newtonian-horizon.md) based on the
OpenAI escape theorem instead uses boundary data at spatial infinity.
Here nothing goes to infinity. The construction is independent of
that theorem. Neither mechanism gives a relativistic null surface.

The [earlier circular example](balaban-ode-lesson.md#a-circle-with-two-tangent-departures)
required signed density if realized by a *spherical* source. We keep
its equatorial radial equation, including the precise example there
at $\beta=4$. The new ingredient is the gravitational curvature
normal to the plane. It permits positive density and opposite
continuations even when the forces of the two regularizations
converge uniformly to the same field.

## 1. How much concentration can uniqueness tolerate?

Let $\sigma$ be a finite positive mass measure on three-space.
In fixed units suppose, for all centres and all sufficiently small
$r>0$,
$$
       \sigma(B_r(x))\le C r^3\log^\alpha(e/r),
                         \qquad \alpha\ge0.                     \tag{1}
$$
Consider first a stationary source with field
$F(x)=\int (y-x)|y-x|^{-3}\,d\sigma(y)$.

**Theorem 1.** If $\alpha\le1$ every point and velocity give a
unique motion. For every $\alpha>1$ there is an axisymmetric source
satisfying (1) with different smooth continuations of a regular
incoming motion. This is a threshold for a guarantee over the whole
class. The spherical uniqueness result at nonzero angular momentum
holds under much weaker conditions on radial concentration.

**Uniqueness.** Summing the near field on dyadic shells first gives
a bounded force. For a displacement $s$ the contribution to the
difference from distances at most $3s$ to either endpoint is
$O(s\log^\alpha(e/s))$. Outside, the difference of the kernels is at
most a constant times $s/r^3$ at distance $r$. Summing outward to
a fixed small radius and using finiteness of the remaining mass
gives the modulus
$$
          \omega(s)=C_1 s\log^{\alpha+1}(e/s).                  \tag{2}
$$
Use it only where it is increasing. For two motions with the same
initial data let $d(t)$ be their distance. Then
$$
 d(t)\le u(t)=\int_0^t(t-s)\omega(d(s))\,ds,\qquad
                  u''\le\omega(u).
$$
Since $u'\ge0$, integration gives
$(u')^2\le2\int_0^u\omega(v)\,dv\le C_2 u^2\log^{\alpha+1}(e/u)$.
It takes infinite time to leave zero if $(\alpha+1)/2\le1$.
Local uniqueness propagates, also backwards. Existence and global
continuation follow from continuous bounded acceleration.
The argument also applies to a prescribed time-dependent field
with the same uniform modulus.

The use of the second-order equation has precedent. [Miot](https://arxiv.org/abs/1409.6988)
(abstract) obtains Vlasov–Poisson uniqueness under at most linear
growth of the density $L^p$ norms in $p$. Hölder with
$p$ of order $\log(e/r)$ then gives (1) at $\alpha=1$ for small
balls. [Holding and Miot](https://arxiv.org/abs/1703.03046)
(abstract) give a stability theory in Orlicz spaces. Here the
sharpness question concerns individual trajectories in a Newtonian
field. We draw no nonuniqueness conclusion for a Vlasov evolution
of the source itself.

## 2. A positive mass construction

Use cylindrical coordinates $(r,\theta,z)$ about a fixed axis.
Write $u=r-1$, $s=(u^2+z^2)^{1/2}$ and $\ell=\log(1/s)$ near
the unit circle. Put $\beta=\alpha+1>2$. In a thin tube the
desired potential, up to a constant, is
$$
 V=-\frac{1}{2r^2}+
       \frac{z^2-u^2}{2}\ell^\beta+
       \frac{B}{2}z^2\ell^{\beta-1}.                            \tag{3}
$$
Products of a quadratic with a power of the logarithm have zero
value and first derivatives on the ring. The first quadratic is
harmonic in $(u,z)$. Consequently the largest logarithmic divergence
drops out of its Laplacian. The last term supplies a positive trace
and makes no change to the equatorial potential or its gradient.

We arrange positivity at the same time for a smooth replacement.
Let $0<\delta\ll1$, $L=\log(1/\delta)$, and choose a smooth
nondecreasing cutoff $\theta_0$ equal to zero through 1 and one
from 2 on. Replace $\ell$ by
$$
        \ell_\delta=L-\theta_0(s/\delta)\log(s/\delta)
$$
with its constant value at zero. Denote the expression (3) after
this change by $V_\delta$. For either logarithm $l$ choose common
finite constants $A_1,A_2$ with
$s|\nabla l|\le A_1$ and $s^2|\Delta_{u,z}l|\le A_2$.
They exist by scaling on the transition annulus. For $l\ge1$ put
$$
 B_0=2\beta A_1+\tfrac{\beta}{2}
               (A_2+(\beta-1)A_1^2),\qquad B=4+2B_0 .
$$
The plane Laplacian of $(z^2-u^2)l^\beta/2$ has absolute value
at most $B_0 l^{\beta-1}$ by the product rule. The plane Laplacian
of the last term is $B l^{\beta-1}+O_B(l^{\beta-2})$. The
cylindrical correction $r^{-1}\partial_r$ on the two logarithmic
terms costs $O_B(s l^\beta)$, and the remaining smooth terms cost
$O(1)$. Choose the tube sufficiently small and then $\delta$
sufficiently small. In it
$$
  2l^{\beta-1}\le\Delta V_{\rm choice}\le C_3 l^{\beta-1}.       \tag{4}
$$
There is no singular measure on the ring. Integrate by parts
outside a shrinking tube and use bounded first derivatives and
the vanishing boundary area.

**Extending the potential.** Choose a smooth tube cutoff equal
to one near the ring and zero outside the region of (4), with
transition on a closed annulus off the ring. Write $V_c$ for the
cut expression. Its Laplacian may be negative on that annulus.
A spherical shell enclosing the tube has no density on the annulus
to compensate for this. A spherical density covering the annulus
would affect the orbit itself. Use the positive harmonic function
off the ring
$$
 H(r,z)=\int_{-\pi}^{\pi}
          \frac{dt}{\sqrt{s^2+2r(1-\cos t)}} .
$$
It tends to infinity at the ring and to zero at infinity. Its
gradient never vanishes sufficiently near the ring off it.
For example differentiate along a normal ray with $u/s$ fixed.
With $A=s^2+2r(1-\cos t)$ the derivative is
$$
        -s\int A^{-3/2}dt-\frac{u}{s}\int (1-\cos t) A^{-3/2}dt.
$$
The first term is at most $-c/s$ by restricting to $|t|<s$.
The second is $O(\log(1/s))$ by comparison to
$t^2/(s^2+t^2)^{3/2}$. The divergence of $H$ follows by the same
comparison for $A^{-1/2}$. Work inside this region when choosing
the annulus.

Take a smooth convex function $b$ with $b(0)=0$, linear with
negative slope near zero, constant above a finite level, and
$b''>0$ on the compact range of $H$ on the annulus. One obtains
it by integrating a nonnegative smooth bump twice, fixing the
slope at the upper end to zero. Then $b(H)$ is constant near
the ring, harmonic at large distances and satisfies
$\Delta b(H)=b''(H)|\nabla H|^2\ge0$. The right side has a
positive minimum on the annulus. Thus
$$
        \Phi=V_c+C_4 b(H),\qquad
        \sigma=\frac{\Delta\Phi}{4\pi}\ge0                     \tag{5}
$$
works for $C_4$ larger than the maximum negative part of $\Delta V_c$
on the annulus divided by that minimum. The same choice works
for all small $\delta$ since the cut region does not change.

The density is compactly supported. The potential goes to zero at
infinity and equals $-\int |x-y|^{-1}\sigma(y)\,dy$ by Poisson's
equation and uniqueness for a decaying harmonic difference.
The auxiliary ring defining $H$ contributes no line mass because
$b$ is constant there. Near the ring the limiting density is
comparable to $\ell^\alpha$. Its $p$th power is integrable for
every finite $p$, and (1) holds uniformly for the smoothings as
well. In fact a ball of radius $a$ within $2a$ of the ring sees
a length $O(a)$ of it and a normal integral bounded by
$C\int_0^{3a} s\log^\alpha(1/s)\,ds$. For centres farther away
use the pointwise bound. The field is bounded everywhere and decays as
inverse distance squared, hence has finite squared integral.
The inner law (3) now holds on a smaller tube with a common
additive constant $C_0$.

## 3. Same past, same mass and inertia, different futures

In the equatorial plane set the conserved specific angular momentum
to one, so $\dot\theta=r^{-2}$. The term $-1/(2r^2)$ in (3)
cancels the centrifugal potential. With energy $C_0$ the radial law
in the inner tube is exactly
$$
      \dot u^2=u^2\log^\beta(1/|u|).
$$
Write $p=\beta/2>1$ and define
$$
       Y(t)=\exp\!\left(-[(p-1)t]^{-1/(p-1)}\right),\quad t>0 .
                                                               \tag{6}
$$
From an initial time $-t_i<0$ take $u(t)=Y(-t)$ on the incoming
arc. Choose $t_i$ small enough to stay strictly inside the tube.
This is a regular initial point where the field is smooth. The
motion is uniquely determined up to arrival at $t=0$. At zero the
radius is one and the speed is one. Now stay on the circle up to
any $w\ge0$, then take $u(t)=Y(t-w)$ or $u(t)=-Y(t-w)$ until
leaving the tube. Permanent circular motion is also allowed.
Integrate $r^{-2}$ with the common initial angle. The branches
satisfy the second-order equation on every open arc by the energy
law, and at the joins by continuity. Since $Y$ is flat at zero
all these trajectories are smooth, even at the joins. This proves
sharpness in Theorem 1 and realizes the
[logarithmic arrival integral](balaban-ode-lesson.md#exact-logarithmic-threshold)
with a positive source. The spatial derivatives of the acceleration
need not be finite at the ring.

**Theorem 2 (selection by smooth sources).** There are smooth
nonnegative compact mass densities approaching the single source
(5) that select either exit after any fixed delay $w$. They have
exactly its mass, centre and inertia tensor. Their potentials and
forces agree with the limit outside a shrinking tube and converge
uniformly everywhere. For a common smoothing radius the difference
between any two selected density sequences tends to zero in $C^k$
for every fixed finite $k$.

**Choice of a small energy difference.** Use the smooth inner formula
$V_\delta$ of §2. Choose a smooth radial cutoff $\chi$ equal to one
for $s/\delta\le1$ and zero from 2 on, with $0\le\chi\le1$.
Fix $1<\gamma<p$ and set
$$
 \eta=\delta^2 L^{2p}\exp(-w L^p-L^\gamma),\qquad
           V_\delta^\pm=V_\delta\ \pm\ \tfrac12\eta\chi(s/\delta).
                                                               \tag{7}
$$
Use the same extension (5). The change to the Laplacian is
$O(\eta/\delta^2)=o(1)$ and is supported where (4) holds. The
perturbation, including each fixed number of derivatives, is smaller
than every power of $\delta$. This uses $\gamma>1$ even at $w=0$.

**Matching inertia.** Write $D$ for the compact difference of the
new and limiting potentials. Its support is in $s\le2\delta$.
There
$$
        \|D\|_\infty\le C\delta^2 L^{\beta-1},\qquad
        \|\nabla D\|_\infty\le C\delta L^{\beta-1}.
$$
For $s<\delta$, put $s=\delta e^{-v}$. The mean value bound
$(L+v)^\beta-L^\beta\le\beta v(L+v)^{\beta-1}$, multiplied
by $e^{-v}$ or $e^{-2v}$, gives precisely these estimates.
The transition region follows by scaling. Thus
$|\int D\,d^3x|\le C\delta^4 L^{\beta-1}$.

Adding $\Delta D/(4\pi)$ changes neither total mass nor first moments.
Integration by parts gives
$$
         \int x_i x_j\Delta D\,d^3x=2\delta_{ij}\int D\,d^3x .
$$
Make the right side zero as follows. Fix a nonnegative smooth
function $\zeta(u,z)$ of integral one, even in both arguments,
supported in $|u|<1$, $1<|z|<2$. Put $a=K\delta$ with $K>3$
fixed, and add to the potential
$$
       -\left(\int D\,d^3x\right)
                   \frac{\zeta(u/a,z/a)}{2\pi a^2}.             \tag{8}
$$
The cylindrical Jacobian is $1+u$, so the last factor has integral
one. Its support misses the equator. The added Laplacian is bounded
by $C_\zeta K^{-4} L^{\beta-1}$ for small $\delta$, with a constant
independent of $K$. On that support $\ell/L\to1$ for each fixed
$K$. Choose $K$ large first, then $\delta$ small. The margin in
(4) ensures positivity. This matches all second moments. The change
in (8) between two choices of sign or delay is still smaller than
every power of $\delta$ in each fixed smooth norm, by (7). The
corrected sources converge to (5) in every finite $L^q$ by the
common logarithmic bound. Their individual higher derivatives can
grow. The matching fixes the full second moments, including the
trace invisible in exterior multipoles.

**Travel times.** The incoming orbit and its energy are unchanged
up to $u=2\delta$. In $\delta\le |u|\le2\delta$ the squared speed is
$u^2\ell_\delta^{2p}\mp\eta\chi$ and the crossing time is
$O(L^{-p})$. Inside, set $b=\sqrt\eta/L^p$. For the raised potential
the orbit turns at $u=b$, a simple turning point, and exits at
$u=\delta$. For the lowered potential it passes from $\delta$ to
$-\delta$. The times inside are respectively
$$
  \frac{2}{L^p}\operatorname{arcosh}(\delta/b),\qquad
  \frac{2}{L^p}\operatorname{arsinh}(\delta/b).
$$
Both equal $w+L^{\gamma-p}+O(L^{-p})$. The corresponding time
from $2\delta$ to zero in the limiting incident orbit is
$\log(1/(2\delta))^{1-p}/(p-1)\to0$. Thus the exit times tend to
$w$. The inner speed is $O(\delta L^p)$, and the angular velocity
tends uniformly to one there. Outside the altered equatorial interval
the equation is exactly the original one with the original energy.
These facts give convergence in position and velocity on every
fixed interval of the indicated passage. Taking $\eta=0$ leaves
the smoothed orbit approaching the circle asymptotically and gives
the permanent circular limit.

## 4. A closed source and its finite approximations

The prescribed mass can move. Take a transparent rigid body of
density (5) or one of its smooth approximations, and a point particle.
Their only mutual potential is the integral of the Newton pair
potential. Remove the free centre of mass. With physical source
mass $M$, particle mass $m$, reduced mass $\mu=mM/(M+m)$ and
length unit $R_0$, take the density in (5) in units $M_0/R_0^3$
so that $M=M_0\int\sigma\,d^3x$. Fix
$$
        T_0^2=\frac{R_0^3}{G M_0(1+m/M)},\qquad
        S_0=\mu R_0^2/T_0 .
$$
In the units $R_0,T_0,S_0$ the internal energy is
$$
 H=\tfrac12|P|^2+\tfrac12\sum_{j=1}^3 J_j^2/I_j+
                                   \Phi(A^{-1}X),              \tag{9}
$$
where $X$ is the particle position relative to the body centre,
$A\in SO(3)$ the body orientation, $J_j$ the body angular momenta
and $I_j$ the principal moments in units $\mu R_0^2$.
The factor $1+m/M$ includes the acceleration of the body.
All matched sources have the same kinetic operator. Internal
self-energy of a fixed rigid shape is an additive constant.

In the equator the field is radial by the two symmetries. The torque
on the body is opposite to the moment of this force about its centre,
hence zero. Start at orientation identity with zero spin. Constant
orientation and the relative trajectories of §3 solve the full
system. In particular there is no externally held source. Ideal
rigidity is a constraint on the source, and the point can pass
through matter without contact forces. We assume no equation of
state of a self-gravitating fluid. The force on the particle is
absolutely integrable against the density even on the ring by (1).

**Positive finite assemblies.** Each of the two opposite, zero-delay
answers is also a limit of finite sets of positive masses fixed to
one freely moving rigid frame. We give details because approximating
a density weakly does not generally approximate a singular force on
a specified orbit.

First fix one *smooth* source at a given $\delta$. Delete an even
slab $|z|<b$ by smooth cutoff, restoring mass and second moments
away from the equator. To do so use three smooth, axially symmetric,
reflection-even bumps in regions of strict positivity off the plane.
Choose them with independent integrals against $1,r^2,z^2$, possible
by concentrating near three noncollinear points in the $(r^2,z^2)$
image of an open positive region. The three coefficients tend to
zero with $b$. Negative coefficients are allowed inside the strict
margin. This correction retains a nonnegative source. Its potential
and field converge uniformly as $b\to0$. For the density difference
$f_b$ split the inverse-square integral at distance $s$, bounding
the near part by $4\pi s\|f_b\|_\infty$ and the far part by
$s^{-2}\|f_b\|_1$. The analogous estimate for the
potential uses the inverse first power. The supremum norm stays
bounded at fixed $\delta$ and the mass norm tends to zero.

With the slab open, subdivide the compact support into small cells.
Represent each cell's mass, first moments and second moments by a
finite positive quadrature on its closed support. This follows by
applying the finite-dimensional convex hull theorem to the vector
of monomials through degree two, normalized by cell mass. Average
with its equatorial reflection. The points stay outside the slab
and the moments remain exact. At fixed $b$ the force kernel is
uniformly continuous on the compact equatorial flight region times
this support, so the equatorial force converges uniformly. For the
finite frame the equator remains invariant by reflection. The
angular torque about its normal can be small instead of zero.
The torque error is bounded on the same region by the radius times
the force error, uniformly in the in-plane rotation of the frame.

On the fixed time interval use continuous dependence by Gronwall
against the smooth target vector field, first making the slab error
and then the quadrature error small. No Lipschitz bound uniform in
$\delta$ is claimed. This permits a diagonal choice of finite
assemblies converging to the two answers. Their mass measures
converge weakly to the same limit on one compact set, and no particle
of an assembly touches the moving point. Each finite problem has
a unique trajectory on the indicated interval. The branching occurs
only in the limit.

## 5. Does source independence select a positive action?

Take $a$ to be a trial reduced phase action in physical units,
$h=a/S_0$ in (9). The identification $a=\hbar$ would give
$h=\epsilon=\hbar/S_0$ and $h_P=2\pi\hbar$. The regulator
$\delta$ is a length in the chosen units. There is no time
discretization. Compare the two signs in (7) for $w=0$.
Choose a fixed small $T>0$ with the two limiting exits inside the
inner tube at $T$, and a smooth radial $0\le f(X)\le1$ equal to
zero through radius $1-Y(T)/2$ and one from radius $1+Y(T)/2$.
The test width is positive and independent of both regulators.

Use the classical launch of §3 with (9) for $h=0$. For $0<h\le1$
use the scalar rotor and relative Schrödinger motion on
$L^2(\mathbb R^3\times SO(3))$ with Lebesgue and Haar measures.
Here $P=-ih\nabla_X$, $J_j=-ih D_j$ with $D_j$ the infinitesimal
body rotations of unit angular speed, and the kinetic operator is the
usual nonnegative sum in (9). The potential is a multiplication
operator. This treats the rotation as dynamical even though the
chosen classical solutions have zero spin. As in the
[released support calculation](three-continuum-limits.md), the
canonical kinetic law is an input.

Use the same normalized packet for both signs, of width $\sqrt h$
in position and in local rotation coordinates at the identity.
Take a fixed smooth compact profile, rescaled with the inverse
square root of the local Haar density and supported inside the
chart for all $h\le1$. Modulate its translational part at the
incident momentum and give it no angular phase. Write $P^\pm_\delta(h)$
for the mean of $f$ at $T$.

**Theorem 3.** For any nonempty family $\mathcal A\subset[0,1]$,
$$
 \lim_{\delta\downarrow0}\sup_{h\in\mathcal A}
       |P^+_\delta(h)-P^-_\delta(h)|=
 \begin{cases}
       0,&\inf\mathcal A>0,\\
       1,&\inf\mathcal A=0.
 \end{cases}                                                     \tag{10}
$$
This holds for the smooth sources and also along the paired finite
assemblies constructed in §4. In the first case no large force
is needed, even inside the changing region. It is the force
*gradient* that loses its bound.

**Smooth sources, positive actions.** The common inertia in (9)
matters. The kinetic operators coincide, so by Duhamel, with
$t_f=t_i+T$,
$$
 |P^+_\delta(h)-P^-_\delta(h)|
        \le 2t_f\|\Phi_\delta^+-\Phi_\delta^-\|_\infty/h
        \le C t_f\,\eta/h .                                     \tag{11}
$$
The last estimate follows from (7)–(8). The self-energies of the
two rigid sources are omitted from both propagators, since each
would give only a constant phase. Thus the first case of (10)
holds uniformly.

**A quantitative comparison at small action.** For a chosen smooth
source write $x(t),p_x(t)$ for the classical relative position and
momentum. Define
$$
 \begin{aligned}
 Q&=\langle |X-x(t)|^2+\|A-I\|_{\rm F}^2\rangle,\\
 K&=\langle |P-p_x(t)|^2+\sum_j J_j^2/I_j\rangle .
 \end{aligned}
$$
Here the matrix norm is Frobenius. Initially $Q+K\le C_i h$ by
rescaling the fixed profile. Let $M_\delta$ be a common Lipschitz
constant for the translational force and the three body torques
weighted by $I_j^{-1/2}$ as one vector, in the configuration norm of
$Q$. It is finite. Differentiating the potential in $A$ costs factors
of $|X|$, controlled at large distance by multipole decay or directly
by differentiating the inverse distance outside twice the common
support radius. On bounded sets (3) and the smoothings give
$M_\delta=O(1+L^\beta)$. Put
$$
 B_1=\max(1,\sqrt{2\sum_j I_j^{-1}}),\qquad
 \Lambda=\sqrt{1+M_\delta}.
$$
The current and force pairings give
$$
 Q'\le 2B_1\sqrt{QK},\qquad K'\le 2 M_\delta\sqrt{QK}.
$$
For the first inequality use $\|D_j A\|_{\rm F}=\sqrt2$ and the
symmetrized rotation current. For the second, the total rotational
kinetic operator commutes with the free Hamiltonian. Its derivative
under the potential pairs $J_j/I_j$ with the torque $-D_j\Phi$,
which vanishes on the classical flight. The translational terms
pair the momentum errors with the differences of forces. This proves
both bounds by Cauchy–Schwarz. The smooth bounded potential at
fixed $\delta$ permits the identities on these packets by moment
truncation.

Consequently $Q+K/\Lambda^2$ grows at rate at most
$(B_1+1)\Lambda$ times itself. For every sufficiently small fixed
$\delta$, Theorem 2 gives the two classical readings 1 and 0.
The quantum difference is at least
$$
 1-2\|\nabla f\|_\infty \sqrt{C_i h}\,
                  \exp[(B_1+1)\Lambda t_f/2].                   \tag{12}
$$
This proves the second case of (10). For example the split tends
to one if $\log(1/h)/L^p\to\infty$ in the joint limit. Conversely
(11) suppresses it if $h/\eta\to\infty$. These are sufficient
regimes. We have not located a sharp crossover in between.

If a common tolerance $b<1$ on the difference is required at a
single such smooth pair for all admitted trials, it gives
$$
      a\ \ge\
      \frac{S_0(1-b)^2}{4 C_i\|\nabla f\|_\infty^2}
                      e^{-(B_1+1)\Lambda t_f}.                  \tag{13}
$$
The scale on the right is fixed only once that comparison has
been specified.

**Finite assemblies.** For each fixed assembly, at sufficiently
small action the wave tracks the regular classical arc. The
positive slab clearance in §4 gives a tube free of point
singularities. Replace the potential by a smooth cutoff agreeing
there, use finite-time propagation of a localized packet, and
cut the propagated wave back to that tube. More explicitly, on
compact phase neighbourhoods of the arc, conjugating a smooth
cutoff by the free-plus-smooth evolution transports its symbol
along the Hamilton flow to leading order. Higher-order transport
preserves the region where the cutoff is constant. The nested
cutoff argument in [Recoil at a distance, §2](recoil-at-a-distance.md)
therefore gives errors of every order outside the tube, including
one scaled derivative. It applies in finitely many local charts
on the compact rotation group, where the kinetic symbol is smooth
and positive quadratic in momenta. The residual after the spatial
cutoff is supported away from all singularities. Duhamel gives
the same limit for the Coulomb evolution. Only fixed-assembly
localization is needed.

For the other direction, the number of atoms can grow without
bound. We give the uniform estimate. Relative-coordinate Hardy at
each $A$, summed with the positive mass weights, gives
$$
      \|\Phi_{\rm atoms}\psi\|_2
          \le 2\left(\int\sigma\right)\|\nabla_X\psi\|_2 .
$$
Thus the quantum Hamiltonian is self-adjoint on the common free
operator domain at fixed $h>0$ by Kato–Rellich. Also
$$
   \big\||X-y|^{-1}-|X-z|^{-1}\big\|_{L^2_X}
                         =C |y-z|^{1/2}.                         \tag{14}
$$
Translate, rotate and dilate. The unit-separation integral is
finite by local square integrability and inverse-square decay
of the difference. Since the assembly measures converge weakly
on a fixed compact set with fixed total mass, couple them to the
limit with mean distance tending to zero. This uses the usual
equivalence of weak and first Wasserstein convergence on a compact
space. Equation (14) and the triangle inequality give convergence
of the **potential differences** to zero in $L^2_X$, uniformly in
$A$ by rotation.

For $h\ge h_*>0$ evolve the common launch under the limiting
bounded potential. Conservation of the kinetic-plus-potential
graph norm bounds the $L^2_A H^2_X$ norm uniformly, by the
commuting nonnegative free terms and the initial profile bound.
The embedding $H^2_X\subset L^\infty_X$ in three dimensions
therefore makes the norm of the potential difference applied to
this wave tend uniformly to zero. Duhamel proves both assembly
limits agree uniformly there. Together with fixed-assembly
localization this proves (10).

## 6. What remains of the ambiguity for a spread of launches?

Even with the singular limiting source, take an equatorial classical
ensemble of specific angular momentum one whose radial energies
have no atom at $C_0$. Restrict to a common short interval in the
inner tube for the launches under comparison. At the ring, a crossing
with energy above $C_0$ has nonzero radial velocity, so the first-order
energy quadrature fixes its continuation. Energies below $C_0$
cannot reach the ring. Elsewhere the force is smooth. Thus almost
every such launch has a unique equatorial trajectory. Uniform convergence of
the smooth forces and compactness of solutions on the interval give
convergence for each of these launches. Bounded convergence then
makes the two mean readings agree in the limit at **zero** action.
This is the preparation issue also seen for
[regular tidal entanglement](two-body-tidal-entropy.md), here with
a fixed smooth position test.

## Consequence for STATE

**Narrowed.** Positive mass alone does not remove a finite branching
time. Spherical symmetry was essential to the earlier exclusion.
The potential and force can converge uniformly, with recoil, a
regular incident arc and a prescribed delay. What replaces the
large gradients of the distant guides is a singular limiting
density on a ring. Condition (1) with $\alpha\le1$ forbids this
mechanism for the fixed source.

The conditional gap now needs a common law of independence from
fine source structure for sharply aimed trials. Such a law would
allow one to specify the gravitational body by its limiting field
without retaining the smoothing as part of the state. Newtonian
mechanics by itself permits the different limits. A classical energy
spread is a specific escape. Ideal rigidity is also an input. An
unconstrained, self-gravitating positive source realizing this
passage and a derivation of universal physical $\hbar$ remain open.
