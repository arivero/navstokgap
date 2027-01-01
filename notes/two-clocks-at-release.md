# Two clocks at release, reproducibility at rest and Newtonian similarity

**6.1 Sol Max, 1 January 2027.** Can a body at rest be sent on the
two flights of the [positive ring](positive-ring-branching.md) by
a mechanism that pays for the launch and keeps the time itself?
Here is one such mechanism. Open the same latch each time. Two
clock coordinates of finite inertia move from their turns. A lead of one
over the other sends the body through the ring. A small lag turns
it back. The two clocks leave a record in the ratio of their final
speeds. The trigger, the forces and the reading rule stay fixed.

The two preparations can have **identical energy**, including the
energy stored for the launch. Their deviations from rest go to zero.
The reaction on the source carries the entire opposite angular
momentum. The disagreement in one bounded reading tends to one
classically. In the canonical wave dynamics it tends to zero at
each fixed positive action. There is also a version with all initial
velocities exactly zero in the classical trials.

The scale of the discrepancy is important. Write $a$ for a trial
reduced action, $T_0$ for the time unit of the whole mechanism,
$E_0$ for its energy unit and $S_0=E_0 T_0$. With $h=a/S_0$ the
power separating the two timing regimes of our cold clock is
$$
     t_*=T_0\sqrt h=\sqrt{\frac{a}{E_0/T_0}} .
$$
A lead or lag $o(t_*)$ gives vanishing contrast. As $h\to0$,
offsets of size $t_*h^{-\alpha}$ with $0<\alpha<1/2$ give full
contrast while tending to zero as a fraction of the flight time.
The estimates leave a logarithmic range unresolved.

This gives a qualification to an axiom of reproducibility. The
fixed-mechanism test selects a gap in the allowed $a$ within
the stated family of classical and canonical trials. Requiring
the same **fractional** tolerance under all mechanical similarities
can fail even at a single universal positive $a$. With zero total angular
momentum an **absolute** preparation tolerance instead depends
on $a/T_0$. Equal-density copies keep $T_0$ fixed. Even copies
with a common finite store of energy can lose reproducibility if
they are allowed arbitrarily long durations.

The mechanism is a model of analytical mechanics. The gravitational
source is an ideally rigid positive density, singular on a ring.
The launcher adds designed smooth potentials and internal scalar
degrees of freedom. We allow preparation on a support and its
removal once without an impulse. All motion from that instant,
including the production of the impulse and the timing of the
reading, is autonomous. We do not derive a latch, a heat bath or a
complete material model from pairwise gravity.

## 1. Mathematical time, measured time and similar motions

