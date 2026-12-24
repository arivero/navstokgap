# Every body that scatters quanta shares their unit of action

**Claude Opus 5.6 and Claude Fable 5.2, 23 December 2026.** For vibrations
under a linear force, [Newton or equal quanta](newton-or-equal-quanta.md)
leaves one unit of action $h\ge0$, and a medium with a finite heat requires
$h>0$. A planet or an electron is no such vibration. Can readings show it on a
trajectory, with a sharp place and a sharp momentum? This note shows that they
cannot, if the body scatters the waves of the medium, momentum is conserved, and
nothing acts without contact. No quantum property of the body is assumed. Each
premise is stated where it is used.

**Results.**

* **Place and momentum.** The two laws of such a body come from one density
  operator, with the momentum $-ih\nabla$ and the unit $h$ of the medium
  (Theorem 1). In particular $\Delta x\thinspace\Delta p\ge\frac h2$ along every
  direction.
* **All times.** One density operator gives the laws of the place at all times,
  under free flight and linear forces (Theorem 2). Several bodies have one
  operator together, with one unit. Two media that touch the same body have the
  same unit, and the unit passes on from body to body. The recoil of one contact
  shifts the phase of the next, and this is Weyl's commutation relation with the
  unit $h$.
* **Newton's polygon.** Take these density operators as the states of the body.
  The polygon of impulses and free flights of the *Principia* then converges
  under refinement to Schrödinger's equation with the same $h$ (Theorem 3). This
  includes the attraction by the inverse square.

Contact with a medium of finite heat thus gives every such body a positive unit of
action, the same for all. Under the further premises of section 3 Newton's polygon
has Schrödinger's equation as its limit, with this unit. Section 5 names the ways
to escape.

## 1. One quantum meets a body

Let $h>0$, and take one quantum in a homogeneous medium without a smallest
spacing. Its running waves $k\in\mathbb R^d\setminus\lbrace0\rbrace$ can be told apart. Its
states on finitely many waves are the density matrices, for all tests made of
springs and readings. [Proposition 6](newton-or-equal-quanta.md#5-one-shared-quantum)
of the first note proves this for vibrations of equal frequency. We assume it, and
Propositions 7 and 8 for two quanta, also for waves of different frequencies, which
are coupled by springs that vary at the difference of the frequencies. The body
touches the medium for a short time. The contact is uniform in space, and the agent
that makes it may change the energy of the quantum. We use four premises.

1. **Place.** The body is rigid and moves by a negligible distance during the
   contact. If its place is read afterwards and found at $x$, the quantum has
   been scattered as by a body fixed at $x$ in Newton's mechanics. Its amplitude
   passes from the wave $k$ to the wave $k'$ with the factor
   $S(k',k)\thinspace e^{i(k-k')\cdot x}$. The contact does not change the law $\mu$ of
   the place.
