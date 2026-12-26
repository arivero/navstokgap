# Newton's polygon cannot be halved

**Claude Opus 5.6, 24 December 2026.** In Proposition I of the *Principia* (Book I) a body moves freely
and is pushed towards a centre at equal intervals $\tau$. [An earlier note](a-step-that-can-be-divided.md)
asks that such a step consist of $N$ equal parts, and that each part change little when $N$ is large
(Premise D). Newton's own step was left open there. This note settles it by hand.

**Result.**

* **The rectangle.** Every interval $\tau$ has a circle around the centre with this property: every
  rectangle in the circle is a closed path of the body, with a push at each corner.
* **An exchange.** On these paths the step carries a short side to a long side and a long side to a
  short side. An exchange of two things has no half.
* **Points.** So no motion of points, done twice, gives Newton's step, if it is continuous or if it
  keeps the angular momentum and respects turns. No small motion of this kind gives it if it is done any
  number of times (Theorems 1 and 2). This holds for every attraction by a power of the distance except the
  spring.
* **Probabilities** add nothing. A part that gives probabilities is a motion of points.
* **Amplitudes** have a half, and small equal parts of every order, for every unit of action $h\gt0$. (Here
  and below $h$ is $\hbar$ divided by the mass.) The step
  is then the motion of an energy. For points it is the motion of no energy that respects turns.
* **Quantities.** If half a step carries place and velocity into quantities made of place and velocity, then place and
  velocity do not commute (section 3).
* **Other times.** Single pushes that come at random conserve no energy that holds a body of points. With
  amplitudes the same kind of pushes conserves one, and by the third law bodies that act on each other share
  the unit. The unit and the force fix the mean interval between the pushes (section 6).
* **Fields.** The same holds for a field with the interaction $\varphi^4$, if the parts respect translations
  (Theorem 5). Lattice Yang–Mills theory with pushes has no small equal parts that respect translations and
  common turns of space and colour. A free field is a collection of springs and gives no such reason.
* **How small can the unit be?** Let $N$ equal parts be unitary, commute with turns, move sharp states by
  little and enlarge their spread by at most a factor $1+\kappa/N$, with a fixed $\kappa$. Then
  $h\ge c\thinspace(k^2\tau)^{1/3}$ for the attraction $k/r^2$ per mass, with a positive number $c$ that depends
  on $\kappa$ (Theorem 4).
  For lattice
  fields the unit times the coupling is bounded in the same way (Theorems 6 and 7).
  On the physical gauge space Theorem 8 gives a bound for each fixed box,
  uniform in the number of parts. By the usual law of the
  running coupling, which is not proved, this number also sets the mass gap of Yang–Mills theory.

The premise of small equal parts therefore asks for amplitudes at the first proposition of the
*Principia*. As a statement on amplitudes alone it accepts every positive $h$. If the parts have to be
motions of sharp states, it gives a positive lower bound.

## 1. The rectangle

Let $x_n$ be the place of the $n$-th push and $f(r)$ the attraction per mass at the distance $r$,
continuous for $r\gt0$. The velocity is constant between two pushes, and each push changes it by $\tau f$
towards the centre. So

$$
x_{n+1}+x_{n-1}=g(\lvert x_n\rvert)\thinspace x_n,\qquad g(r)=2-\frac{\tau^2f(r)}r .                    \tag{1}
$$

Let $g(r_{\ast})=0$, that is $\tau^2f(r_{\ast})=2r_{\ast}$. A push at this distance sends the body to the
point opposite to the place of the push before, $x_{n+1}=-x_{n-1}$. If two successive places $x_0$ and
$x_1$ lie on the circle with the radius $r_{\ast}$, the next ones are $-x_0$, $-x_1$, $x_0$, $x_1$ and so
on. The path is a rectangle.

![A rectangle in a circle around the centre](newton-rectangle.svg)

The letters are Newton's. Without the push at $B$ the body would reach $c$. The push displaces it by $cC$,
parallel to $BS$ and twice as long. The four triangles at $S$ have equal areas.

For Newton's attraction $f=k/r^2$ the radius is $r_{\ast}=(k\tau^2/2)^{1/3}$. With the Sun at the centre
and one push a day it is $7.9$ million kilometres.

We ask that $f(r)/r$ be strictly monotone and take the value $2/\tau^2$. Then there is exactly one
$r_{\ast}$. Every attraction $k\thinspace r^p$ with $p\ne1$ is of this kind, for every $\tau$. For the
spring, $p=1$, the quotient is constant, and the step [can be divided](how-much-action-in-one-step.md) if
the interval is short.

**Proposition 1.** Let $x_0$ and $x_1$ not lie on a line through the centre. If the path returns after
four pushes, it is one of these rectangles.

*Proof.* By the law of equal areas no two successive places lie on a line through the centre. Let
$x_{n+4}=x_n$ and $g_n=g(\lvert x_n\rvert)$. Equation (1) at the places $1$ and $3$, and at the places $0$
and $2$, gives

$$
x_0+x_2=g_1x_1=g_3x_3,\qquad x_1+x_3=g_0x_0=g_2x_2 .
$$

Suppose $g_1\ne0$. Then $x_3$ is a multiple of $x_1$. So $x_1+x_3$ is a multiple of $x_1$ and of $x_0$,
and it is zero. Hence $x_3=-x_1$ and $g_3=g_1$, and $g_1x_1=g_3x_3=-g_1x_1$ gives $g_1=0$, a
contradiction. The same holds at every place. So all places lie on the circle, $x_2=-x_0$ and $x_3=-x_1$.
$\square$

## 2. Points

A state is the place $x_0$ of a push with the place $x_1$ of the next one, or with the velocity
$(x_1-x_0)/\tau$. The step $S$ carries $(x_0,x_1)$ to $(x_1,x_2)$. It has an inverse, both are continuous
where $x_1\ne0$, and it keeps $L=x_0\times x_1/\tau$. An equal part is a map $R$ of the states with
$R^N=S$. It commutes with $S$, because $RS=R^{N+1}=SR$.

**Theorem 1.** Let $0\lt L\lt r_{\ast}^2/\tau$. Let $R$ be a map of the states with this $L$ that commutes
with turns, and $R^N=S$. Then $N$ is odd, and $R$ carries the short sides of the rectangles to long sides
and the long sides to short sides.

*Proof.* From the centre the two sides of a rectangle are seen under the angles $\varphi$ and
$180^\circ-\varphi$, with $r_{\ast}^2\sin\varphi=\tau L$. So up to turns there are two states on
rectangles with this $L$. Let $a$ be the one on the short side and $b$ the one on the long side. $S$
exchanges them. Every state $u$ on a rectangle has $S^4u=u$. Then $S^4Ru=RS^4u=Ru$, and by Proposition 1
the state $Ru$ lies on a rectangle too. So up to turns $R$ maps the pair $a$, $b$ to itself. If $R$ kept
$a$ or $b$, so would $S=R^N$. Hence $R$ exchanges them, and $N$ is odd. $\square$

Here $R$ need not be continuous. If it is, it may change $L$ and prefer directions.

**Theorem 2.** Let $R$ be a continuous map of the states with $L\gt0$ in the plane, or with $L\ne0$ in
space, into themselves, and $R^N=S$. Then $N$ is odd, and $R$ carries the rectangles whose first side is
seen under a sufficiently small angle to rectangles whose first side is seen under an angle close to
$180^\circ$.

*Proof.* $R$ has the continuous inverse $R^{N-1}S^{-1}$. By Proposition 1 the states with $S^4u=u$ form
the set $Q$ of all states on the rectangles. $R$ commutes with $S^4$, so it maps $Q$ onto itself. In $Q$
the first side is seen under an angle $\varphi$ between $0$ and $180^\circ$, and states with the same
$\varphi$ differ by a turn. So $Q$ is a tube with two open ends, $\varphi\to0$ and $\varphi\to180^\circ$.
A continuous map of a tube onto itself with a continuous inverse keeps the two ends or exchanges them. $S$
turns $\varphi$ into $180^\circ-\varphi$ and exchanges them. If $R$ kept them, so would $R^N$. So $R$
exchanges them, and $N$ is odd. $\square$