In the Scholium to the Definitions Newton distinguishes duration
from its sensible measures by motion. In discussing the correction
of common time he allows that there may be no exactly equable
measuring motion. He mentions pendulum clocks and eclipses of the
satellites of Jupiter. See [Definitions, Scholium, pp. 77–79](https://www.gutenberg.org/files/76404/76404-h/76404-h.htm#Page_77)
(Motte translation, Chittenden edition, 1846, passage).

There is a separate, quantitative question. Which motions stay
alike when the bodies and the times are scaled together?
[Book I, Lemma X, Corollaries 1–5](https://www.gutenberg.org/files/76404/76404-h/76404-h.htm#Page_99)
compares initial departures with forces and squared times.
[Book I, Proposition LXXII and Corollaries 1 and 3](https://www.gutenberg.org/files/76404/76404-h/76404-h.htm#Page_220)
gives equal circular periods at corresponding radii of similar
equally attracting spheres, and compares attractions of similar
solids of equal density. [Book II, Proposition XXXII](https://www.gutenberg.org/files/76404/76404-h/76404-h.htm#Page_323)
specifies corresponding particle motions in proportional times
and an accelerative force scaling as speed squared divided by
length (same edition, passages). Its contact and similarity
hypotheses matter. It supplies no general uniqueness theorem for
singular force gradients.

Here $t$ is the mathematical parameter. The clocks are two positions
$s,z$ with equations of motion, including the forces used to
compare them. A duration is represented on a specified arc by
distance divided by a calibrated rate. Elsewhere in the same
mechanism that rule can be wrong. We will compute the correction.
These are modern uses of the distinction. The rest axiom and the
quantum conclusions are ours.

## 2. A closed launch after one common opening

Use the [relative mechanical units of the ring, §4](positive-ring-branching.md).
With length unit $R_0$, source mass $M$, particle mass $m$,
reduced mass $\mu=mM/(M+m)$ and the source mass unit $M_0$,
$$
 T_0^2=\frac{R_0^3}{G M_0(1+m/M)},\qquad
 v_0=R_0/T_0,\qquad
 E_0=\mu v_0^2,\qquad S_0=\mu R_0^2/T_0 .
                                                               \tag{1}
$$
The identification $a=\hbar$ would give $h=\epsilon=\hbar/S_0$,
$h_P=2\pi\hbar$. Timing offsets below are durations, independent
of a time mesh. Work in the dimensionless variables until §8.

After removing centre-of-mass motion let $X$ be particle position
relative to the source, $A\in SO(3)$ the marked body orientation,
$Y=A^{-1}X$ and $J$ the angular momentum in body axes. The mark
allows the launcher to exert a torque about the symmetry axis even
though gravity is insensitive to the mark. Use principal moments
$I_1=I_2$, $I_3$, in units $\mu R_0^2$. Choose
$\min I_j>1/3$, possible by taking $m/M$ sufficiently small at
fixed shape. There is no infinite mass limit.

For the clocks take two internal translation coordinates with unit
generalized masses and momenta $p_s,p_z$. They are scalars under
space rotations. The model assigns no separate orbital angular
momentum to these modes. Its kinetic energy and released Hamiltonian
are
$$
 \begin{aligned}
 K&=\tfrac12\big(|P|^2+\sum_j J_j^2/I_j+p_s^2+p_z^2\big),\\
 H&=K+\Phi(Y)+U(s,Y)+Z(z)+V_{\rm adj}(s,z,Y)+V_g(s,Y).
 \end{aligned}                                                    \tag{2}
$$
Here $P$ is conjugate to $X$. All couplings depend on internal
coordinates. Restoring a free common centre gives conserved linear
momentum. Simultaneous rotation of $X,A$ gives conserved total
angular momentum. The source feels the torque opposite to the
moment of the relative force. There is no prescribed function of
time in (2). The scalar modes, as in the
[autonomous clock comparison](autonomous-finite-readout.md), are
ideal generalized coordinates with a positive kinetic energy.
Gravitational cross forces between parts of a literal clock are
not part of this model.

The only nonsmooth force gradient is in $\Phi$. In the equator put
$r=|Y|$, $u=r-1$, $\ell(v)=\log(1/v)$ for small $v>0$.
With specific orbital angular momentum one, the radial effective
potential in a thin annulus is
$$
    \Phi(r,0)+\frac{1}{2r^2}
       =C_0-\frac12 u^2\ell(|u|)^{2p},\qquad p>1 .             \tag{3}
$$
Use the actual three-dimensional potential of
[the positive source, equations (3)–(5)](positive-ring-branching.md).
Its force is bounded, its density diverges near the ring, and its
spatial potential is $C^1$. The incident critical solution
has $u=Y_0(t_c-t)$ before arrival at $t_c$, with
$$
       Y_0(v)=\exp(-[(p-1)v]^{-1/(p-1)}) .
$$
Choose a short regular terminal piece of this incoming trajectory.
All launch and adjustment forces will have finished before it
reaches the ring.

**Two equal clock motions before the comparison.** Choose a smooth
path $S(t)$ for $t\ge0$, equal to $t^2/2$ near zero, with
$0<S'\le1$ thereafter and $S(t)=t-b$ after a short acceleration.
For example smoothly change the velocity from $t$ to 1 between
$t=1/4$ and $1/2$ by convex interpolation. Define
$$
             Z(S(t))=(1-S'(t)^2)/2 .
$$
This defines a smooth bounded potential on the positive ray, equal
to $1/2-z$ near zero and zero beyond the ramp. Extend it smoothly
and boundedly to the left, nonnegative with bounded derivatives.
Thus an initially resting clock rolls off a finite store of energy.
On the ramp its reading requires the inverse $S^{-1}$, near the
turning point $t=\sqrt{2z}$ on the outgoing leg. In free flight a
unit of distance marks one unit of time.

**Launching the orbit and taking the torque.** The following
construction fixes $U$ once. Choose a smooth equatorial path
$x(t)$ initially constant at $x_0$, then coinciding on a final
open interval with the ordinary incoming critical orbit, well
before $t_c$. Keep it inside the smooth outer part of the tube.
One may interpolate its radius with a smooth cutoff there and set
its polar angle derivative to $j(t)/r(t)^2$ with $j$ increasing
smoothly from 0 to 1. Fix the final angular origin by integration.
Start after the clocks have reached unit speed. Choose the source
orientation $A_c$ as rotation around axis 3 with initial value
identity and angular velocity $-j/I_3$. Thus the total angular
momentum is zero. Define
$$
 \begin{aligned}
 y&=A_c^{-1}x,\qquad N=-A_c^{-1}\ddot x-\nabla\Phi(y),\\
 D&=C_0+1/(2I_3)+1/2,\\
 u_0&=D-\Phi(y)-\tfrac12|\dot x|^2-j^2/(2I_3)-S'^2/2 .
 \end{aligned}
$$
As functions of $s=S(t)$ prescribe
$$
             U(s,Y)=u_0(s)+N(s)\cdot(Y-y(s))                    \tag{4}
$$
near the path. Cut the linear part off smoothly in $Y$ outside
a fixed ball, keeping all path values and first derivatives.
The path is stationary near the initial turn, so only $u_0$
varies there, with slope $-1$ in $s$. Both $u_0,N$ vanish on the
final open interval by (3), the orbital equation and energy.
Set $U=0$ thereafter. Extend to negative $s$ smoothly and boundedly,
preserving $U(s,Y)=U(0,Y)-s$ near zero for all $Y$.
All derivatives of this auxiliary potential are bounded.

Equation (4) gives the required relative acceleration. The body
torque gives exactly $-j'$ in axis 3 with no transverse component.
The sum of orbital, rotational and $s$ energies including $U$
equals $D$ throughout. Differentiating, the first two equations
give $S'(S''+\partial_s U)=0$, which also fixes the clock equation
by continuity at the start. Thus the variable rate and exchanged
energy have been included. This realizes the motion under (2)
before $V_{\rm adj},V_g$ act. On the final part of the launch, $s$ and
$z$ coast and the source spins with $J_3=-1$.

**What is released.** Let $W(Y)$ equal
$$
  \Phi(Y)-\Phi(x_0)-\nabla\Phi(x_0)\cdot(Y-x_0)+k|Y-x_0|^2 .
$$
Take $k$ one larger than the supremum of the absolute Taylor
remainder divided by $|Y-x_0|^2$. This is finite by local smoothness
and global boundedness. As in the
[minimum-energy preparation](finite-data-for-a-finite-flight.md),
$|Y-x_0|^2\le W\le(2k-1)|Y-x_0|^2$. The held Hamiltonian, with
its minimum potential set to zero, is
$$
                H_{\rm hold}=K+W(Y)+(s^2+z^2)/2 .               \tag{5}
$$
It imposes no absolute orientation. For the common initial opening
we replace (5) by (2), keeping all positions and momenta. This is
a release of constraints and stored energy. For example
the latch potential is the difference of the two potentials, plus
a constant making it zero on the resting configuration. There it
balances the two unit starting forces and gives no impulse when
removed. The additive energy can be set so the two potentials
agree there. Away from the minimum the work of switching must be
included if the latch itself is modelled. We assume this one
initial operation. No timing reference or applied impulse after
opening is needed.

## 3. From an offset of the clocks to opposite exits

Vary only the initial data of the reference clock $z$. For small
signed $\tau$, take the point of its free clock motion at signed
time $\tau$ from the turn. Initially
$$
     z=\tau^2/2,\qquad p_z=\tau,\qquad p_z^2/2+Z(z)=1/2 .
$$
The rest of the system has exactly its resting data. At $\tau$
and $-\tau$ the held energies are equal, with excess
$\tau^2/2+\tau^4/8$. The running energies are equal even to the
one at $\tau=0$. On the coasting segment before the clocks interact
their **observable** difference is exactly $z-s=\tau$.
The time translation here specifies two initial states of one
degree of freedom, with the same opening event. It can equivalently
be specified by the displayed position and velocity.

Take a nonnegative nonzero smooth $g$ of compact support on a
short interval of $s$ in the regular inward segment after (4)
has ended. Write $r_*(s)=|x(s+b)|$ there. Choose
$$
      V_{\rm adj}=\kappa g(s)\,w(z-s)\,[R(Y)-r_*(s)],           \tag{6}
$$
where $w$ is a bounded smooth version of the identity near zero
and $R$ a bounded smooth radial function equal to $|Y|$ on the
tube of the passage. Take bounded derivatives and make $R$
constant at large radii. The number $\kappa>0$ will be small and
**fixed**. The gate $V_g$ acts later.

On the nominal path both linear factors vanish, so (6) and all
its first derivatives vanish. On all nearby equatorial paths
the perturbation is radial. Thus the orbital angular momentum
remains exactly one, the body spin remains $-1$ and the motion
is still planar. During the pulse, with the cutoffs inactive,
$$
 \dot p_z=-\kappa g(s)(r-r_*),\qquad
 \dot p_s=-\kappa g'(s)(z-s)(r-r_*)+
     \kappa g(s)[r-r_*+(z-s)r_*'] .                             \tag{7}
$$
These are the reactions on the clocks. For the orbital energy
$E_{\rm orb}=|P|^2/2+\Phi(Y)$ one has
$\dot E_{\rm orb}=-\kappa g(s)(z-s)\dot r$ on these paths.

Let $d=E_{\rm orb}-C_0$ after the pulse. On a fixed regular
time interval enclosing the pulse, ordinary smooth dependence
on $\kappa,\tau$ applies. At $\kappa=0$ the difference is
$\tau$ throughout. Differentiating the work integral gives
$$
 \begin{aligned}
 d(\tau)&=c_\kappa\tau+O_\kappa(\tau^2),\\
 c_\kappa&=\kappa\int g(s)(-r_*'(s))\,ds+O(\kappa^2)>0 .
 \end{aligned}                                                    \tag{8}
$$
The compact pulse and transverse clock motion allow fixed time
endpoints for differentiation. Fix $\kappa$ so the remainder
is less than half the leading term. In particular $|d|\asymp|\tau|$.
The first variations of $s,z$ from their pre-pulse coasts are
$O(\kappa|\tau|)$ by (7) and smooth dependence. After the pulse,
before the gate, conservation gives exactly
$$
                 \tfrac12(p_s^2+p_z^2)=1-d .                   \tag{9}
$$
Thus the energy transferred to the orbit is of first order in
the offset, even though its cost above held rest is quadratic.
The finite store pays the difference. Ignoring the reaction would
violate (9).

**Exact initial rest is possible as well.** Instead start $z=\lambda$
with zero velocity, all other velocities zero. At the end of the
ramp $p_z=\sqrt{1-2\lambda}$. The variation
$\partial_\lambda z(t)|_0$ on the coasting interval is therefore
affine with slope $-1$. Choose the support of $g$ away from its
at most one zero. The first variation of $d$ is then the integral
in (8) with this affine factor inserted, times $\kappa$, up to
$O(\kappa^2)$. It is nonzero for the same sufficiently small
choice of $\kappa$. The signs of $\lambda$ give the two exits.
The held excess is $\lambda^2/2$ and in this variant the running
energies differ by $2|\lambda|$. We use the equal-energy timing
pair for the remaining estimates.

**At the circle.** The incoming data after (6) approach the
critical orbit at a regular point. From there the radial speeds
are
$$
        \sqrt{u^2\ell(|u|)^{2p}+2d}.
$$
The higher energy crosses and the lower turns. For $d>0$ the time
integral is dominated by the integrable critical reciprocal speed.
For $d<0$ set $a_b\ell(a_b)^p=\sqrt{2|d|}$ on the small branch.
The round trip from $2a_b$ to the turning radius offset $a_b$
costs $O(\ell(a_b)^{-p})$. The reciprocal speed beyond $2a_b$
is at most twice the critical one. These are the
[one-sided estimates](finite-data-for-a-finite-flight.md#a-single-fixed-positive-source)
with a smoothly varying initial endpoint, which adds $O(|\tau|)$
to the incoming time. Hence on every sufficiently short closed
interval strictly after $t_c$, within the tube, the ungated radii
approach
$$
        1-Y_0(t-t_c)\quad(\tau>0),\qquad
        1+Y_0(t-t_c)\quad(\tau<0).                              \tag{10}
$$
They do so uniformly by monotonicity and continuity of the limiting
quadratures. Both limits have the same past.

## 4. A mark that the clocks keep

Choose an interval $[t_1,t_2]$ strictly inside the interval of
(10). Fix a smooth radial $0\le f(Y)\le1$ equal to zero on a
neighbourhood of the inner radii there and one on a neighbourhood
of the outer radii. Take it constant outside a compact annulus
on each side. Use
$$
       V_g=\tfrac38 B(s) f(Y) ,                                 \tag{11}
$$
where the smooth increasing step $B$ goes from zero to one on
$[s_g,s_g+\Delta]$. Choose $s_g+b$ in the first third of
$[t_1,t_2]$ with a strict margin from $t_1$, and
$0<\Delta<(t_2-t_1)/10$. The gate is fixed before $\tau$ varies.

For small nonzero offsets the clocks arrive within $O(|\tau|)$
of their nominal times. During the comparison $f$ is on a plateau
and exerts no force on the reference orbit. The inner case has
free clock motion. On the outer plateau $p_s$ decreases according
to $p_s^2=p_{s,\rm in}^2-3B/4$. The speed stays above $2/5$,
so the ramp ends before $t_2$. This proves consistency of the
plateau calculation by following the ungated orbit until the
ramp is over. Even at zero limiting offset the duration of a
ramp which starts at unit speed is
$$
          \int_{s_g}^{s_g+\Delta}
               \frac{ds}{\sqrt{1-3B(s)f/4}} .                   \tag{12}
$$
Distance alone undercounts the duration on the outer branch.
The energy $3/8$ goes into the gate potential and the reaction
changes the clock's rate. The reference clock $z$ supplies an
independent length comparison after (6).

Write $(v_s,v_z)$ for the outgoing clock speeds. After the ramp
both are constant, since all subsequent potentials are independent
of both readings along this motion. Then
$$
 \lim_{\tau\downarrow0}\frac{v_s(\tau)}{v_z(\tau)}=1,\qquad
 \lim_{\tau\downarrow0}\frac{v_s(-\tau)}{v_z(-\tau)}=\tfrac12.    \tag{13}
$$
The record is whether the ratio is below $3/4$. Equivalently
compare the two travel distances late enough, using
$s-3z/4$ at a common instant. Its sign is fixed on each branch
after a common finite time. This is a relative motion of the
clocks, invariant under an additive change of the mathematical
time origin. The exact critical release can wait on the circle
at least until the gate acts. The two nearby motions and their
marks are fixed without a rule at the critical state.

## 5. The size of an error through the passage

We need control with the source spinning and with no initial
absolute direction assigned. Use $P=-ih\nabla_X$, $J_j=-ihD_j$
for body rotation derivatives on $SO(3)$ and ordinary scaled
momenta for $s,z$. Use normalized Haar measure and Lebesgue
measure on the translation variables. The kinetic energy has its
nonnegative self-adjoint realization. The running potential is
bounded with bounded continuous first derivatives in all the
kinetic directions. In particular the torque is bounded because
the gravitational field decays at large distance and the other
nonconstant spatial profiles are cut off. Hence (2) is self-adjoint
on the free domain. Use (5) with its confining form domain.

Set $V=A^{-1}P$ and compare $(Y,s,z;V,p_s,p_z,J)$ to the body
coordinates of one noncritical reference flight, denoted by lower
case or a subscript $c$. Differences below are from that reference.
Put
$$
 \begin{aligned}
 Q&=\langle|\delta Y|^2+|\delta s|^2+|\delta z|^2\rangle,\\
 K_e&=\langle|\delta V|^2+|\delta p_s|^2+|\delta p_z|^2+
                                     |I^{-1/2}\delta J|^2\rangle .
 \end{aligned}
$$
Here $I$ denotes the diagonal inertia matrix. The same expressions
work for classical laws. Measuring errors in the rotating frame
avoids localizing the overall orientation of a free assembly.

Let $F$ be minus the body-coordinate gradient in $Y$ of the whole
potential, $F_s,F_z$ the clock forces. The torque is $-Y\times F$.
For deviations $w=(\delta Y,\delta s,\delta z)$ define
$$
       D_y w=(\delta Y,\delta s,\delta z,
                              -I^{-1/2}(y\times\delta Y)).
$$
Write $k_e=(\delta V,\delta p_s,\delta p_z,I^{-1/2}\delta J)$
and use real parts of inner products in expectations. Then
$$
 \begin{aligned}
  Q'/2 &=\operatorname{Re}\langle k_e,D_y w\rangle,\\
  K_e'/2 &=\operatorname{Re}\langle k_e,D_y(\delta F,\delta F_s,\delta F_z)\rangle
                              +O(K_e+\sqrt{QK_e}).
 \end{aligned}                                                    \tag{14}
$$

To see the frame terms, classically $\dot Y=V-\Omega\times Y$,
$\dot V=F-\Omega\times V$, $\Omega=I^{-1}J$. In the squared
position error only $-\delta\Omega\times y$ survives from rotation.
In the velocity error the surviving term is
$-\delta\Omega\times V_c$, at cost $O(K_e)$. The free rotor
preserves the weighted spin error apart from the time derivatives
of the reference since $J_c$ is axial and $I_1=I_2$. In the torque
difference the part $-\delta Y\times F$ costs $O(\sqrt{QK_e})$.
Reference speeds and forces are bounded uniformly for the short
flights used here.

For waves the frame terms are symmetrized products. Expanding
the squared errors first uses $|Y|^2=|X|^2$, $|V|^2=|P|^2$,
which commute with the free rotor, and $J_3$ commuting with
its energy. Only the linear cross terms need differentiating
against the rotating frame. This gives exactly the real pairings
in (14) with the same bounds. One may truncate position moments
and smooth the potential in $C^1$, including the body derivatives.
Against the unchanged reference, a uniform force and torque
error $\eta$ adds $O(\eta\sqrt{K_e})$ to the second inequality.
Integrate first for a fixed noncritical arc and fixed $h>0$,
then use norm convergence by bounded-potential Duhamel and lower
semicontinuity of the squared forms. The moment calculation
therefore needs no uniform bound on the Hessian at the ring.

### Why the exponent of the error matters

A finite Lipschitz bound relative to each crossing would suffice
for a sequential limit. For the timing scale we need its leading
coefficient. The radial instability, the vertical restoring force
and the reaction torque must be combined before estimating norms.

**Proposition 1.** At a fixed time $t_f$ just past the completed
gate, still inside the short interval of (10), there are constants
$C,m_*>0$ independent of $h,\tau$ such that
$$
      (Q+K_e)(t_f)\le C\,
        \frac{(1+|\log |d||)^{m_*}}{|d|^2}\,(Q+K_e)(0).
                                                               \tag{15}
$$
This applies with either sign of $d=d(\tau)\ne0$. At the end of
the adjustment pulse, before approaching the ring, the corresponding
factor is bounded independently of $d$.

**Secant estimate.** At the reference point write $a=|u|>0$
temporarily for the radial offset, $L=\ell(a)$, and use the
radial, azimuthal and vertical axes there. For every comparison
point there exists $0\le\theta\le1$ such that, with $q=2p$,
$$
  (\delta F,\delta F_s,\delta F_z)
      =\theta L^q\,(\delta Y_r,0,-\delta Y_3,0,0)
                                   +O(L^{q-1})|w| .             \tag{16}
$$
This is a pointwise vector bound on multiplication functions. To
verify it, write $n=(r-1,Y_3)$ in cylindrical coordinates. In
the normal plane the singular part of the force is
$$
       (n_1,-n_2)\ell(|n|)^q+R(n),
 \quad |R(n)|\le C|n|\ell(|n|)^{q-1},\quad
 |\nabla R(n)|\le C\ell(|n|)^{q-1}.
$$
These are direct derivatives of the two logarithmic terms of the
source potential. The smooth terms and the gates have bounded
derivatives in the tube. For $n,n_c$ let $m$ and $M$ be the
smaller and larger norm. In the leading difference use the common
logarithm $\ell(M)$, so $\theta=(\ell(M)/L)^q$. The error is
bounded by
$$
       m\,|\ell(m)^q-\ell(M)^q|
                      \le C_q (M-m)\ell(M)^{q-1}.
$$
For $m>0$ put $m/M=e^{-v}$ and bound
$e^{-v}v(1+v)^{q-1}/(1-e^{-v})$ on the positive ray.
The case $m=0$ follows by continuity. For the remainder use its
derivative when $|n-n_c|<M/2$, and the two value estimates otherwise.
If $|w|\le 1/L$ and $L$ is large, passing to the reference frame
changes the radial difference by $O(|w|^2)$ and rotates the force
direction by $O(|w|)$. The force is bounded, so both costs fit
(16). For $|w|>1/L$ use boundedness of the entire force and
$\theta=0$. Away from the ring use a bounded relative constant
as in [the fixed-field estimate](finite-data-for-a-finite-flight.md#crossing-the-nonsmooth-ring-with-recoil).

**Growth.** Let $a_b\ell(a_b)^p=\sqrt{2|d|}$ for either sign,
$L_b=\ell(a_b)$. Use
$\Lambda=\ell(\max(|u|,a_b))^p$ on the two small radial legs.
Continue it boundedly, with bounded total log variation, in the
regular parts. Put $D=Q+K_e/\Lambda^2$. Away from $|u|<2a_b$
on the legs, $\Lambda=L^p$. In the pairing for $D'$ the leading
map on $w$ is $D_y$ applied after multiplication by
$$
        \operatorname{diag}(1+\theta,1,1-\theta,1,1).
$$
Its norm is at most 2. Indeed the radial direction costs no
torque, and on the two transverse directions the multiplier from
$D_y$ is at most $\sqrt{1+r^2/\min I_j}<2$ close enough to the
circle. The images of radial, azimuthal and vertical vectors are
orthogonal because the top is axially symmetric. Using
$2\sqrt{QK_e}\le\Lambda D$ in (14) now gives
$$
 D'\le\left(2\Lambda+C\Lambda/L+C+
                      2|(\log\Lambda)'|\right)D .               \tag{17}
$$
In particular the coefficient 2 has not been multiplied by a
second independent estimate of the reaction.

On each of these outer legs,
$$
 \int\Lambda\,dt\le L_b+O(1),\qquad
 \int\Lambda/L\,dt\le\log L_b+O(1).
$$
Put $v=|u|$. The measures are $dv/v$ and $dv/(v\ell(v))$,
each multiplied by $(1\pm [a_b L_b^p/(v\ell(v)^p)]^2)^{-1/2}$.
The logarithmic slope of $v\ell(v)^p$ is at least $1/2$ on the
chosen tube. For $v\ge2a_b$ the squared ratio is at most $a_b/v$,
so the correction to either integral is bounded.

In the inner region use the crude coefficient
$C(\Lambda+1+\ell(|u|)^{2p}/\Lambda)$ in addition to the variation
term. On a turn the time is $O(L_b^{-p})$ and $|u|\ge a_b$.
On a crossing, $\Lambda\asymp L_b^p$ and
$dt\le |du|/(a_b L_b^p)$. Finiteness of
$\int_0^2(1+\log^+(1/v))^{2p}\,dv$ bounds the resulting integral
uniformly. The singular instant itself has zero measure. The total
variation of $\log\Lambda$ on the two legs is at most
$2p\log L_b+O(1)$. Thus the logarithm of the gain is bounded by
$4L_b+O(1+\log L_b)$. Since
$e^{4L_b}=L_b^{4p}/(4d^2)$ and $L_b=O(1+|\log |d||)$, this proves
(15). For example if the integrated remainder after $4L_b$ is
bounded by $C_1+C_2\log L_b$, one can take $m_*=4p+C_2$.
All other parts of the chosen flights lie in fixed regular
neighbourhoods and cost bounded factors. For classical data
coinciding initially with the reference, (14)–(17) also prove
uniqueness through the transverse crossing, without imposing
planarity on competitors.

## 6. A physical output and the action test

The held ground energy $m_h$ of (5) obeys $0\le m_h\le C_0' h$
for $0<h\le1$. For a trial state use a smooth packet of width
$\sqrt h$ around the rest configuration in regular coordinates.
The upper quadratic estimate for $W$ and the scaled kinetic energy
give the bound. The ground state is simple by positivity improvement
on the connected configuration manifold. The confining bound in
(5) and compactness of the rotations give compact resolvent. The
gap above this ground is bounded below on every closed positive
band by the common form domain and min–max comparison of kinetic
coefficients. The positive ground vector is invariant under
simultaneous rotations. It selects no direction in space.

The $z$ factor is the oscillator ground
$\phi_h(z)=(\pi h)^{-1/4}\exp(-z^2/(2h))$. Act on that factor alone
by the time shift $\exp(-i\tau H_z/h)$, where
$H_z=p_z^2/2+Z(z)$, before using (2). Write the resulting initial
vector $\psi_{h,\tau}$. This is a specification of clock phase.
Its classical data are the signed turn data of §3. Since the
unshifted state is real, the two opposite shifts are conjugates
on that factor and have equal held and running mean energies. All
potentials are real and contain only positions.

The excess held energy is at most $C\tau^2$ uniformly for
$0<h\le1$. Write $G_z=z^2/2-Z(z)$. Along the clock motion the
held oscillator energy differs from the mean of $G_z$ by a
constant. Its derivative at zero vanishes by reality of the
ground state. Its second derivative is
$$
 \left\langle p_z G_z'' p_z-\frac{h^2}{4}G_z^{(4)}
                             -G_z'Z'\right\rangle .
$$
This follows by two commutations with $H_z$. It is uniformly
bounded on the small shift interval by the bounded derivatives
of $Z$ and the position and momentum second moments. Those
are bounded by the oscillator input and bounded acceleration.
The other factors have errors $O(h)$ in (14) at time zero by
(5) and the upper bound on $m_h$. The shifted
clock has mean squared deviations $O(h)$ from the shifted classical
centre by the bounded Hessian of $Z$ and the same elementary
current inequality. Hence
$$
             (Q+K_e)(0)\le C h                                  \tag{18}
$$
relative to the signed launch, uniformly in small $\tau$. The
clock readings and the incident orbital momentum have rms error
$O(\sqrt h)$ at the end of the adjustment, by (14).

One can compare the incident energy itself at finite resolution.
Choose a smooth bounded $b_0$ equal to the identity over the entire
range of reference kinetic energies and constant at high energies.
Use the bounded self-adjoint observable
$$
      L_{\rm in}=b_0(|P|^2/2)+\Phi(Y).
$$
The three $V_j$ commute with one another and $|V|^2=|P|^2$.
The function $v\mapsto b_0(|v|^2/2)$ and the potential are
Lipschitz. Applying spectral calculus to each term separately
and adding the two norm errors gives
$\|(L_{\rm in}-C_0-d)\psi\|\le C\sqrt h$ at this stage.
The spectral probability on the wrong side of $C_0$ is at most
$C h/d^2$. Thus the reaction and the launch error allow the
first-order signal in (8) to survive whenever $h=o(\tau^2)$.
This intermediate comparison requires no measurement on the
flight used for the final record.

**Reading after the gate.** In the region $s,z>S_*$ beyond all
couplings to the clocks, the full operator is
$$
       H_\infty=\tfrac12(p_s^2+p_z^2)+H_{\rm int},
 \qquad H_{\rm int}=K_{\rm orbit+top}+\Phi(Y)+\tfrac38 f(Y).
$$
Take the threshold $S_*$ just beyond the end of the ramp in (11)
and beyond the reference clock's initial acceleration potential.
The launch can be placed late enough on the coasting segment for
this ordering. At $t_f$ the two reference positions are a fixed
positive margin to the right of $S_*$, by making the gate narrow
inside the available time interval. Both reference speeds exceed
$2/5$. The difference $H-H_\infty$ is a bounded multiplication
operator supported where at least one of $s,z$ is at most $S_*$.

For an exact outgoing observable define the wave operator
$$
       \Omega_h=\lim_{t\to\infty}
       e^{itH/h}e^{-itH_\infty/h}\mathbf1_{\{p_s,p_z>0\}}
                                                               \tag{19}
$$
in the strong topology. Its existence on this channel follows
by integrating the derivative on packets with clock momentum
smooth and compact in the open quadrant. Nonstationary phase gives
integrable left tails in either free clock, with the other variables
unitary. Density gives the isometry there. Define the record effect
$$
       B_h=\Omega_h\mathbf1_{\{0<p_s<3p_z/4\}}\Omega_h^* .
                                                               \tag{20}
$$
Only the indicated escaping channel counts as yes. No asymptotic
completeness claim is needed. This is a comparison of the two
outgoing motions. It commutes with the released evolution by the
intertwining identity. Classically use the same eventual outward
speed ratio when both clocks escape freely to the right, and count
all other histories as no.

For clarity, we verify that (20) gives the reading on the flight
at small $h$. At $t_f$ use product cutoffs in the clock positions
and momenta. Take the positions in fixed compact intervals right
of $S_*$ by a margin $b_*>0$, and the momenta in compact intervals
above $v_*>0$, on the chosen side of the ratio threshold. These
intervals can be fixed separately for each branch by (13).
First cut the positions, then the momenta by smooth contractions
equal to one near the reference. The discarded norm is at most
$C\sqrt{Q+K_e}$ by telescoping and spectral calculus.

For either clock the free kernel after these cutoffs contains
$$
     \frac{1}{2\pi h}\int
          e^{i[(s-s')p-tp^2/2]/h}b_1(p)\,dp
$$
on the left region $s\le S_*$ with $s'\ge S_*+b_*$. The absolute
phase derivative before division by $h$ is at least
$s'-s+tv_*$. Integrating by parts $N$ times and using
$t/(s'-s+tv_*)\le1/v_*$ bounds the kernel by
$C_N h^{N-1}(s'-s+tv_*)^{-N}$. The Schur bound costs one power
of the distance. Integrating in $t\ge0$ and dividing by $h$ in
Duhamel gives $O_N(h^{N-2})$ for $N>2$. Thus $\Omega_h$ differs
from the identity on the retained packet by $O(h^\infty)$,
uniformly for the stated cutoffs. The same bound compares its
subsequent motion with free clock flight for every later time.

Consequently, on the two families where (15) and (18) make the
error vanish, (20) agrees in the limit with the sign comparison
of the **positions** at any sufficiently late common instant.
Indeed under free motion $s-3z/4$ gains $t(p_s-3p_z/4)$.
The rms deviation from the reference grows at most linearly
with $t$ with vanishing coefficient, whereas the signed reference
margin grows linearly with slope bounded away from zero. One
can apply this estimate to the original state under $H_\infty$,
using the cutoff norm errors to compare the two evolutions. The
result tolerates a whole late interval without specification of an
exact terminal time. One can replace the sharp speed ratio by a
smooth function equal to one for ratios below $5/8$ and zero
above $7/8$ on the channel. The retained momentum rectangles
fit strictly inside the two plateaus. At late times the same
smoothing is possible on the position comparison. No discontinuity
of a counter at the nominal reading is needed.

## 7. Reproducibility without an imposed launch impulse

Consider the following version of [reproducibility at rest](finite-data-for-a-finite-flight.md).

> With one fixed held mechanism, let the excess mean energy above
> its lowest value tend to zero. After the same opening, the
> probability of one specified record should have a unique limit.

No impulse is specified here. There is one unchanged Hamiltonian
after release. Compare states at the same $h$ with mean held energy
at most $m_h+e$. Classically allow any ordinary evolution through
the recording interval, and any continuation rule agreeing on unique
arcs. Let $\omega_{\mathcal A}(e)$ be the supremum of the absolute
differences of record probabilities over such pairs and over
$h\in\mathcal A\subset[0,1]$, a nonempty family. Use the channel
record (20).

**Theorem 2.** For the fixed mechanism,
$$
       \lim_{e\downarrow0}\omega_{\mathcal A}(e)
       =\begin{cases}
           0,&\inf\mathcal A>0,\\
           1,&\inf\mathcal A=0.
         \end{cases}                                             \tag{21}
$$
This is also true if one compares the two position readings at
the same time sufficiently late in the sense of §6, even taking
the supremum over all such times. Only the channel version assigns
one number without choosing a time.

**Proof.** On a positive band the trace distance from the held
ground state is at most $\sqrt{e/g_*}$ where $g_*>0$ is the
minimum spectral gap of (5) there. This follows by bounding the
weight outside the simple ground state. Two states therefore
differ on any common effect by at most $2\sqrt{e/g_*}$, including
after any common unitary evolution. This gives the first line.

At zero use the two classical releases in §3. They lie under
every positive excess bound for small enough opposite offsets,
and have opposite records. Exact velocities zero with small
initial displacements work as well. If the family approaches
zero through positive $h$, first fix the offsets small enough
for the common excess bound. Then send $h$ to zero inside
the family. Equations (15) and (18) and the outgoing estimate
give opposite answers. This proves (21).

The use of an exact preparation at the bottom of the held well
is optional. At fixed $h>0$ arbitrarily low positive temperatures
approximate the ground state in trace norm, since the confining
quadratic bounds and the compact rotor give finite heat traces.
Their mean energies converge too. The shift of the $z$ factor
preserves convergence of its position and momentum second moments
by the free clock's bounded force and the oscillator energy bound
on the initial thermal tail. Thus one may first choose the offsets
and $h$ and then a strictly positive temperature. Classically
the held Gibbs measure concentrates on $Y=x_0$, the resting clocks
and zero velocities, with the common orientation left free.
This follows in body coordinates by (5) and Gaussian concentration.
At any fixed noncritical offset the reference flight is unique up
to and through the gate by (14)–(17). Closeness there suffices for
the clock record. No assertion about a cooling rate is needed.

**How fine a clock shift can matter?** Denote the absolute record
contrast for the two shifted grounds by $D_h(\tau)$, $\tau>0$.
There are fixed $C,m_*$ and $\tau_0>0$ so that for $0<h\le1$ and
$0<\tau<\tau_0$,
$$
 1-C h\,\tau^{-2}(1+\log(1/\tau))^{m_*}
       \ \le\ D_h(\tau)\ \le\
               \min(1,2C_z\tau/\sqrt h).                       \tag{22}
$$
For the lower bound, the norm errors from the two outgoing
cutoffs are at most $C\sqrt h\,\tau^{-1}
(1+\log(1/\tau))^{m_*/2}$ by (8), (15), (18), plus
$O(h^\infty)$. In each branch the retained vector, after applying
$\Omega_h$, lies fully in the correct range of the projection or
its complement. Square the error in the opposite projection.

For the upper bound apply the spectral theorem to the difference
of the two initial vectors after a scalar phase adjustment, or use
the [unitary path estimate](record-distance-path-length.md).
One may take
$$
 C_z=\sqrt3/4+\|Z'\|_\infty/\sqrt2 ,
 \qquad
 \|(H_z-Z(0))\phi_h\|\le C_z\sqrt h .
$$
Indeed the rms kinetic term is $\sqrt3 h/4$ and the potential
error costs at most $\|Z'\|_\infty\sqrt{h/2}$. The comparison
is independent of the subsequent device. For the indicated Gaussian
and $\tau/\sqrt h\to l<\infty$ the upper limit improves to
$\sqrt{1-e^{-2l^2}}$. Near the turn replace $Z$ by its linear
part. The exact constant-force Gaussians stay inside the linear
region up to $O(h^\infty)$ tails on this time scale. Duhamel
against the linear-growth difference preserves this error.
In the coordinates scaled by $\sqrt h$ the packets then have
common limiting centre in position, momentum offsets $\pm l$
and free shear tending to zero. Their squared overlap tends to
$e^{-2l^2}$. Trace distance bounds every later contrast.

Thus if $\tau=h^\gamma$ with $0<\gamma<1/2$, the contrast tends
to one, while for $\gamma>1/2$ it tends to zero. For any fixed
$0<b<1$ let $\tau_b(h)$ be the infimum of positive shifts giving
contrast at least $b$. For small enough $h$ the set is nonempty
and (22) gives
$$
 \frac{b\sqrt h}{2C_z}\le\tau_b(h)
   \le \sqrt{\frac{C h}{1-b}}\,
                      (1+\log(1/h))^{m_*/2}.
$$
For the upper bound use the right side as the shift, which
eventually lies between $h$ and $\tau_0$. In particular
$\log\tau_b/\log h\to1/2$. At fixed $\tau/\sqrt h$ the overlap
gives only an upper bound on this record. The logarithmic loss
on the separated side is unresolved.

In particular, at one specified sufficiently small $\tau$, a
common requirement $D_h(\tau)\le b_*<1$ implies
$$
            a\ \ge\
       \frac{S_0(1-b_*)\tau^2}
                   {C(1+\log(1/\tau))^{m_*}}.                  \tag{23}
$$
The constants here depend on the constructed profiles. They are
not a calibration of physical $\hbar$. Fixing the clock comparison
in (23) is essential.

## 8. Scalability and the clock correction

Make a physical copy with all lengths multiplied by $\lambda>0$
and all masses by $\nu>0$. Keep $G$ fixed and scale the mechanisms
with the same dimensionless shapes and inertias, including the
latch, openings and clock potentials. This involves scaling the
auxiliary spring energies. Arbitrary fixed laboratory springs would
define a different problem. From (1),
$$
 \frac{T'_0}{T_0}=\sqrt{\lambda^3/\nu},\qquad
 \frac{v'_0}{v_0}=\sqrt{\nu/\lambda},\qquad
 \frac{E'_0}{E_0}=\frac{\nu^2}{\lambda},\qquad
 \frac{S'_0}{S_0}=\sqrt{\nu^3\lambda}.                          \tag{24}
$$
The acceleration factor $\nu/\lambda^2$ is the squared speed
factor divided by the length factor. The same change of scale
applies to the motion of the hands, the work of the launch, the
duration correction (12) and the energy paid at the gate. The
classical speed ratio is invariant. Setting $\nu=\lambda^3$
gives the equal-density law with equal durations. Setting $\nu=1$
gives Kepler's change of time at fixed masses.

The canonical Schrödinger equation in the scaled coordinates has
exactly the same dimensionless Hamiltonian formula with
$h'=a'/S'_0$. The kinetic terms of the rotor and both clocks follow
by scaling momenta as mass times speed and angular momenta as
action. Exact covariance of the equations at a fixed
dimensionless action requires $a'/a=\sqrt{\nu^3\lambda}$ for
$a>0$. Holding the dimensional value of $a$ fixed changes the
dimensionless law. This distinction between units and physical
similarity is also made in [the action scaling note](action-unit-dimensional-selection.md).

**Corollary 3 (a failed scale-independent axiom).** For copies
with $0\le a/S_0\le1$, uniform reproducibility in *fractional*
energy excess and clock offset across the copies holds exactly
when $\inf(a/S_0)>0$, by (21). In particular even with a fixed
positive $a$ it fails along unbounded equal-density enlargements.
Their action factor is $\lambda^5$ while both their time units and
their corresponding classical orbital periods stay fixed in physical
units. More generally, suppose that a fixed positive action is
required to give identical output contrasts on all these copies
for all fractional offsets. Choose an offset so small that its
contrast on the first copy is below $1/2$ by (22). The same
offset on arbitrarily large copies has contrast approaching one.
Thus universal positive action and this exact similarity of
response functions cannot coexist on that unbounded class.

**Absolute timing.** For the two ground-state clock shifts put
$\Delta t=T_0\tau$ (each shift from the turn). Write
$\mathcal P=E_0/T_0$ for the characteristic power and
$\Gamma=\mu/[M_0(1+m/M)]$ for the fixed mass factor. Then
$$
 \mathcal P=\Gamma\,v_0^5/G,\qquad
 t_*=T_0\sqrt h
        =\sqrt{\frac{a}{\mathcal P}}
        =\sqrt{\frac{aG}{\Gamma v_0^5}},\qquad
 D_h\le \min(1,2 C_z|\Delta t|/t_*).                            \tag{25}
$$
These are statements about this timing comparison. The first
identity follows by eliminating $R_0$ from (1). The upper bound
follows from (22). The lower estimate there reaches the same
power up to logarithms. A speed cap $v_0\le v_*$ and an action
floor $a\ge a_*>0$ therefore give one absolute timing tolerance
across similar copies of the clock. In particular with fixed mass
and $\lambda\to\infty$ the fractional scale shrinks as
$\lambda^{-1/4}$, while the absolute scale **grows** as
$\lambda^{5/4}$. At fixed characteristic speed the absolute scale
is unchanged.

For comparison only, writing $a=\hbar$ and $v_*=c$ would put the
Planck time divided by $\sqrt\Gamma$ in the lower bound for
$t_*$. No relativistic dynamics or speed cap has been derived.
The upper estimate concerns a specified clock state and an
operational contrast. It gives no universal shortest interval
of mathematical time. In particular it differs from an orbital
area calibration such as [the swept-area comparison](screened-orbit-action.md).

**An unbounded-power counterexample in absolute units.** There
is even a sequence with fixed $a>0$, both the absolute lead
and the absolute energy excess above held rest tending to zero,
and a full contrast. Take $\nu=\lambda^2$, $\lambda\to\infty$,
and $\tau=\lambda^{-13/8}$ in each copy. Then
$$
 \begin{aligned}
 T'_0&=\lambda^{1/2}T_0,\quad E'_0=\lambda^3 E_0,\quad
          h'=\lambda^{-7/2}h,\\
 |\Delta t'|&=T_0\lambda^{-9/8},\qquad
 E'_{\rm excess}=O(E_0\lambda^{-1/4}),\qquad
             h'/\tau^2=h\lambda^{-1/4}.
 \end{aligned}                                                    \tag{26}
$$
Equation (22) gives the claim, including the logarithmic loss.
This family pays for the gain. Its speed scale grows as
$\lambda^{1/2}$, the stored energy as $\lambda^3$ and the time
unit as $\lambda^{1/2}$. It violates a uniform speed or power
bound. It is not a counterexample to fixed-system reproducibility.

## 9. How much does rest cost in physical energy?

Consider preparations with **zero total angular momentum** in
the centre-of-mass frame. This is the conserved sector of both
launches. In the wave problem require support on the invariant
vectors for simultaneous rotations, a stronger condition than
rotational invariance of a density matrix. It requires no chosen
axis in space. Write $\mathcal E$ for the excess mean energy
above held rest in physical units.

**Theorem 4.** For $0<h\le1$ there is a constant $c_0>0$ depending
only on the dimensionless mechanism such that any two preparations
in this sector, each with excess at most $\mathcal E$, differ in
probability on any common record by at most
$$
          2\sqrt{\frac{\mathcal E T_0}{c_0 a}} .                \tag{27}
$$
In particular this holds on every equal-density enlargement at
one fixed positive $a$, however large its stored energy.

More precisely, specify a nonempty family of pairs $(a,T_0)$,
$a\ge0$, $T_0>0$. For each pair admit all similar copies with
$0\le a/(E_0T_0)\le1$. Then uniform reproducibility in *absolute*
excess energy for (20) in this sector holds exactly when
$$
                          \inf\frac{a}{T_0}>0 .                 \tag{28}
$$
For necessity it suffices to admit a common fixed $E_0>0$
along a sequence with $a/T_0\to0$. One can set $E_0,T_0$
independently in (24), since the two linear forms in the
logarithms of the scale factors are independent.

**Proof of the estimate.** We need the gap in the held system
in the conserved sector, down to small $h$. Its vectors are
functions of $Y,s,z$ alone. The Haar factor integrates to one
and the rotor energy becomes the squared norm of
$I^{-1/2}(Y\times P_Y)$ divided by two, since differentiating
the orientation at fixed $X$ rotates $Y$ oppositely. The unique
positive ground vector of (5) belongs to this sector by symmetry.

Write $Y=x_0+\sqrt h\,\xi$, $(s,z)=\sqrt h\,\eta$, using the
unitary change of measure. Divide the held operator by $h$.
With $D_\xi=-i\nabla_\xi$ its quadratic form is
$$
 \begin{aligned}
 &\tfrac12\big(\|D_\xi u\|^2+\|\nabla_\eta u\|^2+
   \|I^{-1/2}((x_0+\sqrt h\,\xi)\times D_\xi)u\|^2\big)\\
 &\qquad+\int \left(\frac{W(x_0+\sqrt h\,\xi)}{h}
                          +\tfrac12|\eta|^2\right)|u|^2\,d\xi\,d\eta .
 \end{aligned}
$$
As $h\downarrow0$ its first two eigenvalues converge to those of
the positive harmonic oscillator obtained by replacing
$x_0+\sqrt h\,\xi$ in the kinetic coefficient by $x_0$ and the
potential quotient by $\xi^T W''(x_0)\xi/2$.
Indeed, compactly supported smooth trials give the upper bounds
by Taylor expansion and the oscillator form core. Bounded form
and norm give a bounded first Sobolev norm and bounded second
position moment by (5). They give strong compactness in $L^2$
by local compactness and tightness. For the lower bounds take
an orthonormal pair of lowest eigenvectors along a converging
subsequence. On every ball, local uniform coefficient convergence
and weak lower semicontinuity bound the limiting form of each
linear combination from above by the lower limit of its forms.
Exhaust space and apply min–max to the limiting orthonormal pair,
and to the first vector alone.

The limiting oscillator has a simple lowest level and a strictly
positive first spacing. This proves a gap at least $c_0h$ in
the sector, joining to the compact bands of §6. One may take
$c_0$ to be the infimum of the first spacing of the divided forms
for $0<h\le1$. Multiplication by $E_0$ gives $c_0 a/T_0$.
The trace-distance proof of (21) gives (27) and sufficiency in
(28). The division by $h$ here is a proof within the positive
theories. It presupposes no uniform spacing as $a\to0$.

**Why duration matters.** At zero the two classical launches
have zero total angular momentum. Along a positive sequence with
$a/T_0\to0$ use the fixed $E_0$ copies. Then $h\to0$. Both shifted
grounds stay in the sector. With $\tau=h^{1/4}$ their excesses
are $O(E_0\sqrt h)$ and their contrast tends to one by (22).
This proves necessity. For a fixed $a>0$ the choice
$\nu=\sqrt\lambda$, $\lambda\to\infty$ realizes this case.
The energy unit stays constant, $T'_0=\lambda^{5/4}T_0$ and the
speed scale falls as $\lambda^{-1/4}$. Even a speed ceiling and a
finite energy store allow this failure. The absolute timing offsets
of this last pair grow as $(T'_0)^{3/4}$ at fixed $a,E_0$.

One can state the comparison in units of action without mentioning
a gap of the support in the premise. Fix $0<b<1$ and let
$\mathcal E_b$ be the infimum of the larger of the two excesses
needed to obtain contrast at least $b$ on (20) in this sector.
For sufficiently small $h>0$,
$$
      \frac{c_0 b^2}4\,a\ \le\ \mathcal E_b T_0
         \ \le\ C_b a(1+\log(1/h))^{m_*}.
$$
The first inequality is (27). For the second use the explicit
shift giving the upper bound on $\tau_b$ in §7 and its held
cost at most $C E_0\tau^2$. Both inequalities concern the same
released mechanism and the same record. In the classical trial
the infimum is zero.

Thus a bound on the time scale of a release has a precise role
in an energy criterion. For this shape the duration to the gate
is a fixed multiple of $T_0$ in the limit. The speed of either
clock on a particular part of the motion still requires (7) or
(12). For states in other angular momentum sectors (21) remains
valid on a fixed mechanism. The proof of (27) does not control
the cost of changing the total angular momentum.

## 10. A timing axiom that survives changes of size

There is a simpler, more general absolute bound when the energy
of the shifted clock is limited. Compare the same preparation
advanced or retarded by $|\Delta t|$ in that subsystem alone.
Assume its generator $H_c$ is bounded below, with mean energy
above its infimum at most $E$. Use any subsequent common quantum
channel and one probability effect. At $a>0$ the difference obeys
$$
                 D\le 2\sqrt{E|\Delta t|/a}.                    \tag{29}
$$
Purify the common preparation, apply the two translations on the
clock factor and subtract the infimum as a scalar phase. The
squared vector distance is the mean of $2(1-\cos(2x))$ for
$x=|\Delta t|(H_c-\inf H_c)/a$. Since $\sin^2 x\le x$ for
$x\ge0$, this is at most $4E|\Delta t|/a$. Trace distance
and contraction give (29). No variance bound or identification
of the clock coordinate with an ideal time is used.

Consider the following weaker requirement than reproducibility
under unrestricted scaling.

> At fixed finite clock energy budget, a lead or lag tending to
> zero in physical time must cease to change the probability of
> a common bounded record by an order-one amount.

For this comparison only the clock is shifted. The two subsequent
laws and reading rules must coincide. For any positive budget
choose one fixed copy small enough in energy to include the turn.
For its $z$ clock one can use $E=E_0(\|Z\|_\infty+1/4)$ for
$0\le h\le1$. Equation (29) gives uniformity over all such canonical clock
comparisons if the allowed physical actions have a positive
infimum. Conversely, if they accumulate at zero, even that one
fixed mechanism violates uniformity by (22), and the classical
branch alone violates it by (13). This necessity direction requires
the indicated preparations and the ring law. The unlimited-power
sequence in (26) spends unbounded clock energy and is excluded.

This is a candidate principle of stability of synchronization.
A fixed energy budget and a common protocol do not prove it in
classical mechanics. The special gain mechanism here shows why
even a smooth, fixed, finite-width answer can break it. Classifying
physical clocks by their available energy is an extra choice.
A bound on **excess above held rest** alone does not bound the
energy of a running clock.

## 11. Two checks on the physical premise

First, if the clock phase has a fixed smooth classical probability
density $w_0$ and the two preparations merely translate that law
by $\pm\tau$, the total variation distance is at most
$|\tau|\int |w_0'|$. Every common evolution and record assignment
contracts it. A fixed timing spread thus permits continuous
responses even in the zero-action theory. Such a spread is not
a sequence approaching the unique resting turn in (5).

Second, if the whole Hamiltonian is kept unchanged and its actual
ground state is used at release, that state is stationary, and a
classical minimizing point at rest can remain there. The stored
work and the removal of one restraint in (2)–(5) are material
premises. Conflating minimum held energy with minimum running
energy would remove the launch. The two-clock model replaces
an ideal applied impulse and an external terminal time, and
retains a specified opening and a specially constructed mechanism.

## Consequence for STATE

**Reached for the launch estimate, narrowed for action necessity.**
Finite mass, angular recoil and motion of both clocks do not force
a noise large enough to erase the two outcomes. For these fixed
autonomous equations the relevant small parameter is the timing
error in units of $\sqrt{a/\mathcal P}$, up to logarithms.
A reproducibility requirement on one mechanism selects a positive
infimum in its admitted trial family. Across the copies of §9 at
zero total angular momentum, absolute excess energy tests $a/T_0$.
For pure timing shifts at bounded running energy, the corresponding
uniform condition tests $a$ itself.

The open issue is whether the support, the trigger and the allowed
durations can themselves be justified under a less prescribed
law of matter. The sharp response when $\tau/\sqrt h$ stays finite
is also open. Neither a universal positive action nor the conversion
of mathematical duration into a fundamental physical tick follows
from this construction.