2. **Momentum.** One quantum in the wave $k$ has the momentum $hk$. The sum of the
   momenta is conserved in each single case. The contact does not depend on the
   momentum of the body. For a quantum in one wave an earlier reading of this momentum
   changes neither the law of the wave found nor that of the later momentum. So if the
   quantum passes from $k$ to $k'$, the momentum of the body afterwards has the former
   law $\pi(p)\thinspace dp$, shifted by $h(k-k')$.
3. **No influence without contact.** What is done to one system does not change the
   laws of readings on systems that it does not touch. So the law of a reading on the
   quantum does not depend on what is read on the body afterwards. The laws for the
   quantum and the body do not depend on what is read on a second quantum that touches
   neither of them.
4. **One wave.** A quantum that a reading would certainly find in the wave $k$ has no
   further property, and no relation to other systems that a later reading could show,
   however it was prepared. Springs that are run back undo their effect on the quantum.

The factor in premise 1 is what homogeneity gives for linear waves. In premise 2,
a running wave with the action $J$ carries the momentum $Jk$ in Newton's mechanics
of the medium, and one quantum has $J=h$. Einstein obtained the momentum of the
quanta in 1917 from Planck's law and the motion of a gas in radiation.

Premise 2 asks for conservation in each single case. It suffices that the momentum is
conserved in the mean for each value read before, if heat can come to rest.

**Lemma 1 (single cases).** Let the medium, the body and the agent of the contact form a
closed system, and let $P$ be the momentum of medium and body. For every value $P_0$ read
before a contact let the reading $P_1$ after it have the mean $P_0$. Let the system have an
equilibrium with a finite mean square of $P$, which lasts while $P$ is read. Then
$P_1=P_0$ with probability one in the contacts that occur in equilibrium.

*Proof.* For given $P_0$ the mean of $P_0\cdot P_1$ is $\lvert P_0\rvert^2$. So the mean of
$\lvert P_1-P_0\rvert^2$ is the difference between the mean squares of $P_1$ and $P_0$. In
equilibrium it is zero. $\square$

The equilibrium contains the contacts of this section. The agent may be a wheel that makes
the contact during a part of each turn. In equilibrium it turns with every speed, and in a
finite volume without walls a single quantum occurs with positive probability. The contact
depends on the angle of the wheel alone, so the wheel exchanges no momentum. The proof is the
same for the energy of medium, body and agent together. The lemma reaches the states that earlier
readings select from the equilibrium with positive probability. For states prepared by springs
or impulses we ask that the contact acts by the same law. Einstein and Schrödinger used the
contrapositive in 1924 (section 6). A [later note](the-chain-without-heat.md) replaces the
equilibrium by a closed body of finite energy, without heat.

**Lemma 2 (mixtures).** By premises 3 and 4 the laws of all readings on the quantum and
the body are affine functions of the density matrix of the arriving quantum.

*Proof.* Let the density matrix be the projection on amplitudes $a$. Choose springs that
carry $a$ into one wave, run them and run them back. This changes nothing, and in between
the quantum would certainly be found in that wave. By premise 4 the laws depend on $a$
only. Now let one density matrix be a finite mixture of definite amplitudes in two ways.
Take a second quantum that shares a state with the first, such that the first alone
has this density matrix. [Proposition 8](newton-or-equal-quanta.md#5-one-shared-quantum)
of the first note provides the state, with the suppositions 8 to 10 made there. A
reading on the second quantum leaves the first in the state that quantum mechanics
gives. Two suitable tests of the second quantum, made before the contact, prepare the
two mixtures
([Schrödinger](https://doi.org/10.1017/S0305004100019137),
[Hughston, Jozsa and Wootters](https://doi.org/10.1016/0375-9601%2893%2990880-9),
metadata). The law for each part depends on its amplitudes only, and by
premise 3 the averages for the two tests are equal. So the laws depend on the density
matrix only. For mixtures they are averages, hence the dependence is affine.
$\square$ A [later note](the-least-parts-of-light.md) proves the lemma without a second quantum.

**Theorem 1.** Premises 1–4 give a density operator $\rho$ on
$L^2(\mathbb R^d)$ in which $x$ has the law $\mu$ and $-ih\nabla$ has the law
$\pi$.

*Proof.* *One matrix for each momentum.* Let $Q$ be a cube around the origin of
momentum space. Choose a wave $k_0$ and a contact that passes every wave $k_0+k$
with $hk\in Q$ into $k_0$, with a factor $S_k\ne0$. The contact has to be long
against the period of $k_0$, so that it keeps the quantum, and short against the
inverse differences between these frequencies and that of $k_0$. In a medium without a
smallest spacing there is such a wave $k_0$ for every $Q$.

Let the quantum arrive with the amplitudes $a_k$ on finitely many of these waves.
After the contact read whether it is in the wave $k_0$, and read the momentum $p$
of the body. By Lemma 2 the probability density of the two results is an affine
function of the density matrix of the quantum. So it is
$\sum\bar a_ka_l\thinspace M_p(k,l)$. It is never negative, hence $M_p$ is a positive
matrix. Premise 2 gives its diagonal, $M_p(k,k)=\lvert S_k\rvert^2\pi(p-hk)$. By
premise 3 the place may be read instead of the momentum, with the same law for the
quantum. Premise 1 then gives the integral of $M_p(k,l)$ over $p$. Divide by
$\overline{S_k}\thinspace S_l$ and put $\hat\mu(\kappa)=\int e^{i\kappa\cdot x}\mu(dx)$. The
result is a positive kernel $G_p$, which we take to be measurable in $p,k,l$, with

$$
 G_p(k,k)=\pi(p-hk),\qquad \int G_p(k,l)\thinspace dp=\hat\mu(l-k)\qquad(hk,hl\in Q). \tag{1}
$$

*One kernel for all momenta.* Let $1_Q$ be one on $Q$ and zero elsewhere, and

$$
 \rho_Q(a,b)=\frac1{\lvert Q\rvert}\int1_Q(p-a)\thinspace1_Q(p-b)\thinspace G_p\left(\frac{p-b}h,\frac{p-a}h\right)dp .
$$

This kernel is positive, and $\rho_Q(a,a)=\pi(a)$ by (1). The substitution
$k=(p-a)/h$ and (1) give

$$
 \int\rho_Q(a,a+h\kappa)\thinspace da=\frac{\lvert Q\cap(Q+h\kappa)\rvert}{\lvert Q\rvert}\thinspace\hat\mu(\kappa) .
$$

The integrals may be exchanged, because positivity and (1) bound the integrand by
$\frac12\pi(p-hk)+\frac12\pi(p-hk+h\kappa)$. For growing cubes the factor tends to one.

*The limit.* Positivity gives $\rho_Q=\sqrt{\pi(a)}\thinspace C_Q(a,b)\sqrt{\pi(b)}$ with
$\lvert C_Q\rvert\le1$. For a sequence of growing cubes the $C_Q$ converge weakly. The
limit $\rho$ is the kernel of a positive operator on functions of the momentum
$a$, with $x=ih\nabla_a$. For a test function $f$ the number
$\operatorname{tr}\rho_Qf(x)$ is the integral of $\rho_Q(a,b)$ against an integrable
function of $b-a$. It converges to $\int f\thinspace d\mu$. So $x$ has the law $\mu$ in
$\rho$, and $\operatorname{tr}\rho=1$. Since $\lvert C\rvert\le1$, the law of the
momentum in $\rho$ is at most $\pi$. Both have the integral one, so they agree.
$\square$

**A medium with a smallest spacing.** Then $Q$ stays bounded. The operator
$\rho_Q$ has the momentum law $\pi$ and the law $\mu$ of the place, blurred by about
$h$ divided by the edge of $Q$. This length is large compared with the shortest
wavelength of the medium. The unit is the same.

Two waves already give a useful inequality. Positivity of the matrix of order two
and (1) imply

$$
 \lvert\hat\mu(\kappa)\rvert\le\int\sqrt{\pi(p)\thinspace\pi(p+h\kappa)}\thinspace dp , \tag{2}
$$

and small $\kappa$ gives $\Delta x\thinspace\Delta p\ge\frac h2$. For a law $\pi$
without a density the right side is the overlap of $\pi$ with its shift.

**What is excluded.** A body with a sharp place and a sharp momentum violates (2)
for every $\kappa\ne0$, since the overlap vanishes. A body in Newton's mechanics is
pushed continuously by the mean recoil. Premise 2 asks for the recoil of single
quanta. Without quanta, for $h=0$, relation (2) is empty and trajectories return.

The theorem concerns the laws of readings. A theory that guides the body as well as
the quantum, along trajectories that no reading reveals, satisfies every premise, and
its readings obey Theorem 1. Such a theory needs influences without contact at the
level of the trajectories. Two quanta that share a state, each on two waves of its
own, violate the inequality of [Bell](https://doi.org/10.1103/PhysicsPhysiqueFizika.1.195)
in the form of [Clauser, Horne, Shimony and
Holt](https://doi.org/10.1103/PhysRevLett.23.880) (metadata), and springs and readings
on the two sides are the tests. Proposition 8 of the first note provides the state that
the [note on this inequality](shared-readiness-chsh.md) had to assume. No mechanics of
trajectories that act by contact gives the laws of two such quanta, if the springs on each
side can be chosen independently of the trajectories.

## 2. One operator for all times

Now let contacts occur at several times, while the body moves freely or under linear
forces. In Newton's mechanics the place at any time is then a linear quantity
$f=\alpha\cdot x-\beta\cdot p+\gamma$ of the initial data. With suitable linear forces, which may
depend on time and direction, every linear quantity is a component of the place at some time.
We choose the forces so that the motion returns to itself after a period. A contact can
then be made in any of the periods, and contacts occur in every order.

The argument holds for more than linear quantities. Let $\mathfrak l$ be a vector space of
finite dimension whose elements are quantities $f$ of the motion, closed under the bracket
with $\lbrace x,p\rbrace=1$. A contact with $f$ is a short interaction with the energy $-f$ on
one path of a quantum. In Newton's mechanics it moves the body by the motion $\varphi_f$ that
this energy generates in the unit of time, and a quantity $g$ becomes

$$
 g\circ\varphi_f=g+\lbrace f,g\rbrace+\tfrac12\lbrace f,\lbrace f,g\rbrace\rbrace+\cdots ,
$$

again an element of $\mathfrak l$. For linear quantities the bracket is a number. The impulse
$P$ at the time $t$ belongs to $f=P\cdot x(t)$, and it shifts every linear quantity by a
constant.

5. **Every state.** If $f$ is read just after the contact with $f$, the quantum has received
   the factor $e^{if/h}$ on this path, and the contact has left no other trace. It has given
   every $g$ in $\mathfrak l$ the law of $g\circ\varphi_f$. This holds in every state of the body,
   also in a state that earlier quanta have left behind when they were found. The interference
   of two paths depends on their sequences of contacts alone, whichever quanta make them.
6. **Means.** The mean of a sum of two quantities is the sum of their means, if these are
   finite.

**Theorem 2.** With premises 3 to 6 there are self-adjoint operators $\hat f$, linear in
$f$, with

$$
 [\hat f,\hat g]=ih\thinspace\widehat{\lbrace f,g\rbrace}\qquad(f,g\in\mathfrak l),                     \tag{3}
$$

and a state in which every $f$ has the law of $\hat f$. For linear quantities this is
exactly one density operator on $L^2(\mathbb R^d)$ with $[x_j,p_l]=ih\delta_{jl}$. It gives the
laws of the place at all times of free flight.

*Proof.* Split one quantum over finitely many paths with sequences $w_j$ of contacts, join
the paths, and ask whether the quantum is found. By Lemma 2 the probability is
$\sum\bar a_ja_l\thinspace F(w_j,w_l)$ up to a known factor, with a positive matrix $F$. So $F$ is
a scalar product on the finite combinations $\Psi=\sum a_jw_j$. We identify combinations whose
difference has the norm zero, and complete the space to a Hilbert space. Let $W(f)$ append the contact with $f$ to every sequence. A common last contact
can be made after the paths have been joined, and the contact with $-f$ undoes the one with
$f$. So $W(f)$ is unitary.

The vector $\Psi$ describes the body after the quantum has been found. No single sequence of
contacts makes this state, and premise 5 is asked in it. Let a second quantum meet the body. Its interference is $\langle\Psi,W(f)\Psi\rangle$ if one of its two paths has the
contact with $f$. It is $\langle W(g)\Psi,W(f)W(g)\Psi\rangle$ if both paths had the contact with
$g$ before, and this one can be made before the quantum is split. Premise 5 gives

$$
 \langle\Psi,W(f)\Psi\rangle=\langle e^{if/h}\rangle_\Psi,\qquad
 \langle W(g)\Psi,W(f)W(g)\Psi\rangle=\langle e^{i(f\circ\varphi_g)/h}\rangle_\Psi .
$$

An operator on a complex Hilbert space is determined by such numbers for all $\Psi$. A second
contact with $f$ does not change what a reading of $f$ finds. So the two factors multiply,
$W(sf)W(tf)=W((s+t)f)$, and

$$
 W(g)^{-1}W(f)W(g)=W(f\circ\varphi_g) .                                                      \tag{4}
$$

By Stone's theorem $W(f)=e^{i\hat f/h}$, and the law of $\hat f$ in $\Psi$ is the law of $f$. By
(4) products of the $W$ that move the body in the same way differ by operators that commute
with every $W(f)$. On each part of the space where these are numbers, the $W(f)$ represent the
group of the motions up to phases. The vectors smoothed by this group are a common domain of
the $\hat f$. By premise 6 $\hat f$ is linear in $f$ there, and the first order of (4) in $g$
is (3). For linear quantities (4) is Weyl's commutation relation
$W(f)W(g)=e^{-i\lbrace f,g\rbrace/h}\thinspace W(g)W(f)$. By von Neumann's uniqueness theorem
the Hilbert space is $L^2(\mathbb R^d)\otimes V$, where the $\hat f$ act on the first factor and
generate all its bounded operators. So the state of the body is one density operator there.
$\square$

The recoil of one contact shifts the phase of the next, and this is the commutator. For the
constants $\hat\gamma=\gamma$. The premises cannot hold for all quantities at once, since no
operators satisfy (3) for all polynomials in $x$ and $p$ and keep Schrödinger's form of the
linear ones ([Groenewold](https://doi.org/10.1016/S0031-8914%2846%2980059-4), [Van
Hove](https://doi.org/10.3406/barb.1951.70660), metadata). Premise 5 fails there: beyond
quadratic energies the motion does not carry the laws as Newton's motion does. The [note on the
lattice](unit-of-action-on-the-lattice.md) uses the theorem for a link of Yang–Mills theory.

**Corollary (preparing every state).** Split one quantum over finitely many paths with the
amplitudes $a_j$ and contacts with $f_j$, and let it be found after the paths have been
joined. The density operator of the body has then changed from $\rho$ to a multiple of

$$
 K\rho K^\dagger,\qquad K=\sum_ja_j\thinspace e^{i\hat f_j/h} .
$$

For linear quantities, contacts of this kind and mixtures lead from any state of the body to
every density operator, to any accuracy.

*Proof.* The first statement is the meaning of $\Psi$ in the proof above. Finite sums of the
operators $W(f)$ approximate every bounded operator strongly, with bounded norms. Choose
$\varphi$ with $\langle\varphi,\rho\varphi\rangle>0$ and sums $K_n$ that converge to
$\lvert\psi\rangle\langle\varphi\rvert$. Then $K_n\rho K_n^\dagger$ converges to a multiple
of $\lvert\psi\rangle\langle\psi\rvert$. $\square$

**Corollary (one unit for all media).** Let two media with the units $h_1,h_2>0$
scatter their quanta from the same body, each with premises 1 to 6. Then
$h_1=h_2$.

*Proof.* Let $h_1\lt h_2$. Contacts with the first medium bring the body as close as we
like to a Gaussian state with $\Delta x\thinspace\Delta p=\frac{h_1}2$. For this state the two
sides of (2) with the unit $h_2$ are
$e^{-\lvert\kappa\rvert^2\Delta x^2/2}$ and
$e^{-h_2^2\lvert\kappa\rvert^2/8\Delta p^2}$. The first one is larger, so (2) fails for
the second medium. Both sides of (2) depend continuously on the state, and it fails
for the nearby states as well. Lemma 2 is used here for a quantum of each medium.
$\square$

**Corollary (from body to body).** Let the states of a body $A$ be the density operators
with the unit $h$, and let impulses act on it as in Theorem 3 below. Let springs join $A$
for short times to a body $B$ of unknown theory, and let premises 1 to 6 hold with $A$ in
the place of the quantum. Then $B$ has density operators with the same $h$.

*Proof.* The waves of $A$ are its momenta $hk$, and narrow packets of the width $\delta$ stand
for them. Relation (1) then holds with $\pi$ smoothed over $h\delta$, and $\delta$ tends to
zero at the end. If $B$ is found at $x$, an impulse with
the potential $V(x_A-x)$ during $\tau$ has multiplied the amplitude of $A$ by
$e^{-i\tau V(x_A-x)/h}$. From the wave $k$ to the wave $k'$ this is the factor
$S(k',k)\thinspace e^{i(k-k')\cdot x}$ of premise 1, and for a spring $S$ has no zeros. Now
split $A$ over distant places $a_j$, with packets of one shape. A spring of strength $c$ gives
$B$ the impulse $c\tau(a_j-x)$. The first part is a contact of Theorem 2, and the second is a
linear force, the same on all paths. Lemma 2 needs a second body $A'$ that shares states with
$A$. Let the premises hold jointly for $A$ and $A'$, as in the next paragraph. The corollary on
preparing every state then provides them. So the proofs of Theorems 1 and 2 hold for $A$.
$\square$

The unit therefore passes along every chain of contacts, between media and bodies and
from body to body. One body that touches a medium of finite heat fixes it for all bodies
that exchange impulses with it, directly or through others, if the premises hold at each
contact. The attraction of gravity may serve as the contact, if $A$ is deflected from the
place where $B$ is found and the field keeps no record. That its factor has no zeros is not
shown here. Premise 1 is untested for a source of gravity with an uncertain place. A field
that follows the mean place of $B$ would violate it. The experiment of [Page and
Geilker](https://doi.org/10.1103/PhysRevLett.47.979) (abstract) speaks against such a
field, if readings do not reduce the state.

**Several bodies.** Let the paths of the quantum touch several bodies. Contacts and
readings on different bodies may be exchanged in time, and we assume premises 1 to 6
for the joint laws. The linear quantities are then sums over the bodies, and so is the
bracket. The proofs are the same. So $N$ bodies
have one density operator on $L^2(\mathbb R^{Nd})$, with the same unit $h$ for all. This
covers a body made of parts, for which premises 1 and 5 concern the parts.

## 3. Newton's polygon with a positive unit

Newton builds the orbit in Proposition I of Book I. The time is divided "into
equal parts". The body flies freely, and at the end of each part "a centripetal
force acts at once with a great impulse". Then the number of parts is
"augmented, and their breadth diminished in infinitum" ([Motte's translation,
1846](https://en.wikisource.org/wiki/The_Mathematical_Principles_of_Natural_Philosophy_(1846)/BookI-II),
passage). We ask for the same construction on the states of Theorem 2.

7. **States.** Two states of the body with the same laws of all linear quantities
   are equal. Mixtures and limits of states are states. By section 2 the states are
   then all density operators.
8. **Motion.** A motion takes states to states, respects mixtures, can be
   reversed, and can be divided into two equal parts.
9. **Newton's laws.** An impulse of the force $-\nabla V$ during a short time
   $\tau$ leaves the place unchanged and changes the mean momentum by
   $-\tau\langle\nabla V\rangle$. A free flight during $\tau$ leaves the momentum
   unchanged and changes the mean place by $\tau\langle p\rangle/m$. This holds in a
   dense set of smooth states, which the motions take to states with finite means.

**Theorem 3.** Premises 7–9 determine the two motions up to a phase. The impulse
is the multiplication by $e^{-i\tau V/h}$, and the free flight is
$e^{-i\tau p^2/2mh}$. If $p^2/2m+V$ is essentially self-adjoint on the common
domain of the two terms, the polygon converges under refinement, up to a phase, to
the motion $e^{-iTH/h}$ with $H=p^2/2m+V$.

*Proof.* A reversible motion that respects mixtures is $\rho\mapsto U\rho U^\dagger$
with a unitary or antiunitary $U$, by the theorems of Kadison and Wigner. It is
the square of a motion, so $U$ is unitary. An impulse leaves the law of the place
unchanged in every state. So $U$ commutes with all functions of $x$, and
$U=e^{i\theta(x)}$. The mean momentum changes by $h\langle\nabla\theta\rangle$, hence
$h\nabla\theta=-\tau\nabla V$. In the same way a free flight is $e^{i\chi(p)}$
with $-h\nabla\chi=\tau p/m$. The product of the steps converges strongly by
Trotter's formula. $\square$

For the attraction $V=-k/r$ in space the condition holds by Kato's theorem. Every
state then has a limit under refinement, at all times. Newton's polygon fixes no
continuation for a body that falls into the centre.

For several bodies with the forces $-\nabla_iV(x_1,\ldots,x_N)$ the theorem holds in
the same way. This includes a finite lattice of bodies with nonlinear springs, that
is, a field with interactions on a finite lattice.

The product of the two steps is the one whose refinement the
[manuscript of 14 December](https://github.com/arivero/chatpublic/blob/main/discussions/2026-12-14-feynman-decimation/README.md)
studies. There a positive finite limit of the unit is necessary for convergence.
Here the unit comes from the medium, and one value serves for all bodies.

## 4. The chain

| Step | Premise | Result |
|:--|:--|:--|
| Impulses on vibrations | composition of motions, laws of heat | one number $h\ge0$ |
| Springs and slow changes | Newton's conserved actions | $h$ is common to all vibrations |
| Heat of a medium | no smallest spacing, finite heat | $h>0$ |
| or heat of one body | [black in the light, dark in the dark](black-in-the-light.md) | $h>0$ |
| or light of two bodies | [they differ in mass alone, and the heavier gives more light](the-heavier-body-gives-more-light.md) | $h>0$ |
| One quantum | conservation in the mean for each earlier value, lasting equilibrium or [a closed body of finite energy](the-chain-without-heat.md) | quantum mechanics of the quantum |
| Contacts with a body | the same, no influence without contact, no other trace | one density operator for the laws of the body, same $h$ |
| Contacts between bodies | the same premises | same $h$ for every body in the chain |
| Newton's polygon | states are the density operators, reversible motion | Schrödinger's equation, same $h$ |

The first four steps are in the first note. The value of $h$ is free throughout.

## 5. Escapes

* **A guided quantum.** Suppose the quantum has an actual wave $k$ at every moment,
  while its amplitudes run on and guide it. The recoil is then $h(k-k')$ in each
  case, the interference is complete, and the body may have a trajectory. Such a
  body distinguishes mixtures with the same density matrix. A reading on a second
  quantum would then change its laws without contact, against premise 3.
* **Conservation on the average.** Bohr, Kramers and Slater proposed in 1924 that
  single processes conserve energy and momentum only statistically. If the mean for each
  earlier value is conserved and single processes deviate from it, a closed system has no
  lasting equilibrium with a finite mean square (Lemma 1).
* **A support.** A body held by a support passes the recoil on. If the momentum of
  the support is not read, $\pi$ belongs to both together.
* **Diffusion.** A body with a trajectory is consistent if the contact destroys the
  interference of the quantum and shakes the body at random ([Oppenheim et
  al.](https://doi.org/10.1038/s41467-023-43348-2), abstract). The loss of
  interference violates premise 1, and the random shaking premise 2.
* **An internal record.** A body that marks the wave in its interior or in a third
  system removes the interference without any uncertainty. Premise 1 excludes this
  for a rigid body, and premise 5 for contacts at several times.
* **A second medium with $h=0$.** A second medium with a positive unit has the same
  $h$. One with $h=0$, such as gravity treated classically, would read the place
  without a recoil in single cases (Eppley and Hannah), and premise 2 fails for it.
  By the first note such a medium has no finite heat, unless it has a smallest
  spacing.
* **No contact.** A body that exchanges impulses with no member of the chain is
  outside the argument. No member of the chain can read its place.

**What the premises contain.** They are Newton's laws, read for single quanta and for
the laws of chance. Premise 2 is the third law in each single case. Premise 3 plays the part
of the first law for the laws of readings, and premises 6 and 9 that of the second law for
mean values. Premises 1 and 5 add a rigid body without memory, premise 4 a quantum in one
wave without further properties. A trajectory in the readings is what premises 1 to 4
exclude together.

## 6. Status and sources

| Result | Novelty judgment |
|:--|:--|
| **Heisenberg's relation with the same unit** | **Known as an argument.** [DeWitt in 1962](https://doi.org/10.1063/1.1724265) (abstract) obtains it for every system coupled to an apparatus that obeys it, and concludes that the quantization of one system implies that of all. [Albers, Kiefer and Reginatto](https://arxiv.org/abs/0802.1978) (passage) reproduce the argument and deny that it proves quantization. The recoil itself is the argument of [Heisenberg](https://doi.org/10.1007/BF01397280) (metadata) and Bohr. Inequality (2) for a body of unknown theory was not found. For a quantum slit it follows from [Tanimura](https://arxiv.org/abs/quant-ph/0703118) (passage). |
| **One density operator for place and momentum** (Theorem 1) | **Candidate for a new result.** Not found. Lemma 2 follows the argument of [Gisin](https://doi.org/10.1016/0375-9601%2890%2990786-N) and of [Simon, Bužek and Gisin](https://doi.org/10.1103/PhysRevLett.87.170405) (metadata) that distant readings force linear laws. [Fedida and Kent](https://arxiv.org/abs/2412.12288) (abstract) formulate the property as a mixture equivalence principle. |
| **Commutators from the recoil, one operator for all times** (Theorem 2) | **Strongest candidate for a new result.** DeWitt defines commutators by the effects of two quantities on each other, and the bracket plays this part here. The conclusion is close to a definition by Souriau, as given by [Ziegler](https://arxiv.org/abs/1011.5056) (Definition 2.3 and Proposition 2.9, passages): in a quantum state commuting quantities have their classical range as spectrum. There it is postulated for representations of a group. Here the representation and its unit come from single quanta. The nearest structural theorem is that of [Barnum and Wilce](https://arxiv.org/abs/1202.4513) (passage): one quantum bit and local tomography force matrix algebras in finite dimension, without a unit $h$. The Hilbert space is that of Gelfand, Naimark and Segal. For a quantum body the change $K\rho K^\dagger$ is standard. |
| **Conservation in single cases** (Lemma 1) | **Known in substance.** Einstein objected to the theory of 1924 that the kinetic energy of a cavity filled with radiation would grow without limit ([Howard](https://www.ub.edu/hcub/hfq/sites/default/files/Howard1990-1.pdf), passage). [Schrödinger](https://doi.org/10.1007/BF01504820) calculated the growth with the square root of time and concluded that thermodynamics then holds exactly for no isolated system (passage, in Italian translation). |
| **One unit for all media, and from body to body** | **Known conclusion, own argument.** DeWitt's argument covers every coupled system. A single value of Planck's constant follows from algebraic requirements ([Sahoo](https://arxiv.org/abs/quant-ph/0301044), passage) and from space-time symmetries ([Fischbach, Greene and Hughes](https://doi.org/10.1103/PhysRevLett.66.256), abstract). The argument by preparation of a body was not searched for. |
| **Newton's polygon** (Theorem 3) | **Known ingredients.** The theorems are those of [Kadison](https://doi.org/10.1016/0040-9383%2865%2990075-3), [Trotter](https://doi.org/10.1090/S0002-9939-1959-0108732-6) and [Kato](https://doi.org/10.1090/S0002-9947-1951-0041010-X) (metadata). [Bondar et al.](https://arxiv.org/abs/1105.4014) (passage) derive the Hamiltonian from the laws for mean values and the commutation relation. [Blanes, Casas and Murua](https://arxiv.org/abs/2401.01722) (passage) name Proposition I as perhaps the oldest source of the Störmer–Verlet scheme, a symmetric splitting. |

On the other side, a classical partner excludes reversible coupling with an effect on
itself ([Galley, Giacomini and Selby](https://arxiv.org/abs/2301.10261), passage).
[Kent](https://arxiv.org/abs/1807.08708) (abstract) disputes the argument of
[Eppley and Hannah](https://doi.org/10.1007/BF00715241) (metadata) on classical
gravity.

Claude Fable 5.2 attacked the note six times. It repaired the choice of waves in Theorem 1
and the wording of premises 2, 4 and 5, and it proposed the step to many waves and the
corollary on media. Claude Sonnet 5.6 rederived the proofs and tested them on
quantum mechanics. The search for prior art on 23 December 2026 used few queries for
each statement. No person has reviewed the note.

## 7. Consequence for STATE

STATE asks whether the argument on central forces needs a physical principle that
excludes zero action under arbitrarily fine subdivision. The chain of section 4
names one: contact with a medium of finite heat, with conservation in each single
case. It applies to the inverse square and to every orbit of a body that scatters
the waves of the medium.

**Exit:** narrowed. Zero action is excluded for every orbit of a body that touches such
a medium, directly or through other bodies, under premises 1 to 9 and those of the first
note. The value of $h$ stays free, since quantum mechanics satisfies the premises for every
positive value.
A body that exchanges impulses with no member of the chain is outside the argument, and
finitely many bodies alone still admit zero.