**Corollary.** Each equal part $R$ of Theorem 2, however many there are, changes the angle $\varphi$ of
some rectangle with $\varphi=45^\circ$ or $\varphi=135^\circ$ by at least $45^\circ$.

*Proof.* Otherwise $R$ carries the states with $\varphi=45^\circ$ to angles below $90^\circ$, and those
with $\varphi=135^\circ$ to angles above $90^\circ$. $R$ exchanges the ends. So the image of the piece
$\varphi\lt45^\circ$ contains the end $\varphi\to180^\circ$. It is bounded by the image of the states with
$\varphi=45^\circ$, which stays below $90^\circ$. So it contains all states with $\varphi\ge90^\circ$, and
among them the images of states with $\varphi=135^\circ$. But $R$ is one to one. $\square$

So Premise D fails for points at every $\tau$.

**No energy.** The step is therefore the motion during $\tau$ of no energy that respects turns. The motion
during $\tau/2$ would be a half that keeps $L$ and commutes with turns.

**Almost all states.** A part that is defined for almost all states only does not escape. Fix $L$ and
count states that differ by a turn as one. The states then form a surface. Let $R$ be defined for almost
all points of this surface, let it map sets of measure zero to and from such sets, and let $R^N=S$ hold
almost everywhere. Take the inverse square and a rectangle with $\cos\varphi\gt\frac13$. The derivative of
two steps at $a$ has the determinant one and the trace $2-36\cos^2\varphi\lt-2$, so small deviations grow.
Hence $a$ has a neighbourhood in which no other state stays for ever, before and after, and $b$ lies
outside. Choose $\delta$ and $\varepsilon$ so that the points within $\delta+\varepsilon$ of $a$ lie in
it. Let $V_n$ be the set of states that stay within $\delta$ of $a$ during $n$ double steps, before and
after. It has a positive measure. Suppose that $R$ moves almost all states of the neighbourhood by less
than $\varepsilon$. It commutes with the steps, so it maps almost all states of $V_n$ into $V_{n-m}$, with
a number $m$ that depends on $\delta$ and $\varepsilon$ only. After $N$ parts almost all of them are still
within $\delta$ of $a$ if $n\ge mN$. But $S$ has carried them close to $b$. So each part, whatever $N$ is,
moves a set of positive measure by at least $\varepsilon$.

**Probabilities.** Suppose that a part gives only probabilities for the next state, and that $N$ parts
give $S$ with certainty. Let one part lead from $u$ to $v_1$ or to $v_2$. From both, the other $N-1$ parts
lead with certainty to $S(u)$. So $N$ parts from $v_1$, and also $N$ parts from $v_2$, end as one part
from $S(u)$ does. Hence $S(v_1)=S(v_2)$ and $v_1=v_2$. The part is a motion of points. If the outcomes are
continuously many, the argument holds for almost all of them.

## 3. Amplitudes

With amplitudes an exchange has a half. Done twice, the rule

$$
a\mapsto\tfrac12\bigl[(1+i)\thinspace a+(1-i)\thinspace b\bigr],\qquad
b\mapsto\tfrac12\bigl[(1-i)\thinspace a+(1+i)\thinspace b\bigr]                                      \tag{2}
$$

