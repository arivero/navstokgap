# Finite data for a finite flight and the lower bound on action

**6.1 Sol Max, 1 January 2027.** How much must be specified at one
time to answer a question at another? Consider this physical axiom.

> **Finite prediction.** For a fixed finite wait and a fixed bounded
> question about place and motion in a bounded region, a finite list
> of present kinematic probabilities to some positive accuracy must
> suffice to prevent a disagreement larger than one quarter in the
> answer.

The list can depend on the question, dynamics, wait and allowed
preparations. No particular number of questions, accuracy or size of
region is prescribed. What counts as a kinematic probability is
specified in §1. The list cannot include the outcome of running the
very flight it is meant to predict.

Two mechanical systems test different parts of this axiom.

* [One fixed positive ring, issue 31](https://github.com/arivero/navstokgap/issues/31).
  Vary only the launch at a regular point. From one side of the
  critical energy the flight reflects, from the other it crosses.
  At a fixed later time their radii stay apart. No assignment of a
  probability at the critical state can make even one smooth position
  reading continuous. The result survives the full moving-source wave
  dynamics as the trial action decreases to zero. One fixed support
  and preparations approaching its energy minimum suffice. Section
  3a gives a direct test of the reproducibility of an impulse at rest.
* [Six bodies, issue 32](https://github.com/arivero/navstokgap/issues/32).
  Under the OpenAI escape result, the required spatial reach of a
  finite list diverges. We give both a test on ordinary arcs and a
  retention bound for a smooth ensemble. Probability conservation
  by itself allows incoming streams from infinity.

For the specified canonical trials, finite prediction uniformly over
the trials is equivalent in **each** system to a strictly positive
infimum of their reduced actions. In fact if the infimum is zero,
any finite list at any positive accuracy permits discrepancies
arbitrarily close to one. The two examples keep the material law,
clock, test and source fixed. No variable guide, source smoothing
or time mesh enters.

For a **single law** one need only discuss its own preparations.
Continuity at one launch
excludes the classical point law for the ring. Conservation without
inflow excludes the ordinary classical transport law for the exploding
ensemble. Each fixed positive action passes. To obtain a lower bound
on an entire family we have to say why its members must answer to
one finite specification of the data. This distinction is essential
to the result.

## 1. Kinematic data and change of the time of a question

Use fixed mechanical units and write $h=a/S_0$ for the trial reduced
action in units $S_0$. With the additional identification $a=\hbar$
one has $h=\epsilon=\hbar/S_0$ and $h_P=2\pi\hbar$.
Take a nonempty family $\mathcal A\subset[0,1]$ in these units.
At $h>0$ the state is a density operator, at $h=0$ a probability
law on ordinary phase space. For the negative tests the individual
classical arcs used for prediction are unique. We specify separately
what happens if extra data or restrictions on preparations are allowed.

Let $X$ denote the Euclidean position coordinates, $P=-ih\nabla_X$
and, when present, $A\in SO(3)$ the orientation of a free rigid
source. Let $J_j$ be the body angular momenta and
$\mathcal J^2=\sum_j J_j^2$. The elementary questions are the
positive contractions
$$
 B_h=M_\varphi^* b(P)c(\mathcal J^2) M_\varphi .                 \tag{1}
$$
Here $M_\varphi$ multiplies by a smooth compactly supported mask in
configuration space, possibly complex, $|\varphi|\le1$. The smooth
momentum windows $b,c$ are compactly supported with values in $[0,1]$.
Optionally multiply $c$ by a smooth window of any one component
$n\cdot J$, $|n|=1$, commuting with the angular Casimir. This
retains sensitivity to spin direction in the classical test family.
Omit the angular factors without the rotor. At zero use the function
$|\varphi|^2 b(p)c(|J|^2)$ with the same optional factor.
Take a scalar rotor with its full
orientation space and normalized Haar measure. These are probabilities of
passing a position filter and a momentum filter in that order.
There is no joint sharp measurement assumption. Each probability
refers to a fresh copy. A mask and the readout windows are specified
in fixed units and held fixed as $h$ changes.

Write $P_h(\rho;B,t)$ for the probability of the indicated event
after evolution for time $t$. We use real time of either sign for a
reversible law. Equivalently a negative time comparison can be made
with reversed momenta and conjugate wave functions and effects.
The axiom for one pair $(B,t)$ requires $D_1,\dots,D_m$ of the form
(1) and $\eta>0$ such that
$$
 \max_j|\rho(D_{j,h})-\rho'(D_{j,h})|<\eta
 \ \Longrightarrow\
 |P_h(\rho;B,t)-P_h(\rho';B,t)|\le 1/4 .                       \tag{2}
$$
Here $\rho(D)$ denotes expectation. The two states in a comparison
have the **same** $h$. In the uniform version the same list and
precision work for every $h\in\mathcal A$. The rule need not give
an affine formula or reconstruct a state. The fraction $1/4$ fixes
a substantial error margin. Either gap test below works for any
fixed margin strictly between zero and one.

The reason to consider (2) is the freedom to specify the state of
a closed system at a different instant. A local question asked after
a wait is still a question about the state now. If the kinematic
probabilities are sufficient data, one should ask whether this remains
true to finite accuracy for the delayed question. Merely requiring
the **entire infinite list** of exact probabilities to determine
the answer would impose no such restriction. Additional memory,
an unrestricted test of incidence from infinity, or a finer
preparation topology can defeat the premise. Even for a closed
system, the finite form is an axiom to test.

**Theorem 1 (positive band).** If $\inf\mathcal A>0$, (2) holds
with arbitrarily small positive error for all the questions (1),
all normal states and every fixed finite wait in both systems.
At a single positive action this is just compact-operator
approximation.

**Proof.** At fixed $h>0$ the effects are compact by localization
and the smooth momentum cutoff. For instance the translational
kernel is a localized convolution with
$h^{-d}\check b((X-X')/h)$ in dimension $d$. The rotor cutoff
has finite rank. The real span of (1) is norm dense in the compact
self-adjoint operators. On the rotor choose $c$ supported so near
zero that only the constant orientation mode passes. With Haar
mass one its kernel is one. Narrow a nonzero bump $b$ to zero
momentum and normalize the kernel by its value at displacement
zero. It converges uniformly to one on the compact differences
of the mask support. The rescaled effect thus tends in
Hilbert–Schmidt norm to the rank-one operator of $\bar\varphi$.
Scaling of the coefficients, smooth approximation and spectral
decomposition give the assertion.

On a compact positive interval the elementary operators are norm
continuous in $h$ by the same kernels and spectral calculus. The
unitaries and their adjoints are strongly continuous in $h$. For
the ring the potential is bounded. For the six bodies the
relative-coordinate Hardy bound gives the common free operator
domain at every positive $h$. Thus the generators divided by $h$
converge on a common core as $h$ varies there, giving strong
resolvent and fixed-time unitary continuity. Conjugation of a
compact operator then varies in norm.

Approximate the transported effect at each $h$ by a real linear
combination of a finite list to error smaller than $1/32$. The
same coefficients and masks give error below $1/16$ in a
neighbourhood. Take a finite subcover of $[\inf\mathcal A,1]$
and the union of the lists. If $C$ bounds their absolute
coefficient sums, take $\eta=1/[8(1+C)]$. The two approximation
errors and the propagated data error give (2). All constants can
be reduced for a smaller tolerance. No compactness of the entire
set of particle states was used. $\square$

**A control at zero.** For a complete continuous classical flow
with continuous inverse, a compact continuous event stays compact
and continuous under pullback. Finite sums of smooth position and
momentum windows approximate it uniformly on Euclidean phase
space, by partitions of unity and smooth squares. Thus ordinary
regular motion passes the classical test. In fact for the free
particle the *same family* including all $0\le h\le1$ passes.
For clarity, the Weyl symbol of (1) without rotation is
$|\varphi|^2 b$ to operator error $O(h)$, by the Lipschitz bound
on the masks against the rapidly decaying kernel. Free evolution
transports the symbol exactly by the linear shear. Approximate
the resulting compact symbol by smooth separated functions in
finitely many derivative norms with common compact support, for
example by Fourier series on a larger box with product cutoffs.
Each real factor is a linear combination of nonnegative smooth
windows or smooth squares by using a larger bump. A kernel Schur
bound after integration by parts in momentum gives a uniform
operator estimate from these derivative norms. This gives one
list near zero. Use Theorem 1 on the remaining band.

The underlying kinematics is familiar from the
[tangent groupoid](groupoid-quantum-newton-states.md) and
[Cariñena et al., §§3.1–3.3](https://arxiv.org/abs/math/9802102v3)
(selected passages). The classical algebra has functions vanishing
at infinity and the positive fibres have compact operators. Condition
(2) asks only for a finite discrimination margin. The examples
identify how a particular evolution can fail this much weaker
request.

## 2. A single fixed positive source

Use the [positive ring, §§2–4](positive-ring-branching.md) with
the same physical masses, time unit and inertia. In its dimensionless
variables the relative and rotor Hamiltonian is
$$
 H_h=\tfrac12 |P|^2+\tfrac12\sum_j J_j^2/I_j+\Phi(A^{-1}X).
                                                               \tag{3}
$$
The compact source is nonnegative, axially symmetric and ideally
rigid. It recoils and is transparent to the particle. In cylindrical
body coordinates write $u=r-1$, $s=(u^2+z^2)^{1/2}$ and
$\ell(s)=\log(1/s)$. In the small tube the **fixed limiting**
potential is
$$
 C_0-\frac{1}{2r^2}
       +\tfrac12(z^2-u^2)\ell(s)^{2p}
       +\tfrac B2 z^2\ell(s)^{2p-1},\qquad p>1 .               \tag{4}
$$
The force is continuous and bounded, the density diverges near
the ring and the force gradient can grow as $\ell^{2p}$. No core
is being varied. The equator with zero source spin and orientation
identity is invariant for the reference flights, since the force
is radial there and the torque vanishes. Specific angular momentum
one cancels the inverse-square term in (4) in the radial energy.

Write $v(s)=s\ell(s)^p$ for $s>0$ and $v(0)=0$. Restrict to a
tube so small that $\ell>2p+2$. Choose a regular starting radius
$1+u_i$, $u_i>0$, the same angle and tangential velocity throughout.
For $d>0$ small, vary only the inward radial velocity to give
energies $C_0+d$ and $C_0-d$. The radial speeds are respectively
$$
       \sqrt{v(|u|)^2+2d},\qquad\sqrt{v(u)^2-2d}.               \tag{5}
$$
The critical flight reaches the circle after
$t_i=\ell(u_i)^{1-p}/(p-1)$. Choose the time origin at that
arrival. Let
$$
       Y(T)=\exp(-[(p-1)T]^{-1/(p-1)})
$$
and take a fixed $T>0$ small enough to stay strictly within the tube.

**Theorem 2 (one-sided predictions).** At $T$, as $d\downarrow0$,
the higher-energy radius tends to $1-Y(T)$ and the lower-energy
radius tends to $1+Y(T)$. The entire limiting past up to time
zero is common. The two noncritical reference flights are unique
even allowing the source to rotate. No assignment at the critical
launch, including a randomized choice of exit or delay, makes
the predicted probability continuous there for a smooth radius
test separating these values.

**Proof of the time limits.** For the crossing, on each side of
zero the time integral is dominated by the integrable $1/v$.
For the turn put $v(b)=\sqrt{2d}$ and $L=\ell(b)$. On $[2b,u_*]$
for any fixed small upper endpoint $u_*$,
$v(2b)/v(b)\to2$. Hence the ratio of the reciprocal speed to
$1/v(u)$ is at most two for all sufficiently small $d$. On
$[b,2b]$ use $v'(u)=\ell(u)^p(1-p/\ell(u))\ge c_p L^p$
with $c_p=2^{-p-1}$. The one-way time on that interval is at most
$$
       \int_b^{2b}\frac{du}{\sqrt{2c_p b L^{2p}(u-b)}}
                         =\sqrt{2/c_p}\,L^{-p}.                 \tag{6}
$$
The turning acceleration $v(b)v'(b)$ is strictly positive.
Thus both the approach and the retreat times to any fixed small
radius offset converge to their critical quadratures, with no
extra wait. Inverting the strictly increasing outgoing times gives
the stated limits. The angles follow by integrating $r^{-2}$.
On compact earlier intervals use smooth dependence, and at arrival
use the uniform velocity bound. Uniqueness in full space is proved
below.

The impulses separating the two launches have size
$$
 \Delta(d)=\frac{4d}{\sqrt{v(u_i)^2+2d}+\sqrt{v(u_i)^2-2d}}.
                                                               \tag{7}
$$
At zero action the two expectations of any fixed continuous phase
test therefore coalesce at launch. Their later probabilities for
a smooth function equal to one near the outer exit and zero near
the inner exit tend to 1 and 0. No choice of a value between them
can make both limits agree. This is the obstruction to a Feller
transition at **one regular incoming point**. It uses no continuity
of an optimally selected or infinitely precise final test.

## 3. Crossing the nonsmooth ring with recoil

Take one of the two reference solutions and write it as
$(x(t),p_x(t),I,0)$ in translation, momentum, orientation and
spin. For a quantum state put
$$
 Q=\langle |X-x(t)|^2+\|A-I\|_{\rm F}^2\rangle,\qquad
 K=\left\langle |P-p_x(t)|^2+\sum_j J_j^2/I_j\right\rangle .
$$
Here $I$ as a matrix is the identity. Use the same nonnegative
expressions for classical errors or their means. Write $\mathcal F$
for the force and the three torques weighted by $I_j^{-1/2}$ as
one vector. Its reference torque vanishes. The key estimate is
relative to the moving point. The force gradient can be unbounded
on every open set meeting the ring.

**Relative estimate.** At times $u(t)\ne0$, for all $(X,A)$,
$$
 |\mathcal F(X,A)-\mathcal F(x(t),I)|
 \le M(t)\big(|X-x(t)|^2+\|A-I\|_{\rm F}^2\big)^{1/2},
 \qquad M(t)=C\ell(|u(t)|)^{2p}.                               \tag{8}
$$
A single $C\ge1$ works for all small $d$. Indeed at configuration
distance $r$ from the reference, $A^{-1}X$ is at most
$(1+|x(t)|)r$ from $x(t)$. For $r$ smaller than
$|u(t)|/[2(1+|x(t)|)]$ differentiate (4) away from the ring,
where its Hessian costs at most a constant times $\ell(|u|)^{2p}$.
For larger small $r$ use the modulus
$C' r\log^{2p}(e/r)$ from [the mass estimate, (1)–(2)](positive-ring-branching.md).
The logarithm now costs at most a fixed multiple of $\ell(|u|)$.
Rotation and torque add bounded smooth factors on the tube. For
large $r$ use boundedness of force and torque, the latter following
also from decay of the field at infinity. Equivalently $C$ may be
taken as one plus the supremum of the ratio in (8) with $C=1$
on the right, over the whole reference annulus off the circle.

For fixed noncritical $d$ the turning orbit does not reach $u=0$.
On the other orbit the crossing velocity is $\sqrt{2d}$. Every
finite power of $\ell(|u|)$ is integrable in time there. Thus $M$
is integrable even on the crossing. The symmetrized current and
force estimates from [the moving-source proof, §5](positive-ring-branching.md)
give almost everywhere
$$
 Q'\le 2B_1\sqrt{QK},\qquad K'\le2M(t)\sqrt{QK},\qquad
 B_1=\max(1,\sqrt{2\sum_j I_j^{-1}}).                           \tag{9}
$$
For the classical rotor the free Euler terms conserve the rotational
kinetic energy. Quantum mechanically the free rotor commutes with
that same sum of squares. Its commutator with the potential uses
only first derivatives, and the orientation current uses
$\|D_j A\|_{\rm F}=\sqrt2$. For the translation terms use
$\dot x=p_x$ and the reference force equation.

For precision about domains, the potential in (3) and its first
translation and rotation derivatives are bounded and continuous.
One may smooth it with these derivatives converging uniformly, and
apply the current estimates to the smooth evolutions against the
unchanged reference. An error $\xi$ in the weighted force gives
only $2\xi\sqrt K$ extra in the second inequality. Position
moments follow by truncation, or by integrating the bounded
kinetic estimate. The bounded-potential Duhamel formula gives
norm convergence at each fixed $h>0$. Lower semicontinuity of the
squared error forms transfers the integrated upper bounds as
$\xi\to0$. This limit is solely a justification of the estimates
for (3). No choice between different physical sources enters.

With zero initial errors, Gronwall in (9) gives full classical
uniqueness along either reference, proving the remaining assertion
of Theorem 2. Thus turning on an extra rotation or transverse
departure at the isolated crossing does not evade the argument.

**Rate for a narrowing energy difference.** For $b,L$ of (6)
use the common weight
$$
 \Lambda(t)=\ell(\max(|u(t)|,b))^p,\quad
 G_d=\max_{\pm}\int_{-t_i}^T
 \left[B_1\Lambda+\frac{M}{\Lambda}
                       +2|(\log\Lambda)'|\right]\,dt .
$$
The maximum uses the corresponding $u(t)$ on each orbit.
From (9), $Q+K/\Lambda^2$ grows by at most the factor $e^{G_d}$.
For example differentiate the weighted expression and use
$2\sqrt{QK}\le \Lambda(Q+K/\Lambda^2)$. In the smooth justification
one may take its square root before integration to absorb $\xi$.

In fact $G_d=O(1+L)$, so the loss is at most a power of $1/d$.
On $|u|\ge2b$ the reciprocal speed is bounded by $2/v(|u|)$.
Each side costs at most $2(B_1+C)L$ in the first two terms.
Inside $|u|\le2b$ the crossing time element is at most
$|du|/(bL^p)$. Since $\Lambda\ge (L/2)^p$ there, the two sides
together cost at most
$$
 4 B_1+2^{p+1} C\int_0^2(1+\log^+(1/y))^{2p}\,dy .
$$
On the turning flight (6) instead gives at most
$2\sqrt{2/c_p}(B_1+C)$ there. The last term contributes at most
$4p\log L$ by monotonicity on the two legs. Finally
$L-p\log L=\tfrac12\log(1/(2d))$. These estimates explain why a
global Lipschitz bound obtained by smoothing to a tiny radius would
lose too much information.

**Theorem 3 (fixed-field gap).** Take the same smooth compact
profile as in [the ring launch](positive-ring-branching.md),
rescaled by $\sqrt h$ around the reference initial position and
identity orientation. Modulate by the incident translational
momentum with zero spin phase. The two preparations differ by
just the momentum shift (7). Write $P_h^\pm(d)$ for the final
probabilities from energies $C_0\pm d$. Use either the fixed
smooth radial position test of §2 or the localized question
specified below. Then
$$
 \lim_{d\downarrow0}\sup_{h\in\mathcal A}
               |P_h^+(d)-P_h^-(d)|
  =\begin{cases}
     0,&\inf\mathcal A>0,\\
     1,&\inf\mathcal A=0.
   \end{cases}                                                  \tag{10}
$$
The localized question satisfies (2) exactly in the positive-gap
case. Here and below this means existence of the finite list, with
no demand for exact reconstruction of probabilities. The pure
position test has the same finite predictability on this compact
family of launches for an action bounded below.

**Proof.** Choose the mask $\varphi$ real, smooth, compact, in
$[0,1]$, one on the neighbourhood of the outer terminal positions
and zero near the inner ones. Choose $b_{\rm out}(P)$ and
$c_{\rm out}(\mathcal J^2)$ in (1) equal to one on fixed
neighbourhoods of all the reference terminal momenta and of zero
spin, respectively. All choices work for sufficiently small $d$
by §2. Let $Q(-t_i)+K(-t_i)\le C_i h$, immediate by scaling the
fixed packet, including the square root of the local Haar density
in its normalization. For a Lipschitz position test $f$, the error
from its classical value is at most
$\|\nabla f\|_\infty\sqrt{C_i h}\,e^{G_d/2}$.

For the localized question the error is at most
$C_f\sqrt{C_i h}\,e^{G_d/2}$ with
$$
 C_f=2\|\nabla\varphi\|_\infty+
       L^p\big(\|\nabla b_{\rm out}\|_\infty+
                              C_c\sqrt{\max_j I_j}\big),\qquad
 C_c=\sup_{r>0}\frac{1-c_{\rm out}(r^2)}{r}.
$$
Indeed expand the effect on the state around the scalar values
of each factor at the reference point, replacing the rightmost
factor first. The momentum windows use the spectral theorem
and $\sqrt K\le L^p\sqrt{C_i h}e^{G_d/2}$.
For each fixed small $d$ the two outputs approach 0 and 1 as
$h\downarrow0$. At zero the readings already differ by one.
For any positive band the launch vectors, after a constant phase
adjustment, differ in norm by at most
$C_{\rm pos}\Delta(d)/\sqrt h$ where $C_{\rm pos}$ is the initial
profile's radial-axis position rms about the centre in scaled
coordinates. Unitarity controls the difference of all bounded
readings. This proves (10).

For **any** input list of type (1), the difference at launch in
test $j$ is at most $\|\nabla b_j\|_\infty\Delta(d)$ uniformly
in $h$. Indeed the modulation shifts $P$ by the impulse and
commutes with both the mask and the rotational window. The
classical bound is identical. Hence a finite list with accuracy
$\eta$ cannot prevent a disagreement arbitrarily close to one when
the infimum is zero. When it is positive Theorem 1 applies. For
the position-only reading on this particular family, the positive
band and the closed interval of launch offsets give a compact
set of packets in norm, up to phase. The probes separate density
operators at each fixed $h$ by Theorem 1. Compactness of the
same-$h$ pairs whose output difference is at least $1/4$ gives
a separating finite subcover and a positive tolerance.

If the proposed list has accuracy $\eta$, choose one small $d$
with opposite classical plateaus and
$\Delta(d)\max_j\|\nabla b_j\|_\infty<\eta$. With an allowed
disagreement $\theta<1$ in (2), a necessary physical bound is
$$
                 a\ \ge\
       \frac{S_0(1-\theta)^2}{4 C_f^2 C_i}\,e^{-G_d}.             \tag{11}
$$
For position only use $C_f=\|\nabla f\|_\infty$. No accuracy or
action scale was inferred from the definition of a packet.

**The preparation loophole.** It is unnecessary to prepare the
critical energy exactly. One can even mix the two packets separately
over offsets $d'\in[d,2d]$ and use the same bounds with the worst
constants on this interval. At zero one can replace each regular
launch by a smooth probability bump in the full phase space of
arbitrarily small radius. Equation (9) controls the error by the
initial spread times a finite gain for that launch. Choose the
spread small *after* choosing $d$. A critical atom is unnecessary.

In contrast, a fixed radial energy spread translated by the two
small offsets can erase the difference. For instance choose a
smooth compact density $w$ in the energy offset, small enough to
keep the comparison local. Its two translations have total
variation at most $d\|w'\|_1$. Any common measurable assignment
of trajectories or random outcomes contracts that distance. This
is a classical countermodel for the restricted comparison, even
with the same radial observable. A complete-history state could
instead retain a side label as the offsets vanish. Such a label
can separate the inputs only if admitted as additional data.
It is invisible to every finite list above. Compare the
[earlier history completion and Gaussian test](newton-cusp-preparation-floor.md).

## 3a. Can the dynamics of preparation supply the narrow launches?

A way to state the ring test for one physical law is the following.

> **Reproducibility at rest.** Hold the system on a fixed support.
> Let the mean energy approach the lowest attainable energy there.
> Release and apply an impulse approaching a specified impulse.
> For one fixed flight time the mean of one smooth bounded position
> reading has a unique limit.

This is joint continuity in the preparation of rest and the impulse.
It speaks only about approaching rest, so perfect cooling in finite
time is unnecessary. The support, its stiffness and the impulse in
the limit are fixed in mechanical units. We now show how much this
premise buys. We do not assume any rule for the limiting width.

**The support.** Put $V(X,A)=\Phi(A^{-1}X)$, let $x_i$ be the
chosen initial position, set $R^2=|X-x_i|^2+\|A-I\|_{\rm F}^2$
in this section and $g=\nabla_X V(x_i,I)$. During preparation
retain the gravitational body and add one restoring potential
and a balancing force. Subtract a constant so the total potential
on the support is
$$
 W=V(X,A)-V(x_i,I)-g\cdot(X-x_i)+kR^2 .
$$
The orientation derivative at $(x_i,I)$ vanishes. The source is
smooth near that point, and $V$ is bounded globally. Hence
$C_*=\sup_{R>0}|V-V(x_i,I)-g\cdot(X-x_i)|/R^2<\infty$.
Take $k=C_*+1$. Then
$$
                R^2\le W\le (2C_*+1)R^2.                        \tag{11a}
$$
This specifies an external restraint during preparation, including
an orientation reference. At release remove the restraint and
balancing force. Apply a relative momentum impulse $p_x(-t_i)$
without a spin impulse. Equal opposite impulses on particle and body
through their respective centres give the relative shift. The
subsequent motion is precisely (3), with no support. The preparation
is an idealized operation. A theorem about passive relaxation of a
closed bath is not assumed or obtained.

Let $K_0$ be the unshifted kinetic energy of (3) and $m_h$ the
infimum of $K_0+W$ in the ordinary full classical or canonical
quantum state class. For some finite constant $C_g$ fixed by
one trial profile,
$$
            m_0=0,\qquad 0\le m_h\le C_g h\quad(0<h\le1).
$$
Use the point of rest classically and the unmodulated scaled profile
of §3 as a variational trial. A bound for $C_g$ is the profile's
uniform bound on $(Q+K)/h$ at rest times $2C_*+3/2$. This trial
is used only to bound the energy infimum. For **every** preparation
within mean energy $e$ of the infimum, the impulse and (11a) give
$$
                Q(-t_i)+K(-t_i)\le 2(C_g h+e).                  \tag{11b}
$$
This estimate also holds for mixtures. At zero it applies to any
law represented by ordinary trajectories whatever the assignment
on the critical set. It is the energy of the *preparation* on the
support that controls the initial spread. A kinetic budget during
the free flight has not been postulated.

**Corollary 3a.** Reproducibility at rest fails for the classical
law and holds for every fixed positive action. Its uniform version,
requiring the two approaching impulses and vanishing excess energies
to give agreeing readings at the same $h$ uniformly over the trials,
holds exactly when $\inf\mathcal A>0$.

For the failure, fix $d$ first. Use (11b) in the two trajectory
estimates and take $h,e$ as small as needed. Now send $d$ to zero.
Both impulses approach the same critical vector. The terminal radial
readings approach 0 and 1. This diagonal choice is legitimate even
when only *strictly positive* excess energies are available.
In particular, for a common allowed difference $\theta<1$ at the
chosen impulse pair and excess energies at most $e$, the bound for
a position test becomes
$$
 a\ge \frac{S_0}{C_g}
       \left(\frac{(1-\theta)^2 e^{-G_d}}{8\|\nabla f\|_\infty^2}
                   -e\right).                                  \tag{11c}
$$
Here $e^{-G_d}$ denotes the exponential. The conclusion is useful
when the expression in parentheses is positive.

For the positive direction the supported Hamiltonian has compact
resolvent by (11a) and local compactness. Its ground state is simple
by positivity improvement on the connected configuration manifold
with real potential. At fixed $h>0$ the spectral gap above this
ground state bounds the weight outside it by the excess energy
divided by the gap. This gap has a positive minimum on each compact
positive action interval by the min–max principle on the common
form domain. Indeed the kinetic forms differ only by their factors
$h^2$, and the potential is nonnegative. Hence the trace distance
to the ground state tends uniformly to zero there, bounded by the
square root of the weight outside. An impulse change $v$ changes
a ground vector, up to phase, by at most
$|v|\sqrt{m_h}/h$ in norm by (11a). Unitary flight proves the claim.
The support's spectral gap was derived *inside* the positive band.
The exclusion of zero used only the flight and preparation estimates.

**Strictly positive temperatures suffice.** Suppose the supported
preparations are the usual Gibbs laws, with temperature $\vartheta$
in units of $S_0/T_0$ and Boltzmann's constant included. For
$0<\vartheta\le1$, their mean supported energy obeys
$$
          \langle K_0+W\rangle\le C_{\rm th}(h+\vartheta).
                                                               \tag{11d}
$$
Here is a proof to keep the two limits independent. At $h=0$
the position and orientation integrals have the quadratic bounds
(11a). Near the identity the Haar density in a regular chart is
bounded above and below. Integrating a Gaussian and its second
moment in six configuration variables gives mean potential
$O(\vartheta)$, and the kinetic expectation is $3\vartheta$.

For $0<h\le1$ let $Z_h(\vartheta)$ be the quantum
partition function. There are constants depending only on the
support and inertia with
$$
      c_1(\vartheta/h)^6\le Z_h(\vartheta)
                            \le c_2(\vartheta/h)^6
                     \quad(h\le\vartheta\le2).
$$
For the upper bound apply Golden–Thompson to the free kinetic
energy and $W$. The diagonal free heat kernel is constant in
configuration space and at most $C(\vartheta/h^2)^3$. The
Euclidean factor is Gaussian. The rotation factor follows by
comparison with the spherical top using the sum of
$(2l+1)^2\exp[-h^2 l(l+1)/(2\vartheta\max I_j)]$ over $l\ge0$.
The integral of $\exp(-W/\vartheta)$ is at most $C'\vartheta^3$.
For the lower bound take a six-dimensional coordinate cube of
side $c\sqrt{\vartheta}$ about the minimum inside one chart.
The span of Dirichlet sine modes with each index at most
$\lfloor\vartheta/h\rfloor$ has Rayleigh quotients at most
$C''\vartheta$ by the bounded metric and density ratios and (11a).
Extend by zero in the form domain and use min–max. These arguments
give finite positive $c_1,c_2$ with no parameter dependence.

Monotonicity of the mean energy with temperature bounds it above
by $2\vartheta\log[Z_h(2\vartheta)/Z_h(\vartheta)]$ by integration
in inverse temperature. For $\vartheta<h$ use the bound at $h$.
This proves (11d). Thus one can use the two impulses on the *same*
Gibbs preparation at each stage. For example take $\vartheta,h$
so small that $(h+\vartheta)e^{G_d}\to0$ as $d\downarrow0$.
Every temperature can remain positive. No Nernst entropy condition
or absolute zero preparation is used.

The prediction axiom and this rest axiom are related but distinct.
The latter only tests one procedure. The former also applies to
the six-body law. Cooling is one physical route around the
fixed-spread countermodel. An irreducible classical spread, a
limit on cooling, a noisy release, or an extra label in the
preparation requires separate justification. For comparison see
[the earlier equilibrium and work tests](thermal-action-central-force.md).

## 4. A single law and the two directions of flux

For six positive masses in space use orthonormal mass coordinates
$q$ about the centre of mass. In fixed units let
$$
     H=|p|^2/2-U(q),\qquad
     U(q)=\sum_{i<j}Gm_i m_j/|q_i-q_j|.
$$
The particle positions $q_i$ are the usual linear functions of $q$.
Use the point Hamiltonian. By
[OpenAI, Newtonian explosions I, Theorem 1.1(i)](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Sharp-phase-volume-thresholds-for-Newtonian-explosion-and-superhyperbolic-escape-December-29-2026/build/main.tex#L129-L147)
(passage), for every $T>0$ the set of regular launches exploding
before $T$ has positive phase volume. Take a smooth density $\mu$
of compact support away from collisions with exploding probability
$\xi>9/10$. One can concentrate a smooth bump at a Lebesgue density
point of the set, as in [Recoil at a distance, §3](recoil-at-a-distance.md).
No open set of explosions is needed. The numerical choice $9/10$
is dispensable.

For the classical comparison allow a positive evolution on ordinary
phase space which follows each ordinary flight up to its first
singularity. Allow re-entry and even random continuation at the
boundary. Require the local position balance on a smooth radial
function $\chi_R(q)=\chi(q/R)$ equal to one through radius $R$,
zero from $2R$ on, decreasing in between. Denote the state at $t$
by $\mu_t$. Count **incoming and outgoing streams separately** using
$$
 \begin{aligned}
 I_R&=\int_0^T\!\int(\nabla\chi_R(q)\cdot p)_+\,d\mu_t\,dt,\\
 O_R&=\int_0^T\!\int(-\nabla\chi_R(q)\cdot p)_+\,d\mu_t\,dt,\\
 \mu_T(\chi_R)-\mu_0(\chi_R)&=I_R-O_R .
 \end{aligned}                                                    \tag{12}
$$
This formulation assumes finite directional integrals on each
sufficiently large shell. If the incoming one is infinite, the
no-inflow test already fails. If only the outgoing one is infinite,
the balance with finite endpoint probabilities fails. A signed
current with infinite, cancelling streams is a weaker condition.

**Theorem 4.** A probability-preserving classical continuation
satisfying these requirements must obey
$$
                    \liminf_{R\to\infty} I_R\ge\xi.              \tag{13}
$$
Indeed, once $R$ contains the launch support, each exploding
trajectory crosses from $\chi_R=1$ to $\chi_R=0$ on a regular
prefix before $T$. Its integral of the negative part of the
derivative is at least one, independent of all later motion.
Positivity and integration over the labels give $O_R\ge\xi$.
The same proof works for a positive local Liouville solution
dominating the transported surviving initial density at each time.
That domination follows on the ordinary flow domain by pulling a
nonnegative test back through a compact tube of regular arcs, then
exhausting that domain. Conservation on finite states implies
$\mu_T(\chi_R)\to1$. Now (12) proves (13).

Thus conservation and **no incoming probability from infinity**
are incompatible for this classical launch class. A zero *net*
flux at infinity follows already from conservation and does not
help. The two reversible [Liouville extensions, Theorem 2](newtonian-horizon.md)
supply concrete probability-preserving alternatives when re-entry
is allowed. One cannot rule out classical continuations merely
by demanding a unitary group on phase-space functions.

**Comparison with waves.** Mix smooth normalized compact packets
at the labels of $\mu$, scaled in position by $\sqrt h$ and modulated
at the corresponding momentum. For $0<h\le1$ let $H_h=P^2/2-U$,
$P=-ih\nabla$, with the full-space self-adjoint Coulomb realization.
For the mixed state $\rho_h(t)$ write
$$
    \|\rho\|_{H_h}=(\operatorname{Tr}\rho H_h^2)^{1/2}
                     =\|H_h\rho^{1/2}\|_{\rm HS}.
$$
This is the root mean square energy of the preparation. Choose
$E_0\ge1$ bounding it at launch uniformly in $h$.
At small $h$ the packet supports miss the pair planes, and at
larger $h$ use the relative-coordinate Hardy inequality. The same
bound holds at every time. As in
[the recoil estimate, (7)–(8)](recoil-at-a-distance.md), with
$C_H=2\sum_{i<j}Gm_i m_j\sqrt{m_i m_j/(m_i+m_j)}$,
$$
 H_h\ge P^2/4-C_H^2/h^2,\qquad
 h(\operatorname{Tr}\rho_h(t)P^2)^{1/2}
                       \le 2\sqrt{E_0+C_H^2}=:C_P.              \tag{14}
$$

For the wave current $j_h$ the sum of the two directional integrals,
taking signs of $\nabla\chi_R\cdot j_h$ at each position, is at most
$$
           \frac{T\|\nabla\chi\|_\infty}{R}
                    (\sup_t\operatorname{Tr}\rho_h(t)P^2)^{1/2}.
$$
This follows by Cauchy–Schwarz on the component wave functions
and their scaled gradients. The same bound holds summing the
absolute currents of the pure components before mixing. This is
a current statement, with no assertion of a joint sharp quantum
law of place and velocity. At each fixed $h>0$ both directional
integrals tend to zero. This argument alone gives no common
radius as $h\downarrow0$.

## 5. One finite prediction implies a common retention radius

Choose one elementary event $B$ of type (1) with
$$
              \operatorname{Tr}\rho_h(0) B_h\ge 1-1/64          \tag{15}
$$
for the whole wave family. A position mask equal to one on the
compact launch supports and a smooth momentum window equal to one
on a sufficiently large ball suffice, by the uniform **initial**
momentum second moment. We can make both windows even under
momentum reversal by taking a real mask and a radial momentum window.
Use (2) for this event with wait $-T$. Given the state now, could
one predict whether the system was in that bounded region of place
and momentum a time $T$ ago? No earlier measurement is made.
Time reversal of (3) or of the six-body problem gives the equivalent
forward formulation with reversed states.

**Theorem 5.** Suppose (2) holds for this one question on all
normal states with root mean square total energy at most $3E_0$,
uniformly over the admitted positive actions. Then a common finite
ball contains at least half the position probability of $\rho_h(T)$.
No uniform bound on the kinetic or potential energy separately is
assumed.

**Proof.** Put $U_h(t)=\exp(-itH_h/h)$ and
$C_h=U_h(T) B_h U_h(T)^*$. This is a compact positive contraction.
On $\rho=\rho_h(T)$ it has expectation at least $63/64$.
Choose $R$ containing all present position masks in the list (2).
Put $Z=1-\chi_R$. Increase $R$ if necessary so that
$$
       C_P\|\nabla\chi\|_\infty/R+
                \|\Delta\chi\|_\infty/(2R^2)\le E_0.             \tag{16}
$$
This is independent of $h$. The commutator with $Z$ is purely
kinetic. By (14) and (16),
$$
       \|H_h Z\rho^{1/2}\|_{\rm HS}\le 2E_0.
$$
If the probability outside $2R$ were at least $1/2$, then
$m=\operatorname{Tr}\rho Z^2\ge1/2$. The normalized exterior state
$\sigma=Z\rho Z/m$ has energy rms at most $2\sqrt2 E_0$ and all
list probabilities zero.

At this same $h$ there are normalized states with those same zero
probabilities and with $C_h$ expectation tending to zero. Translate
a smooth compact wave to infinity along a collision-free ray in
centred configuration space. Start with a wide enough fixed bump
that the norm of the kinetic operator applied to it is at most
$E_0$. All potential terms
then vanish in norm along the translations. The states are admitted,
their masks miss, and compactness of $C_h$ gives the assertion from
weak convergence of the vectors to zero. Thus (2) bounds the
$\sigma$ expectation of $C_h$ by $1/4$.

But the normalized Hilbert–Schmidt vectors $\rho^{1/2}$ and
$Z\rho^{1/2}/\sqrt m$ have overlap
$\operatorname{Tr}(\rho Z)/\sqrt m\ge\sqrt m$. Split the inner
product with $C_h$ and $1-C_h$ acting on the left. By Cauchy–Schwarz
and (15),
$$
         \sqrt m\le\sqrt{1/4}+\sqrt{1/64}=5/8 .
$$
This contradicts $m\ge1/2$. The ball of radius $2R$ works.
The proof only used a masked exterior preparation and remote
comparison states in addition to the released family. Admitting
these states is a physical assumption. A bound on total energy
still permits large cancelling energies.
$\square$

**The obstruction from escape.** The initial Husimi laws converge
to $\mu$ by packet localization. By
[OpenAI, Newtonian explosions V, Theorem 1.1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Newtonian-explosions-and-superlinear-escape-in-the-semiclassical-limit-December-29-2026/build/main.tex#L256-L288)
(passage), for every fixed position ball the upper limit as
$h\downarrow0$ is at most $1-\xi<1/10$. The weak limit is taken
on the compactified space. The mass at infinity is excluded by a
closed finite ball, and finite collisions have zero launch probability.
Thus Theorem 5 excludes every sequence of positive actions tending
to zero. This argument uses a smooth launch law. No particular
exploding point need be prepared in it.

**Why conservation is insufficient even for a whole family.**
Take the unmodified quantum laws $h=1/n$. At each $n$ they have
unitary evolution, no incoming current at infinity in the sense
above and the same bound on rms total energy. They have no common
retention radius. Thus even these three properties together at
every member do not prove the uniform axiom. A bound on the speed
of every particle would preclude explosion at the outset and change
the problem.

## 6. A second proof with only ordinary finite arcs

The failure of (2) for the six bodies can also be shown without
paper V, a classical boundary rule, or a terminal truncation of
states. We give it because it identifies the exact cost of restricting
the reach of the present questions.

Take a collision-free launch $z_*$ exploding at time $T>0$ as
in paper I. One may arrange the exact lifetime by Newtonian
dilation, which multiplies times by the length factor to the
$3/2$ power. Enlarge the plateaus of the mask and momentum
window in (15) once to include neighbourhoods of $z_*$ and its
velocity reversal. For any finite list of present questions, start
at $\Phi_{T-\epsilon}z_*$ with momenta reversed. Take $\epsilon>0$
fixed so small that this position is outside every mask and the
forward flight of duration $T$ ends in the event. Indeed the
endpoint is the reversal of $\Phi_{-\epsilon} z_*$. This whole
flight is ordinary. It never reaches the singularity.

For a second starting point take a large dilation of a separated
centred configuration, at rest. In a fixed time it stays remote,
by Newtonian similarity, and misses the event. The two states
agree on every input in the list. Their total energies in absolute
value stay bounded by one fixed constant as the list varies, since
the first energy is conserved along the orbit and the second tends
to zero. This proves failure at zero even for an evolution with
unlimited memory which agrees on all ordinary arcs and uses (1)
as its present data. A rule excluding remote incoming preparations
would have to specify that restriction separately.

For positive actions, after fixing these two ordinary arcs launch
compact packets of width $\sqrt h$ at their initial points. The
initial list probabilities vanish for small enough $h$. For each
fixed arc the rms total energy tends to the absolute classical
energy, by differentiating the initial packet away from the pole.
The final readings approach one and zero by
[regular-tube localization](recoil-at-a-distance.md), since the
fixed arcs have positive minimum pair distances on the closed
interval. There is no uniform semiclassical claim about the tubes
as $\epsilon$ varies. Enlarge $E_0$ once to accommodate these energies.
Reversing the initial momenta back and conjugating the packets
gives the identical comparison with wait $-T$ as in §5.

Each flight in this comparison stays regular on its entire closed
interval. The margin from a singularity can shrink across flights.
Together with Theorem 1 this gives the positive-gap equivalence of
the ring. The ring requires arbitrarily fine input resolution on
a bounded region. The six-body test requires arbitrarily distant
input regions, or an extra datum for incoming motion.

## 7. Two exact distances from the kinematic observables

For a more quantitative comparison with the tangent groupoid, take
the positive fibres with $h\in\mathcal A_+=\mathcal A\cap(0,1]$
and the supremum of their operator norms. Let $\mathcal D$ be the
closure of finite sums $\sum_j c_j(h)D_{j,h}$ with real continuous
coefficients on $[0,1]$ and $D_j$ as in (1). We work with this
concrete space. We do not need a classification of continuous
sections on a curved configuration space. In particular **do not
adjoin the identity** to these localized tests.

For positive actions accumulating at zero, the distance of the
transported localized question from $\mathcal D$ is exactly
$$
       \frac12\quad\text{for the ring},\qquad
       1\quad\text{for the six-body return}.                    \tag{17}
$$
With a positive infimum both distances are zero by Theorem 1,
using a partition of unity in the action parameter for the local
approximations.

For the ring, the difference between the two input expectations
of any fixed finite sum tends to zero with $d$ by (7) and the
bounded coefficients. The output difference approaches one along
a diagonal sequence. The triangle inequality gives distance at
least $1/2$. For the six bodies the first launch of §6 is invisible
to the whole sum, not just close in response to a second launch.
Its transported expectation tends to one. The zero approximant
attains the bound one.

Here is the matching ring upper bound. Let $C_h$ now denote the
transported localized ring effect. Uniformly for $\|v\|\le1$,
the vectors $C_h v$ have bounded first position norm and bounded
scaled translational and rotational derivative norms. Indeed
the unevolved mask localizes position and its derivative is bounded,
the filters localize the momenta, and the scaled derivative of
the mask costs at most its unscaled bound. The potential is bounded.
Energy conservation therefore controls the derivatives during the
remaining evolution. Integrating translational velocity controls
position. This argument uses the order $U^* B_h U$ and only needs
these bounds *after* applying $B_h$.

Take a question $D_{R,h}$ with real mask one through $|X|\le R$,
and windows one through $|P|,|\mathcal J|\le R$, with smooth
cutoffs to zero by twice those radii. By the moment bounds and
a telescoping estimate on the contraction factors,
$\|(1-D_{R,h})C_h\|\le C/R$. Thus
$\|C_h-D_{R,h}C_hD_{R,h}\|\le2C/R$. For $D=D_{R,h}$,
$$
 -I/2\le D C_h D-D/2\le D^2-D/2\le I/2 .
$$
Letting $R$ tend to infinity proves (17). The ring loses resolution
but retains localization. The six-body return loses localization
itself. Adding a constant answer $1/2$ would obscure the second
distinction. It would not defeat either two-state test in (2).

## 8. What would make the axiom acceptable?

There is a way to state the extra assumption without specifying
any modulus, error or length in advance.

* Take the closure of the admitted lists of instantaneous probabilities
  in the topology of agreement on each fixed kinematic question.
  Include $h$ as a label if it is independently specified.
* Suppose these limiting data suffice for predictions after a
  finite wait. In particular, two sequences converging to the same
  data must give the same limiting probability for each delayed
  question. Include the all-zero local record if arbitrarily remote
  preparations are allowed. It stands for absence from every fixed
  window, not a normalized state at a finite point.

This **implies** (2). One can restrict to a countable dense list of
smooth masks and filters in supremum norm, since the elementary
effect error is bounded by the sum of the two mask errors and the
window errors. If (2) fails, pick pairs agreeing to within $1/n$
on the first $n$ questions and differing by more than $1/4$ at
the end. Compactness of $[0,1]$ and a diagonal subsequence supply
a common limit of all the inputs and different limiting outputs.
The total energy estimate (14) alone does not give this
sufficiency assumption. It says what a completed physical state
is allowed to forget. In particular a finite data law for each
$h>0$ separately need not descend to such a completion.

There are two reasons to hesitate.

1. For the ring the critical data are ordinary, reachable at finite
   position, speed and time. Continuity there asks comparatively
   little of a point mechanics. Yet the limiting matter is singular
   and rigid. One can forbid that source, forbid sequences of sharp
   launches, or resolve the incident side by an extra physical
   variable. If only a *single* law is at stake, asking for continuity
   there rules out the zero point law, while every fixed positive
   trial passes. It supplies no numerical scale.
2. For the six masses there is no need to change the inverse-square
   interaction or introduce a rigid source. Demanding that arrivals
   from outside every finite aperture play no role for a fixed wait
   is stronger. An incoming state with a tight pair can have enormous
   speed at fixed total energy. Treating its remote record as
   physically complete is precisely what Newtonian return invalidates.
   A finite impenetrable core can suppress this effect, but then
   the escape theorem for the point interaction is no longer an input.

This is also the distinction from the
[continuity test on optimized records](leibniz-continuity-records.md).
Here the output and its resolution stay fixed. In the ring example
one may even use a fixed smooth radial test alone. In the six-body
example the position mask and momentum window of the final event
are fixed jointly.

**Historical scope.** In the General Scholium Newton declines to
assign a cause for the properties of gravity that he has not
deduced from phenomena. See [Motte's translation in Chittenden's
1846 edition, Book III](../docs/classics/Newton_Principia_GeneralScholium_Motte1846_wikisource.md)
(passage beginning “Hitherto”) and the Latin quotation
“hypotheses non fingo” in [Newton Project NATP00385, paragraph
204](https://www.newtonproject.ox.ac.uk/view/texts/normalized/NATP00385#par204)
(normalized passage). This is a useful discipline for deciding where
to stop the inference. Neither passage states (2) or attributes
a quantum action to Newton.

## Consequence for STATE

**Reached for the two mathematical tests, narrowed for action
necessity.** A fixed positive ring needs no change of source to
give a discontinuity at a regular launch. A closed six-body
ensemble with no incoming streams cannot conserve classical
probability on ordinary states. Finite prediction at one accuracy
yields a common retention radius under the stated state permissions.
Both systems obstruct closure of finite kinematic questions under
a finite change of observation time down to zero action.

One fixed support and approach to its energy minimum supply the two
narrow incident bands, even using only positive temperatures. What
remains is to justify reproducibility under release, including a common
tolerance across refinements. Can a closed preparation with the release
agent and its recoil retained guarantee the needed impulse accuracy,
or must it retain enough noise or memory to evade the split?
No common action between different species, calibration of
$\hbar$ or Yang–Mills spectral gap follows from these results.