exchanges $a$ and $b$. After half a step the body is on a short side and on a long side with equal weight.
The whole step has such parts too. With a unit $h$ per mass it is $U=e^{-i\tau V/h}e^{-i\tau T/h}$, free
motion and then a push, where $T$ is the energy of the free motion and $V$ the potential energy, both per
mass. It is unitary for every $h\gt0$, even if $V$ is singular at the centre. By [Proposition 2 of the
earlier note](a-step-that-can-be-divided.md#2-amplitudes) it has a root $U^{1/N}$ of every order within
$2\sin(\pi/2N)$ of rest. The root is a function of $U$. It commutes with turns because $U$ does, so each
part keeps the angular momentum, as Newton's triangles do.

**Quantities.** Let the quantities of the body be made of its place and velocity by sums, products and
uniform limits, and let half a step carry them into quantities of the same kind and respect these
operations. If place and velocity commute, the quantities are continuous functions on the states, and the
half is a continuous motion of the states (Gelfand). By Theorem 2 there is no such half. So a half of this
kind exists only if place and velocity do not commute. With $h\gt0$ it exists. The products of functions
of the place and of the velocity that vanish far away then generate the compact operators, and
$A\mapsto U^{-1/2}AU^{1/2}$ is such a half.

## 4. The size of the circle and the unit

For the inverse square the rectangles have an angular momentum below
$L_{\ast}=r_{\ast}^2/\tau=(k/2)^{2/3}\tau^{1/3}$ per mass. This is less than one unit $h$ if
$\tau\lt4h^3/k^2$. For an electron and a proton the bound is $9.7\cdot10^{-17}$ seconds, and there
$r_{\ast}$ is two Bohr radii. So with a unit of action a short enough interval hides all rectangles below
one unit of angular momentum. With $h=0$ no interval does.

What happens if $h$ is much smaller than $L_{\ast}$? We say that amplitudes $\psi_h$ are sharp at a state
$u$ if for $h\to0$ the joint probability of place and velocity concentrates at $u$.

**Theorem 3.** Keep $\tau$ fixed, let $N$ be even, and for every $h$ let $R_h$ be a root of $U_h$ that
commutes with turns, $R_h^N=U_h$. Then for $h\to0$ some amplitudes that are sharp at a state on a
rectangle are carried by $R_h$ into amplitudes that are not sharp at any state.

*Proof.* Take the rectangles with one value of $L$, $0\lt L\lt L_{\ast}$. Suppose that $R_h$ carries all
amplitudes that are sharp at a state on them into sharp ones. Amplitudes that are sharp at the same $u$
then go to the same state $\rho(u)$, because a sum of two of them, with a suitable phase, is sharp at $u$
too. $R_h$ commutes with turns, so $\rho$ commutes with turns and keeps $L$. $U_h$ carries amplitudes
sharp at $u$ into amplitudes sharp at $S(u)$, because the attraction is smooth near $r_{\ast}$. The same holds at $\rho(u)$, whose next push is
not at the centre because $L\ne0$. So $\rho$ commutes with $S$. As in Theorem 1, $\rho(u)$ returns after four steps and lies on a rectangle with the
same $L$, so up to turns $\rho$ maps the pair $a$, $b$ to itself. And $\rho^N=S$ exchanges them, which an
even power of a map of two things to themselves cannot do. $\square$

So for a small $h$ half a step is no motion of sharp states. This gives a lower bound for the unit.
Measure places in units of $r_{\ast}$ and velocities in units of $r_{\ast}/\tau$. Call an amplitude
$\delta$-sharp at a state $u$ if a joint reading of place and velocity finds the body within the distance
$\delta$ of $u$ with a probability of at least $1-\delta$. (The joint reading uses packets with the area
$h$ of place and velocity.)

A motion under a smooth force enlarges distances between states during $\tau/N$ at most by a factor
$1+\kappa/N$. For small $h$ one expects that it carries $\delta$-sharp amplitudes into
$(1+\kappa/N)\delta$-sharp ones, with a slightly larger $\kappa$, if $\delta\ge(h/L_{\ast})^{1/4}$,
because the error of the classical picture in one part is of the order of $h/N\delta^2$. We ask the same
of the parts.

**Theorem 4.** Let the attraction be $k/r^2$. For every $\kappa$ and every $\delta_1\gt0$ there is a
number $c\gt0$ with this property. Let the step consist of $N$ equal unitary parts that commute with
turns, with any $N$. Let each part carry every amplitude that is $\delta$-sharp at a state $u$ into one
that is $(1+\kappa/N)\delta$-sharp at a state nearer than $\frac12$ to $u$, for all $u$ within $\delta_1$
of a rectangle and all $\delta$ between $(h/L_{\ast})^{1/4}$ and $\delta_1$. Then

$$
h\ge c\thinspace(k^2\tau)^{1/3} .                                                                              \tag{3}
$$

The number $c$ depends on $\kappa$ and $\delta_1$ alone, and not on $N$, $k$ or $\tau$.

*Proof.* In the units above everything depends on $h/L_{\ast}$ only. Suppose that there is no such $c$.
Then there are parts $R$ with these properties, with some $N$, for a sequence $h/L_{\ast}\to0$. Let $a$ be
a state on the short side of a rectangle with $L=\frac12L_{\ast}$, and let $\psi$ be sharp at $a$, that is
$\delta$-sharp with $\delta\to0$ slowly.

The amplitudes $U^i\psi$ are sharp at $S^i(a)$, because the attraction is smooth near $r_{\ast}$. After
$j\le N$ parts they are still sharp, since $(1+\kappa/N)^j\le e^\kappa$. Let $R^jU^i\psi$ be sharp at
$u_j^i$. For $j=0$ this is $S^i(a)$. We show that $u_j^i$ stays close to $S^i(a)$, up to a turn that
depends on $j$, uniformly in $j\le N$.

Let this hold for $j$. A part moves each state by less than $\frac12$. So the place $x+v$ of the next
push, for the state $u_{j+1}^i=(x,v)$, stays at a distance of more than $1-\frac{\sqrt2}2-\frac1{100}$
from the centre, and there the attraction is smooth. Since
$R^{j+1}U^{i+1}\psi=U\thinspace R^{j+1}U^i\psi$, the state $u_{j+1}^{i+1}$ is close to $S(u_{j+1}^i)$. The
amplitudes $\psi$ and $U^4\psi$ are both sharp at $a$, and so is their sum with a suitable phase. We
follow the sum like the other amplitudes. By the same count it is still sharp after $j+1$ parts. So
$u_{j+1}^4$ is close to $u_{j+1}^0$, with an error that does not grow with $j$. The state $u_{j+1}^0$ thus
returns after four steps, up to an error that goes to zero. The parts keep the distribution of $L$, so its
$L$ is close to $\frac12L_{\ast}$. By Proposition 1 it is close to a rectangle with this $L$, that is to
$a$ or to $b$, up to a turn. On the two sides the speeds are $2\sin15^\circ$ and $2\cos15^\circ$. They
differ by $\sqrt2$, more than a part can move. So $u_{j+1}^0$ is close to $a$, up to a turn, and the other
states follow.

For $j=N$ the amplitude $R^N\psi=U\psi$ would be sharp close to $a$, up to a turn. But it is sharp at
$S(a)$, which is $b$ up to a turn. $\square$

**The three facts used above.** Put $\epsilon=h/L_{\ast}$. In the units above place and velocity obey
$x_jv_k-v_kx_j=i\epsilon\delta_{jk}$, and one step is $U=e^{-iV(x)/\epsilon}e^{-iv^2/2\epsilon}$ with the
potential $V$ of the pushes. A joint reading gives the distributions of $x$ and of $v$, each blurred by an
amount of the order $\sqrt\epsilon$. So for $\epsilon\to0$ amplitudes $\psi$ are sharp at $(x_0,v_0)$
exactly if $x$ concentrates at $x_0$ and $v$ at $v_0$. Then $e^{is\cdot x}\psi$ is close to
$e^{is\cdot x_0}\psi$ in norm, and $e^{is\cdot v}\psi$ to $e^{is\cdot v_0}\psi$, for every fixed $s$. A packet of
the area $h$ at $u$ is $\delta$-sharp with $\delta=\epsilon^{1/4}$ for small $\epsilon$.

1. **One step.** $U$ carries sharp amplitudes along $S$ if the next push is not at the centre. Free motion
   keeps the distribution of $v$ and turns $x$ into $x+v$. The identity
   $e^{is\cdot(x+v)}=e^{i\epsilon s^2/2}e^{is\cdot x}e^{is\cdot v}$ shows that the place concentrates at
   $x_0+v_0$. The push keeps the place and turns $e^{is\cdot v}$ into
   $e^{i[V(x)-V(x+\epsilon s)]/\epsilon}e^{is\cdot v}$. The first factor has absolute value one, and
   where $V$ is smooth it tends to $e^{-is\cdot\nabla V(x)}$. The place is near $x_0+v_0$ with a
   probability near one, so $v$ concentrates at $v_0-\nabla V(x_0+v_0)$.
2. **Sums.** If two amplitudes are $\delta$-sharp at $u$ and $u'$, and a sum of them with norm at least
   $\sqrt2$ is $\delta$-sharp after division by its norm, then $u$ and $u'$ are nearer than $4\delta$, for
   small $\delta$. Let the sum be sharp at $w$ and suppose the contrary. The balls of radius $\delta$ around
   $u$ and $u'$ do not meet, and one of them, say that of $u'$, does not meet the ball of $w$. In this
   ball a reading of the sum and of the first amplitude finds the body with a probability of at most
   $\delta$. The square root of this probability is a norm, so for the second amplitude it is at most
   $3\sqrt\delta$. But it is at least $\sqrt{1-\delta}$. In the proofs above both amplitudes are sharp at
   the same state. A phase makes the norm of their sum at least $\sqrt2$, and then the sum is
   $2\delta$-sharp there.
3. **Angular momentum.** $L$ concentrates at its value in $u$. In the plane $L=x_1v_2-x_2v_1$, and
   $e^{isL}$ is the turn by the angle $s\epsilon$. In space each component is of this form. A turn is a
   product of three shears,
   $e^{isL}=e^{-iax_2v_1}e^{ibx_1v_2}e^{-iax_2v_1}$ with $a=\tan(s\epsilon/2)/\epsilon$ and
   $b=\sin(s\epsilon)/\epsilon$. In each factor the two quantities commute, so the factor acts on $\psi$
   like its value at $(x_0,v_0)$. For $\epsilon\to0$ this gives $e^{isL}\psi\simeq e^{isL(u)}\psi$.

The errors depend on $\epsilon$, on the probabilities outside small balls and on the smoothness of $V$ at
the next push. So they are uniform for all states in a bounded region whose next push stays away from the
centre. $\square$

The power in (3) is fixed by dimensions. What the theorem adds is that $c$ is positive
and serves every $N$. The assumption on the parts carries the weight. It asks of them what ordinary
motions do. Since it is empty for $h\gt\delta_1^4L_{\ast}$, the number $c$ is at most
$0.63\thinspace\delta_1^4$.

The proof gives no value for $c$, and a direct estimate along the same lines would give a very small one.
[A calculation in one
example](https://github.com/arivero/chatpublic/tree/main/discussions/2026-12-24-divisible-time#how-small-can-the-unit-be)
shows the size. The best of all halves brings a round packet on the short side into one packet with the
probability $0.92$ for $h=0.25\thinspace L_{\ast}$, $0.71$ for $0.1\thinspace L_{\ast}$ and $0.5$ for
$0.05\thinspace L_{\ast}$. For an electron and a proton (3) says that $\tau$ is at most
$2.4\cdot10^{-17}/c^3$ seconds. For the Earth and the Sun the same bound is $3\cdot10^{-217}/c^3$ seconds.
So one finite step for bodies of every mass in the same attraction, with one unit of action $mh$, does not
agree with parts of this kind.

Larger circles carry other patterns. At $L\simeq0.71\thinspace k^{2/3}\tau^{1/3}$ the step carries three
states into each other in a circle, and small parts are excluded there as well (section 5).

## 5. A larger circle: one third of a turn

Take the inverse square and a regular polygon of radius $r_0$ with the angle $\varphi$ per step. Then
$\kappa=\tau^2k/r_0^3=2(1-\cos\varphi)$. In complex numbers put $x_n=r_0e^{in\varphi}(1+\zeta_n)$.
Equation (1) becomes

$$
e^{i\varphi}\zeta_{n+1}+e^{-i\varphi}\zeta_{n-1}-2\zeta_n
=\kappa\Bigl[\tfrac12\zeta_n+\tfrac32\bar\zeta_n
-\tfrac38\zeta_n^2-\tfrac34\zeta_n\bar\zeta_n-\tfrac{15}8\bar\zeta_n^2+\dots\Bigr] .
$$

At fixed $L$ the linear part has the solutions
$\zeta_n=\alpha e^{i\theta n}+\beta\bar\alpha e^{-i\theta n}$ with

$$
\cos\theta=3\cos\varphi-\cos^2\varphi-1,\qquad
\beta=\frac{2}{3\kappa}\Bigl(2\cos(\varphi+\theta)-2-\frac\kappa2\Bigr) .
$$

So the small oscillations of the distance turn by $\theta$ in each step. For $\cos\varphi=(3-\sqrt7)/2$
this is $\theta=120^\circ$. There $\varphi\simeq79.8^\circ$, $\kappa=\sqrt7-1$, $\beta\simeq-1.906$ and
$L\simeq0.706\thinspace k^{2/3}\tau^{1/3}$. The quadratic terms with $e^{-2i\theta n}=e^{i\theta n}$ then
act on $\alpha$ again and change it in each step by $ic\thinspace\bar\alpha^2$, with

$$
2c\bigl[\sin(\varphi+\theta)-\beta^2\sin(\varphi-\theta)\bigr]=\tfrac38\kappa\thinspace(1+\beta)(5-2\beta+5\beta^2),\qquad
c\simeq-3.76 .
$$

Let a part of $S$ keep $L$ and commute with turns, and count states that differ by a turn as one. For a
slightly different $L$ the angle is $120^\circ+\delta$, and three steps carry $\alpha$ to
$\alpha+3i(\delta\alpha+c\bar\alpha^2)$, up to terms of third order, if $\alpha$ is corrected by suitable
quadratic terms. So besides $\alpha=0$ three states
with $\lvert\alpha\rvert\simeq\lvert\delta/c\rvert$ return after three steps, and each step carries them
into each other. They are isolated. A part that moves states near them by less than their distance
commutes with three steps, so it keeps each of them. Then $S$ would keep them too, a contradiction.

## 6. Pushes at other times

Newton's pushes come at equal intervals. Let a force act by single finite pushes with free motion between
them, and let place and velocity be the only quantities. The pushes can come in three ways.

| The pushes come | For points | With amplitudes |
|:--|:--|:--|
| at equal intervals | no half, and no central energy whose motion is the step (section 2) | equal parts of every order, and an energy |
| at random, at a finite rate | no energy that holds a body (Proposition 2) | an energy is conserved exactly |
| at definite places | possible, if each push depends on the velocity | possible |

**Proposition 2.** Let the pushes come at random and without memory, at a rate that is bounded along every
flight, and let $V$ be continuous. If $E=\frac12v^2+V(x)$ keeps its value in every case, then $V$ is
constant along each free flight. In a lasting equilibrium with a finite mean of $E^2$ the same holds for
the flights that occur, if only the mean of $E$ is conserved for every state.

*Proof.* With a positive probability no push comes for some time. The velocity is then constant, so $V$ is
constant along the flight. In the second case the mean of $(E_t-E_0)^2$ equals the change of the mean of
$E^2$, because the mean of $E_t$ for a given first state is $E_0$. In equilibrium this change is zero, so
$E$ keeps its value in almost every case. $\square$

If the mean push is that of the force $-\nabla V$, the mean of $E$ grows, by half the mean square of the
pushes per unit of time. Poincaré objected to Lesage's theory of gravity that random impacts of this kind
would heat the Earth ([*Science and Method*](https://www.gutenberg.org/ebooks/39713), "The Theory of
Lesage", read).

**What conservation needs.** Let the law of a push depend on the place alone, not on the velocity. The
density $f(x,v)$ of the body then obeys

$$
\partial_tf+v\cdot\nabla f=\sum_\Delta w(x,\Delta)\bigl[f(x,v-\Delta)-f(x,v)\bigr] ,                            \tag{4}
$$

where $w(x,\Delta)$ is the rate of the push $\Delta$ at the place $x$.

**Proposition 3.** The mean of $\frac12v^2+V(x)$ is conserved for every $f$ exactly if

$$
\sum_\Delta w\thinspace\Delta=-\nabla V,\qquad\sum_\Delta w\thinspace\lvert\Delta\rvert^2=0 .                   \tag{5}
$$

So if there is a force, some of the rates are negative.

*Proof.* A push $\Delta$ changes $\frac12v^2$ by $v\cdot\Delta+\frac12\lvert\Delta\rvert^2$, and in flight
$V$ changes at the rate $v\cdot\nabla V$. The mean is conserved for every $f$ exactly if
$v\cdot(\sum w\Delta+\nabla V)+\frac12\sum w\lvert\Delta\rvert^2=0$ for all $x$ and $v$. $\square$

Points have positive rates, so (5) leaves them no force. If the law of a push may depend on the velocity,
positive rates can keep the mean of the energy for every state, by pushes that speed the body up downhill
and brake it uphill. By Proposition 2 the energy then fluctuates, and the state is no lasting equilibrium.
Quantum mechanics has the form (4), with rates of both signs. For $V=A\cos kx$ Wigner's density obeys (4)
with the two pushes $\pm\frac12hk$ and the rates $\pm\frac Ah\sin kx$. They fulfil (5). This is known as
the formulation of quantum mechanics with signed particles
([1509.06708](https://arxiv.org/abs/1509.06708), abstract read).

Pushes at definite places are Newton's too. A body that crosses a thin space between two parallel planes
gets a push at right angles to them (Book I, Proposition XCIV). The square of the velocity in this
direction changes by a fixed amount, so the push depends on the velocity. Elastic walls are of this kind
too.

**Amplitudes.** Let $V(x)=\sum_k\nu_ke^{ikx}$ with a finite sum of $\lvert\nu_k\rvert$. The wave $e^{ikx}$
changes the velocity by $hk$, whatever the velocity is. Schrödinger's motion is the sum over all histories
of free flights and such pushes at random times, where a push has the amplitude $-i\nu_k/h$ per unit of
time. This is known (Maslov and Chebotarev, after [Combe and others
1982](http://www.numdam.org/item/RCP25_1982__30__134_0/), pp. 138 and 144, read). The pushes are finite,
their rate is finite, and $\frac12v^2+V$ is conserved exactly. Each push is $h$ times a wave number of the
force, so $h=0$ allows none.

**One unit.** Let two bodies with the masses $m_1$, $m_2$ and the units $h_1$, $h_2$ per mass act on each
other by $V(x_1-x_2)$. The wave $e^{ik(x_1-x_2)}$ changes their velocities by $h_1k$ and $-h_2k$. By the
third law the two pushes are opposite, so $m_1h_1=m_2h_2$. All bodies that act on each other share the
unit of action $mh$. ([The recoil note](recoil-shares-the-unit.md) derives this without a law of motion
for the bodies.)

**The unit and the interval.** In this representation the pushes come at the total rate

$$
\Gamma=\frac1h\sum_{k\ne0}\lvert\nu_k\rvert .                                                                  \tag{11}
$$

So the force and the unit fix the mean interval $1/\Gamma$ between pushes, and the force and the interval fix
the unit. If at most $\Gamma$ pushes per unit of time are available, then
$h\ge\frac1\Gamma\sum_{k\ne0}\lvert\nu_k\rvert$. For $h\to0$ the pushes $hk$ become small and their number
grows without end. A push times its rate has the size of the force and stays the same. A continuous force on
points is this limit.

The factor $e^{-iV\tau/h}$ of one push at a regular time is the sum of the terms $(-iV\tau/h)^n/n!$, and the
largest ones have $n$ close to $\lvert V\rvert\tau/h$. (These are powers of $V$. The sum in (11) is infinite
for the attraction $k/r^2$.) At $r_{\ast}$ this number is
$2L_{\ast}/h$, and the bound (3) limits it to $2^{1/3}/c$. A step with ordinary parts contains few orders of the
force.

Two unit charges at the distance $r$ have the energy $e^2/r$. During the time $r/c$ that light needs from one
to the other the same number is $e^2/\hbar c\simeq1/137$, at every distance. For the Earth
and the Sun it is $2.5\cdot10^{70}$. Here $\hbar$ is the common unit $mh$.

So a force by single pushes that come at random goes together with a conserved energy that holds the body
only if there are amplitudes and a positive unit.

## 7. Fields

The argument reaches fields with an interaction. Let a real field $\varphi$ live on the nodes of a
periodic box, with the potential $V(\varphi)=\frac12m^2\varphi^2+\frac14\lambda\varphi^4$, $m\ge0$,
$\lambda\gt0$, and the usual energy of its gradient. Let it move freely and get its pushes at equal
intervals $\tau$, with $m\tau\lt2$. A uniform field $x$ then obeys

$$
x_{n+1}+x_{n-1}=2x_n-\tau^2\thinspace V'(x_n),\qquad V'(x)=m^2x+\lambda x^3 .                                 \tag{6}
$$

**Theorem 5.** Let $R$ be a map of the states of the field that carries uniform states into uniform
states, as every map does that respects translations, and let $R^N$ be the step. Then $N$ is odd, and $R$
exchanges the two uniform states in which the field goes from $x$ to $-x$ and from $-x$ to $x$, with
$\lambda x^2=4/\tau^2-m^2$.

*Proof.* Let a uniform state return after two steps, so its values alternate between $x_0$ and $x_1$. Then
$2x_1=2x_0-\tau^2V'(x_0)$ and $2x_0=2x_1-\tau^2V'(x_1)$. The sum gives $V'(x_0)+V'(x_1)=0$. $V'$ is odd
and strictly increasing, so $x_1=-x_0$, and $4x_0=\tau^2V'(x_0)$. So exactly three uniform states return
after two steps: rest, and the two states of the theorem, which the step exchanges. $R$ commutes with the
step. So it maps these three states to themselves, and it keeps rest, the only one that the step keeps. If
it kept one of the other two, so would the step. Two of them cannot go to the same state, because the step
is one to one. So $R$ exchanges them, and $N$ is odd. $\square$

**Yang–Mills fields.** Put $SU(2)$ matrices $U_i$ on the links of a periodic cubic lattice with the
spacing $a$. Each link turns freely during $\tau$, and the energy of the plaquettes gives the pushes.
States that respect translations and the common turns of the cube in space and colour have
$U_i=e^{i\theta\sigma_i/2}$, with one angle $\theta$ and one speed $\omega$ per step for all links. They
satisfy the law of Gauss, because each $U_i$ commutes with its electric field. A node has three links with the
kinetic energy $a\dot\theta^2/2g^2$ and three plaquettes with the energy $\frac4{g^2a}(1-P)$, where
$P=1-2\sin^4(\theta/2)$ is half the trace. So a push changes the speed by

$$
-16\thinspace(\tau/a)^2\sin^3(\theta/2)\cos(\theta/2) .                                                          \tag{7}
$$

For small $\theta=agx$ this is the equation $\ddot x=-2g^2x^3$ of the uniform field
$A_i^a=x\thinspace\delta_i^a$. The pushes vanish at $\theta=0$ and $\theta=\pi$. So with the speed
$\omega=\pi$ the field passes $0,\pi,2\pi,3\pi$ and returns after four steps, since $\theta$ has the period
$4\pi$. The derivative of two steps at these states has the determinant one and the trace
$2+16(\tau/a)^2$. It has no eigenvalue one, and the same holds for four steps. So no other state of this
kind nearby returns after four steps. A part that respects the symmetries and moves these states by little
keeps them, and then the step would keep them too. **So lattice Yang–Mills theory with pushes has no small
equal parts, for any ratio of $\tau$ and $a$.** Every larger gauge group contains such an $SU(2)$.

**Free fields** have $\lambda=0$. They are springs, and their step can be divided for short intervals. So
a free field gives no reason for amplitudes, and an interaction does.

**The unit.** For amplitudes of the field $\varphi$ measure $\varphi$ in units of $1/\sqrt\lambda\tau$ and
its velocity in units of $1/\sqrt\lambda\tau^2$. The unit of action then becomes the number
$\epsilon=h\lambda\thinspace(\tau/a)^3$. Call an amplitude $\delta$-sharp at a state $u$ if at every single
node a joint reading finds the field and its velocity within $\delta$ of $u$ with a probability of at least
$1-\delta$.

**Theorem 6.** Let the field of Theorem 5 live on a periodic lattice, and keep $m\tau\lt2$ and $\tau/a$
fixed. For every $\kappa$ and every $\delta_1\gt0$ there is a number $c\gt0$ with this property. Let the
step consist of $N$ equal unitary parts that commute with translations. Let each part carry every amplitude
that is $\delta$-sharp at a state $u$ into one that is $(1+\kappa/N)\delta$-sharp at a state whose field and
velocity differ from those of $u$ by less than $x/2$ at every node, for all $u$ within $\delta_1$ of the
exchanged states and all $\delta$ between $\epsilon^{1/4}$ and $\delta_1$. Here $x$ is the value of Theorem 5
in the units above. Then

$$
h\lambda\thinspace(\tau/a)^3\ge c .                                                                              \tag{8}
$$

The number $c$ depends on $\kappa$, $\delta_1$, $m\tau$ and $\tau/a$, and neither on $N$ nor on the number of
nodes.

*Proof.* Suppose the contrary, take a sequence with $\epsilon\to0$, and let $\psi$ be sharp at the exchanged
state $u$. Facts 1 and 2 of section 4 hold at every node, with errors that do not depend on the number of
nodes, because a push depends on a node and its neighbours alone. Let $R^j\psi$ be sharp close to $u$. Then
$R^{j+1}\psi$ is sharp at a state $w$ whose field and velocity differ from those of $u$ by less than $x$. For a
translation $T$ the amplitudes $\psi$ and $T\psi$ are both sharp at $u$. As in Theorem 4 their sum shows that
$w$ is close to $Tw$. So $w$ is nearly uniform. In the same way $U^2\psi$ shows that $w$ nearly returns
after two steps. Hence $w$ is close to one of the three uniform states of Theorem 5, and their fields are
$x$, $0$ and $-x$. So $w$ is close to $u$. For $j=N$ the amplitude $U\psi$ would be sharp close to $u$. But
it is sharp at the other exchanged state. $\square$

**The same for gauge links.** Let $\omega_a$ be the electric field of a link times $\tau g^2/a$, so that it is
the speed of the link per step, and put $\epsilon=hg^2\tau/a$. Then
$[\omega_a,U]=\frac12\epsilon\thinspace\sigma_aU$ and
$[\omega_a,\omega_b]=-i\epsilon\thinspace\varepsilon_{abc}\omega_c$. The free motion $F=e^{-i\omega^2/2\epsilon}$ of one step
keeps every $\omega_a$, and it turns the link by

$$
F^{\ast}UF=e^{-3i\epsilon/8}\thinspace e^{i\sigma\cdot\omega/2}\thinspace U ,                                  \tag{9}
$$

because $[\omega^2,U]=\epsilon\thinspace(\sigma\cdot\omega)U-\frac34\epsilon^2U$, and $\sigma\cdot\omega$
commutes with $\omega^2$. A push is a phase that depends on the links. It adds to $\omega_a$ exactly the
classical change, a smooth and bounded function of the links nearby. Call an amplitude $\psi$ of the links
$\delta$-sharp at a state $(U_0,\omega_0)$ if at every link the norms of $(U-U_0)\psi$ and
$(\omega_a-\omega_{0a})\psi$ are at most $\delta$.

**Theorem 7.** Keep $\tau/a$ fixed. There is a number $d\gt0$, and for every $\kappa$ and every
$\delta_1\gt0$ there is a number $c\gt0$, with this property. Let one step $W$ of $SU(2)$ lattice Yang–Mills
theory consist of $N$ equal unitary parts that commute with translations and with the common turns of the
cube in space and colour. Let each part carry every amplitude that is $\delta$-sharp at a state $u$ into one
that is $(1+\kappa/N)\delta$-sharp at a state nearer than $d$ to $u$ at every link, for all $u$ within
$\delta_1$ of the four states of (7) and all $\delta$ between $\epsilon^{1/4}$ and $\delta_1$. Then

$$
hg^2\thinspace\tau/a\ge c .                                                                                    \tag{10}
$$

The numbers $c$ and $d$ depend neither on $N$ nor on the number of nodes.

*Proof.* By (9) and the formula for the push, $W$ carries an amplitude that is $\delta$-sharp at $u$ into
one that is $C(\delta+\epsilon)$-sharp at $S(u)$. Here and below $C$ depends on $\tau/a$ and $\kappa$ alone.
Sums behave as in section 4. Let $\psi$ and $\psi'$ be $\delta$-sharp, and let a quantity $A$ of a link have
the values $\alpha$ and $\alpha'$ in their states. Then
$\lvert\alpha-\alpha'\rvert\lvert\langle\psi',\psi\rangle\rvert\le2\delta$, so the amplitudes are nearly
orthogonal if the values are far apart. If the sum of the two, divided by its norm, is $\delta$-sharp as well,
this gives $\lvert\alpha-\alpha'\rvert\le7\delta$.

Let $\psi$ be $\epsilon^{1/4}$-sharp at one of the four states $u$. A product of narrow packets on the links
is of this kind. Its moved and turned copies are $C(\delta+\epsilon)$-sharp at $u$. We follow $R^j\psi$
together with $R^jW^4\psi$, with these copies, and with their sums. If all of them are sharp close to $u$ for one $j$, then
$R^{j+1}\psi$ is sharp at a state $w$ near $u$. As in Theorem 6 the state $w$ respects the symmetries and
returns after four steps, up to errors $C\delta$. Among the states with the symmetries $u$ is the only one in
its neighbourhood that returns, and the derivative of four steps has no eigenvalue one there. So for a
suitable $d$ the state $w$ lies within $C\delta$ of $u$. For $j=N$ the amplitude $R^N\psi=W\psi$ would be sharp
close to $u$, but it is sharp at the next of the four states. This is impossible if $\epsilon$ is small.
$\square$

The theorem speaks of amplitudes of all link variables. Amplitudes that
obey the law of Gauss are spread over all gauge copies of a state, and none of them is sharp in this sense.
At $\theta=\pi$ the push of one plaquette has the phase $8(\tau/a)/hg^2$. This is the number $n$ of section 6,
and Theorem 7 bounds it, as (3) does for Newton's polygon.

### Equal parts on the Gauss-invariant space

**Theorem 8 (26 December 2026, continuation of 6.1 Sol Max).**
Fix a finite periodic spatial box with $V$ vertices, three side lengths
at least three, and $\tau/a>0$. Use the gauge step of (7) and (9),
with the phase and the free turn in the order giving free motion first.
Here $h$ is the action entering the gauge commutator and
$\epsilon=hg^2\tau/a$. There is a gauge-invariant localization test,
given below, for which the conclusion $\epsilon\ge c_V>0$ holds on
$$
 {\cal H}_{\rm phys}=L^2(SU(2)^{3V})^{SU(2)^V}.
$$
The hypotheses are the following. On this space $R^N=W$ is a root
by one unitary $R$ commuting with translations and the proper lattice
turns. For some fixed $\kappa\ge0,\delta_1>0$, whenever a unit vector
is $\delta$-localized at a reduced point near the launch orbit,
$\epsilon^{1/4}\le\delta\le\delta_1$, its image is
$(1+\kappa/N)\delta$-localized at a reduced point displaced by less
than $d_V$. We choose $d_V$ sufficiently small below. The constant
is uniform in the number of parts, with no assertion of uniformity
in $V$. The localization assumption is a dynamical premise on the
parts. Spectral roots alone need not satisfy it.

**Reduced return.** Use space-fixed electric vectors in the frame at
the starting end of each directed link. Under a gauge rotation $g_x$
they transform by $\operatorname{Ad}g_x$, and
$U_{xi}\mapsto g_x U_{xi}g_{x+i}^{-1}$. On the four states of (7)
the outgoing electric vectors at each vertex are $\pi e_i$ in
speed units. The incoming vectors transported to this vertex have
the same three values, so the Gauss moment map is zero. Preserving
the triad forces each $g_x$ to be central. Preserving the links then
forces a common sign. This stabilizer is exactly the ineffective
kernel of the action. In particular the phase point is regular even
when the configuration alone has extra stabilizers.

Comparing the states at $\theta$ and $\theta+2\pi$ requires opposite
signs across every edge. The checkerboard signs give this gauge
transformation precisely when every period is even. They keep all
electric vectors unchanged. An odd period forbids it by multiplication
around that cycle. The plaquette half traces at zero and $\pi$ are
respectively $1$ and $-1$. Thus the reduced return period $p$ is two
in the first case and four otherwise. Write $u$ for the launch class
at zero, $S$ for the reduced step and $\mathcal B$ for the finite
translation and proper rotation group of the box.

We need isolation among symmetry-fixed classes, including perturbations
of all the links. The effective gauge group acts freely near the orbit.
The moment map there has full rank since the differentials of its
components are symplectic contractions with the independent action
vectors. Take a normal slice to the orbit in the zero level using a
metric invariant under gauge and lattice transformations. The slice
maps diffeomorphically to a neighbourhood in the quotient by the
inverse function theorem and compactness. Lift the lattice turns by
the common colour turns fixing the representative. Their binary
ambiguity is in the common central kernel. These lifts and translations
preserve the slice. Every invariant tangent class has an invariant
representative, either by that slice or by averaging over the finite
group.

Translation invariance of a tangent representative forces constant
link variations in each direction. The half-turn around axis $i$
keeps its directed links and forces both variations on them to be
parallel to $e_i$. Reversing another link replaces its momentum by
minus its parallel transport to the other end. For axial variations
that transport commutes with the link. Thus even on a rectangular
box the fixed tangent lies in the three angle-speed planes
$(\theta_i,\omega_i)$. A cube also identifies the three planes
diagonally. All six axial variations before the permutation
restrictions satisfy linearized Gauss. None is a nonzero pure gauge
variation: a spatially constant representative of a gauge tangent
comes by averaging its infinitesimal gauge parameter over translations,
and a constant gauge rotation changes the electric vectors transversely.
These axial families exhaust the local fixed set by the fixed-set
chart for a finite group (use the exponential of an averaged metric).
This argument includes nearby classes with changed holonomies.
It makes no claim of isolation in directions breaking the symmetries.

For unequal axial angles the half trace in plane $ij$ is
$1-2\sin^2(\theta_i/2)\sin^2(\theta_j/2)$.
The push along $i$ is therefore
$$
 -8(\tau/a)^2\sin(\theta_i/2)\cos(\theta_i/2)
          \sum_{j\ne i}\sin^2(\theta_j/2).
$$
At the cycle its mixed derivatives with respect to the other angles
vanish. The diagonal derivatives of the push alternate between zero
and $8(\tau/a)^2$. Hence on every plane the two-step derivative has
determinant one and trace $2+16(\tau/a)^2$. For the even box the
checkerboard identification has identity differential on these
parameters. For the other boxes square the two-step derivative. In
either case the return derivative has no fixed vector on the
symmetry-fixed tangent. This also proves the local classical
obstruction. A symmetry-preserving root commutes with $S^p$, so
a sufficiently small first displacement of $u$ must fix $u$.

**Physical localization.** Put $Q=SU(2)^{3V}$ with its product
bi-invariant metric. Use finitely many real, smooth, gauge-invariant
observables $F_i$ on $T^*Q$ with compact momentum support. Take
coordinates on a tube about each cycle orbit modulo gauge, multiplied
by a cutoff equal to one on a smaller tube. Include the cutoff itself
for each disjoint tube and take all lattice translates and turns of
the list. Such coordinates exist on the full phase-space tubes by the
same free-action argument. Restricting to the Gauss surface gives
local coordinates there. The list separates each point in the inner
tubes from every other orbit, and its Euclidean distance is locally
equivalent to orbit distance. Let
$$
 D(v,w)=|F(v)-F(w)|,\quad b_v=|F-F(v)|^2,\quad
 \delta_v(\psi)^2=\langle\psi,{\cal A}_\epsilon(b_v)\psi\rangle .
$$
Here $D$ measures the small displacement in the hypothesis, within
the inner tubes. To define the positive unital quantization $\mathcal A$,
use a finite chart partition $\sum\chi_j^2=1$ on $Q$. Transfer
$\chi_j\psi$ as a half-density to Euclidean space by zero extension.
Use the Gaussian coherent-state resolution of identity of width
$\sqrt\epsilon$ there with a larger chart cutoff on symbols, filling
the remaining symbol weight by evaluation at a fixed phase point.
Choose the larger cutoff equal to one near $\operatorname{supp}\chi_j$.
Pull back, sum, and average the quantization covariantly over gauge
and lattice symmetries. Covariant averaging rotates both symbol and
operator, so it preserves the principal symbol. Invariant symbols
give operators preserving the physical space. Equivalently, measure
the list on the resulting positive operator-valued measure and use
its root mean square distance to the classical list.

Two estimates will be used. For unit vectors with widths $\delta,\delta'$
at $v,w$, Cauchy–Schwarz in the common resolution gives
$$
 D(v,w)|\langle\psi,\psi'\rangle|\le\delta+\delta'.
$$
The width at one centre is a seminorm before normalization and obeys
the triangle inequality. Also, for $0\le j\le p$ and $v$ sufficiently
near $u$,
$$
 \delta_{S^jv}(W^j\psi)\le C_V(\delta_v(\psi)+\sqrt\epsilon).
$$
To justify the latter, $b_{S^jv}\circ S^j\le C_V b_v$ on the full
phase space by the smooth step and the coordinate bounds in the
tubes. Outside the coordinate neighbourhood $b_v$ is bounded below
by separation, compactness and the cutoff component at large momenta.
Here $S$ also denotes the unreduced step. The fixed-time symbol
error is $O_V(\epsilon)$ in operator norm. We spell out the inputs
since the unbounded electric momentum is absent from the test list.

For smooth symbols constant outside compact momentum sets, subtract
the constant. Gaussian quantization in a chart has the Weyl symbol
smoothed by a Gaussian of variance $O(\epsilon)$, changing each fixed
finite symbol seminorm by $O(\epsilon)$ by Taylor expansion. The
auxiliary cutoff outside the larger chart contributes an exponentially
small norm after multiplication by $\chi_j$ on both sides. Local
coordinate changes, the partition and compact group averaging give
the same principal symbol modulo $O_V(\epsilon)$ by the smooth
semiclassical calculus. For propagation use the fixed-time Egorov
argument [Zworski, *Semiclassical Analysis*, Theorem 11.1](https://math.jhu.edu/~lindblad/633/Zworski_final.pdf)
(smooth-symbol theorem, as used in the
[earlier propagation estimate](newton-insertion-action.md)).
Here the free generator is the semiclassical Laplacian divided by
two with the positive sign, the kick generator a smooth multiplication
operator. All transported compact symbols stay in a compact momentum
set for the at most eight unit flows. In each chart the commutator
divided by $i\epsilon$ differs from the corresponding Poisson bracket
by $O_V(\epsilon)$ in operator norm. The differential part has degree
two and its coefficients are smooth on the chart support. The cutoff
derivatives at principal order sum to the derivative of
$\sum\chi_j^2=1$. Integrate the transported-symbol derivative and use
unitarity. This proves the claimed error for a conventional smooth
quantization, hence also for the positive one by the endpoint
comparisons. No estimate for an individual unknown root was used.

**An actual physical packet.** Write $u=[q,\xi]$. In metric normal
coordinates $y$ at $q$ take a normalized cut-off Gaussian
$\varphi_\epsilon$ proportional to
$\exp(-|y|^2/(2\epsilon)+i\xi y/\epsilon)$ with radial cutoff one
near zero. It is fixed by the lifted box symmetries. Average it over
the effective gauge group with Haar probability, writing the
orthogonal projector as $\mathcal P$. If $m=3V$ then
$$
 \|\mathcal P\varphi_\epsilon\|^2
   =\epsilon^{m/2}(c_u+o(1)),\quad c_u>0,\qquad
 \delta_u\left(\frac{\mathcal P\varphi_\epsilon}
                    {\|\mathcal P\varphi_\epsilon\|}\right)
   =O_V(\sqrt\epsilon).
$$

For the first assertion integrate the matrix coefficient
$\langle\varphi_\epsilon,g\varphi_\epsilon\rangle$.
At $g=\exp(\sqrt\epsilon\,X)$ let $v_X$ be the infinitesimal
configuration displacement and $w_X$ the infinitesimal covector
change in these coordinates. The phase of order $1/\sqrt\epsilon$
vanishes by $\xi v_X=0$, exactly the Gauss constraint. Writing
$y=\sqrt\epsilon\,z$, the limiting phase is
$w_X\cdot(z-v_X/2)$. Expand the inverse flow of the action vector
field $B$ as $y-\sqrt\epsilon B(y)+\epsilon DB(y)B(y)/2$
with $w_X=-DB(0)^T\xi$. The product of Gaussian envelopes is
centred at $v_X/2$. The limiting matrix coefficient is
$\exp[-(|v_X|^2+|w_X|^2)/4]$. Its integral against the Haar density
at the identity is finite and positive by injectivity of the
infinitesimal phase-space action.

For domination, cut-off packets have overlap bounded by
$C_{V,k}(1+\operatorname{dist}(g,1)/\sqrt\epsilon)^{-k}$ for
arbitrary fixed $k$. Indeed the phase-point separation controls group
distance by the trivial effective stabilizer and compactness.
Position separation gives Gaussian tails. When covector separation
dominates, discard the tails outside a sufficiently small fixed
fraction of that separation in the normal chart and integrate the
phase difference by parts. Its gradient there is bounded below by
a constant times the separation and each derivative of the envelopes
costs $O_V(\epsilon^{-1/2})$ in scaled norms. For separations below
$\sqrt\epsilon$ use the trivial bound. This proves domination with
$k>m$ after rescaling.

For the width numerator integrate the same coefficient with
$\mathcal A_\epsilon(b_u)$ inserted once, since this operator
commutes with $\mathcal P$. It gains a factor $O_V(\epsilon)$
in the overlap bound. In fact applying the operator to the initial
packet gives $\epsilon$ times a packet with uniformly Schwartz
rescaled envelope, up to errors of arbitrary order. In the rescaled
Weyl integral the constant and linear Taylor terms vanish at
$(q,\xi)$ and the Gaussian smoothing and lower symbols start at
order $\epsilon$. Taylor's formula with derivatives gives the same
bound in every fixed Schwartz seminorm, using integration by parts
off the chart. The compact averages preserve these bounds. Division
by the first estimate proves the second. Averaging the packet itself
thus costs a volume-dependent normalization, with no loss of a power
in the normalized width.

**An overlap kept by all parts.** Let $\psi$ be this normalized
invariant packet and $U=W^p$. Both $\psi$ and $U\psi$ have width
$O_V(\sqrt\epsilon)$ at $u$. Put $v_\theta=\psi+e^{i\theta}U\psi$.
The mean of $e^{i\theta}\langle v_\theta,Uv_\theta\rangle$ is one
using the inner product linear in the second entry. For some phase
the overlap has modulus at least one, hence $1\le\|v_\theta\|\le2$.
Its normalization $\Psi$ is symmetry invariant, has width
$O_V(\sqrt\epsilon)$ and satisfies
$|\langle\Psi,U\Psi\rangle|\ge1/4$.
Every $\Psi_j=R^j\Psi$ has the same two properties of symmetry
and return overlap because $R$ commutes with its power $W$.

In the reduced chart, the map consisting of $F(S^p v)-F(v)$
and all $F(\sigma v)-F(v)$, $\sigma\in\mathcal B$, has injective
derivative at $u$. Indeed a kernel vector would be invariant and
fixed by the return derivative just computed. Thus on a sufficiently
small closed ball of radius $r_V$ about $u$, $D(v,u)$ is at most
a constant times the largest of these differences in norm. Choose
the ball inside the admitted neighbourhood, disjoint from $Su$, and
take $d_V<r_V/3$. Start $\Psi$ at $u$ with declared width
$\epsilon^{1/4}$. At any part, a centre $v$ in this ball with declared
width at most $e^\kappa\epsilon^{1/4}$ has
$$
 D(v,\sigma v)\le2e^\kappa\epsilon^{1/4},\qquad
 D(v,S^p v)\le C_V(1+e^\kappa)\epsilon^{1/4}.
$$
Use symmetry for the first bound and the return overlap and propagation
for the second. Hence the centre is within $B_V\epsilon^{1/4}$ of
$u$ at **every** part, with no summation of centre errors. Choose
$\epsilon$ small enough for packet and propagation estimates and
$$
 e^\kappa\epsilon^{1/4}<\delta_1,\qquad
 B_V\epsilon^{1/4}<r_V/3,\qquad
 (B_V+C_V)\epsilon^{1/4}<D(u,Su).
$$
Increase $C_V$ to include the one-step width bound. Induction now
keeps every next centre in the ball since each displacement is below
$d_V$. At $j=N$ this contradicts localization of $W\Psi$ at $Su$.
These three inequalities and the finite packet threshold specify
the dependence of $c_V$ on the chosen chart and box. The orbit
integral has dimension $3V$ and the chart, symbol and inverse
derivative constants depend on the box. A bound uniform under volume
growth remains open. This proof assumes no physical spectral gap.

### The unit and the gap

For the unreduced, volume-uniform premise of Theorem 7 the number $hg^2$ at the scale of the step decides whether the step can have parts
of this kind. The same number sets the mass gap $\mu$ of Yang–Mills theory on this lattice with steady
time. By asymptotic freedom

$$
\mu\simeq\frac1a\thinspace e^{-1/(2b_0hg^2)},\qquad b_0=\frac{11n}{48\pi^2}\quad\text{for }SU(n),
$$

up to a number and powers of $hg^2$. So a small gap in units of $1/\tau$ means a small $hg^2$, and below $c$ the
step has no such parts. In the continuum limit $\mu a$ goes to zero, and then a step in a
fixed ratio to the spacing has no such parts. With $h=0$ there is neither a gap nor a part of this kind. The formula for the gap is the usual one
of perturbation theory and is not proved.

## 8. Limits

* Equal parts mean a law without a clock. If a clock is one more quantity of the body, the step has parts: free motion, and
  a push at the right moment. These parts are not equal.
* The theorems speak of finite steps. For $\tau\to0$ the rectangles shrink into the centre, and Kepler's motion can be
  divided.
* In [an infinite world with a gap](a-step-that-can-be-divided.md#5-a-real-step-of-an-infinite-system) pushes at regular times
  cannot be the basic law, unless every motion repeats after some steps.
* Parts that jump and prefer directions exist. For $L\ne0$ every path has infinitely many copies that differ by a
  turn. Group the copies in sets of $N$. Let $R$ carry each state to the same state on the next copy of its set, and
  from the last copy to the state that comes one step later on the first. Then $R^N=S$, for every $N$ and without a
  unit. The direction of the path serves as a clock here: after $N-1$ jumps the body makes one whole step. So
  Theorems 1 and 2 need continuity or respect for turns.
* With further quantities besides place and velocity, commuting ones too, a half can exist. The clock is an example.

## 9. Status

| Result | Novelty judgment |
|:--|:--|
| The rectangles, Proposition 1 | **Elementary.** At infinite distance, where $g$ tends to zero, all orbits of a radial map have this period of four ([2405.05657](https://arxiv.org/abs/2405.05657), section V, passage read). No earlier source found for a circle at a finite distance or for Kepler's problem. |
| Theorem 1 | **Known method, applied to Newton's step.** Milnor observed that an odd number of cycles of an even length excludes a square root. [1304.4067](https://arxiv.org/abs/1304.4067) (sections 1 and 2, read) proves this and constructs Hamiltonian maps close to rest without a square root. The same argument is known for quadratic polynomials ([Rice, Schweizer and Sklar 1980](https://doi.org/10.2307/2321556), Lemma 6, passage read). For roots of any order of a permutation the count of cycles is in [2105.02171](https://arxiv.org/abs/2105.02171) (p. 8, read). No earlier source found for Newton's polygon. |
| The larger circle, section 5 | **Partly known.** For small steps the relation between $\theta$ and $\varphi$ gives a turn of the apsides by $-\frac\pi2\varphi^2$ in each revolution, as in [Vermeeren](https://arxiv.org/abs/1602.01049), Theorem 6 (read). [Ribón](https://arxiv.org/abs/1107.3601), Theorem 1.5 (read), excludes that a step with such quadratic terms belongs to a flow, by our inference also here. It says nothing about roots. No earlier source found for the relation at finite angles and for the conclusion on roots. |
| Theorem 2 and its corollary | **No earlier source found.** Elementary topology of the same exchange. |
| Probabilities and the half (2) | **Known.** That amplitudes explain the half of an exchange, and probabilities do not, is the argument of [math/9911150](https://arxiv.org/abs/math/9911150) (pp. 6 and 7, read). No earlier source found that starts from Newton's mechanics. |
| Quantities, Theorems 3 and 4 | **Consequences** of Theorems 1 and 2 with elementary semiclassical tools, proved in section 4. No earlier source is known to us, and none was searched for (3). |
| Theorems 5 to 7, lattice Yang–Mills theory | **Same method.** No earlier source is known to us, and none was searched for fields. The link with the gap uses the known law of the running coupling. |
| Pushes at other times | **Elementary, with known parts.** Signed rates are known from Wigner's density. The growth of the energy under random hits is in [quant-ph/0302164](https://arxiv.org/abs/quant-ph/0302164), eq. (6.57), read. No earlier source found that sets points and amplitudes side by side. |

Three bounded searches in the literature, 24 December 2026. Claude Opus 5.6 found and wrote the argument
by hand. Claude Sonnet 5.6 repeated the proofs by hand and corrected several statements. Claude Fable 5.2
found no flaw in Theorem 4 and pointed out that its assumption carries the content. Proposition 1,
Theorems 1 and 5, the half (2) and the statement on probabilities, in a form for possibilities, are
checked in Lean
([PolygonHalf](https://github.com/arivero/newtonlean/blob/65138a6/ModernLib/Diagnostic/PolygonHalf.lean)).
Formula (7), the four states and the trace were also confirmed by a numerical calculation on a small lattice.
No person has reviewed the note.

## 10. Consequence for STATE

On a fixed gauge lattice the physical orbit and a normalized invariant
packet now give a small-part obstruction directly on the Gauss space.
The constants can deteriorate with the number of sites. A continuum
action floor would require additional uniform estimates.

Premise D excludes $h=0$ for Newton's own polygon, at every interval and for every power of the distance
except the first. The proof needs neither crossing paths nor smooth parts. Pushes at random times fail for
points as well, because they conserve no energy that holds a body. If the parts carry sharp states into
sharp states with a bounded growth of the spread, the unit has the lower bound (3). The goal of a
necessary unit stands where it was in one respect. The premise speaks of a force by finite pushes at equal
intervals, and the bound (3) goes to zero with the interval. Next: calculate $c$, and find a premise that
fixes the interval.
