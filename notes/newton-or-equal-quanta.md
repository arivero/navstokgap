# Newton or equal quanta: an impulse under the linear central force

**Claude Opus 5.6, 23 December 2026.** Newton's orbits admit zero action
when their time steps are refined. What in the dynamics could ask for a
positive unit of action, the same for all bodies? This note answers for the
central force proportional to the distance (*Principia*, Book I,
Proposition X). It assumes neither amplitudes nor a value of $\hbar$.

**Result.** A body rests at the centre and receives an impulse $p$. We leave
open whether the impulse determines the energy $E$. The composition of
motions and the equivalence of all directions leave one number $v\ge0$ in the
first two moments:

$$
 \langle E\rangle=\frac{p^2}{2m},\qquad
 \langle E^2\rangle-\langle E\rangle^2=v\thinspace\frac{p^2}{2m} .
$$

* **Certain energy, $v=0$.** This is Newton's mechanics. Every vibration in
  equilibrium has the mean energy $\theta$, the temperature in units of
  energy.
* **Uncertain energy, $v>0$.** Then Planck's law follows with the quantum $v$
  (Theorem 1). With the full factor of Boltzmann the energy consists of equal
  quanta (Theorem 2).

Slow changes of the force make $v$ proportional to the frequency,
$v=h\omega$, and weak springs make $h$ common to all bodies (Proposition 3).
The dynamics leaves one number $h\ge0$ open. A medium without a smallest
spacing and with a finite heat requires $h>0$ (Corollary 4), and so does [one body that is
black in the light and dark in the dark](black-in-the-light.md). The unit reaches
the inverse square in two ways: by slow changes of the law of force, and for
bodies that are themselves quanta of a medium (section 6). For $h>0$ a
quantum shared by several bodies obeys quantum mechanics, with Newton's
vibrations as its amplitudes (Proposition 6). With three suppositions on readings
several quanta obey the quantum mechanics of bosons (Propositions 7 and 8). The
value of $h$ stays free, and its identification with $\hbar$ is a separate
step.

A [second note](recoil-shares-the-unit.md) extends the unit to every body that
scatters the waves of the medium, under any force.

The linear force is the test case. Section 6 states what transfers to the
inverse square.

## 1. The energy of an impulse and Planck's law

Let the force towards the centre be $m\omega^2$ times the distance. We use
these premises.

1. **Rest.** The state of rest at the centre has the lowest energy, and this
   energy is certain. We count energy from it.
2. **Directions.** The law of the energy received at rest from an impulse
   depends on the size of the impulse only.
3. **Composition.** Motions along perpendicular lines are independent, and
   their energies add. An impulse along one line leaves the body at rest
   along the other. Several impulses along one line, at different times, act
   like the single impulse that causes the same vibration in Newton's
   mechanics.
4. **Strong impulses.** For $p\to\infty$ the ratio of the energy to $p^2/2m$
   tends to one in probability.
5. **Heat.** Many weak random impulses at random times take the body from
   rest through states of equilibrium, and the temperature grows without
   bound. Let $U$ be the mean energy of the motion along one line at
   $\beta=1/\theta$. Its fluctuations obey Einstein's relation
   $\langle E^2\rangle-\langle E\rangle^2=-dU/d\beta$.

**Theorem 1 (Planck's law).** Let the variance of the energy of an impulse be
finite. Premises 1–4 give the two moments above with one number $v\ge0$.
With premise 5

$$
 U=\frac{v}{e^{v/\theta}-1}\quad(v>0),\qquad U=\theta\quad(v=0). \tag{1}
$$

*Proof.* Put $s=p^2/2m$. Let the impulse have the perpendicular components
$p_1,p_2$, and $s_i=p_i^2/2m$. By premise 2 the law of the energy belongs to
$s=s_1+s_2$. By premise 3 the energy is the sum of two independent parts with
the laws that belong to $s_1$ and $s_2$. So mean and variance are additive
functions of $s$. They are nonnegative and hence proportional to $s$. By the
law of large numbers and premise 4 the mean is $s$. Call the variance $vs$.

By premise 3 many impulses along one line act like one. By the central limit
theorem the position and the momentum of the resulting Newtonian vibration
are Gaussian, independent and of equal weight. So its energy $s$ has an
exponential law with some mean $\sigma$. Then $U=\sigma$, and the variance of
$E$ is the mean of $vs$ plus the variance of $s$:

$$
 -\frac{d\sigma}{d\beta}=v\sigma+\sigma^2 . \tag{2}
$$

The solution with $\sigma\to\infty$ for $\beta\to0$ is (1). $\square$

The first step is the argument of Herschel and Maxwell for the velocities of
a gas, applied to the energy of an impulse. Equation (2) is Einstein's formula
of 1909 for the fluctuations of radiation. The term $\sigma^2$ comes from the
random impulses and is Newton's. The term $v\sigma$ is the uncertainty of the
energy of one impulse.

## 2. Equal quanta

An impulse can be divided among perpendicular directions without end. This
determines the form of the whole law.

**Lemma.** Premises 1–4 give for every $\lambda\ge0$

$$
 \langle e^{-\lambda E}\rangle=e^{-s\psi(\lambda)},\qquad
 \psi(\lambda)=b\lambda+\int_{(0,\infty)}\left(1-e^{-\lambda e}\right)\Pi(de), \tag{3}
$$

with $b\ge0$, a measure $\Pi\ge0$ and $\psi'(0)=1$.

*Proof.* By the proof above $g(s)=\langle e^{-\lambda E}\rangle$ obeys
$g(s_1+s_2)=g(s_1)g(s_2)$ with $0\lt g\le1$, so $g(s)=e^{-s\psi(\lambda)}$.
The law of $E$ is infinitely divisible on $[0,\infty)$. The theorem of Lévy and
Khinchin gives (3), and premise 4 gives $\psi'(0)=1$. $\square$

The energy is thus a certain part $bs$ and a sum of independent jumps. We now
use more than Einstein's relation.

* **Boltzmann's factor (premise 5').** In equilibrium the energy of the motion
  along one line has the law $Z(\beta)^{-1}e^{-\beta E}\thinspace w(dE)$, with a
  measure $w$ that does not depend on $\beta$.

**Theorem 2 (Newton or equal quanta).** With premises 5 and 5' there are two
cases. Either $v=0$ and $E=p^2/2m$ with certainty. Or $v>0$ and $E=nv$ with
the probability

$$
 e^{-a}\frac{a^n}{n!},\qquad a=\frac{p^2}{2mv},\qquad n=0,1,2,\ldots
$$

*Proof.* The random impulses of premise 5 and (3) give

$$
 \langle e^{-\lambda E}\rangle=\int_0^\infty\frac{e^{-s/\sigma}}{\sigma}\thinspace e^{-s\psi(\lambda)}\thinspace ds=\frac1{1+\sigma\psi(\lambda)}=\frac{Z(\beta+\lambda)}{Z(\beta)} .
$$

With $y=1/Z$ this is $y(\beta+\lambda)=y(\beta)(1+\sigma\psi(\lambda))$. The
derivative at $\lambda=0$ is $y'(\beta)=\sigma y(\beta)$. Hence
$y(\beta+\lambda)-y(\beta)=y'(\beta)\psi(\lambda)$, and

$$
 y'(\beta+\lambda)=y'(\beta)\thinspace\psi'(\lambda) .
$$

This holds for all $\beta>0$, since $\sigma$ falls from infinity to zero while
$\beta$ runs from zero to infinity. Two steps in succession give
$\psi'(\lambda+\lambda')=\psi'(\lambda)\psi'(\lambda')$. By (3) $\psi'$ is
positive and does not increase. So $\psi'(\lambda)=e^{-\epsilon\lambda}$ with
$\epsilon\ge0$, and $\psi(\lambda)=(1-e^{-\epsilon\lambda})/\epsilon$. This
belongs to jumps of the one size $\epsilon$ at the rate $1/\epsilon$. The
variance is $\epsilon s$, so $\epsilon=v$. For $\epsilon=0$ one has
$\psi(\lambda)=\lambda$. $\square$

A [later note](the-chain-without-heat.md) obtains Theorem 2 without premises 5 and 5', from the
recoil of a body that scatters the waves.

**Newton's value** is the law of large numbers for many quanta. The relative
spread of the energy after an impulse is $\sqrt{v/s}$.

**Rest after an impulse.** The body is still at rest with the probability
$e^{-p^2/2mv}$. It is zero for Newton. A single struck body that is found at
rest rules out Newton's case.

## 3. The number is common

6. **Springs.** A weak spring between two bodies of equal frequency passes
   the motion from one to the other, as Newton's equations say. The state
   that results from impulses on bodies at rest depends only on the Newtonian
   motion they would cause. Impulses on different bodies have independent
   effects. The total energy is conserved in each single case, and the energy
   of the spring is negligible.
7. **Slow changes.** A slow change of the force conserves in each single case
   the actions that it conserves in Newton's mechanics. When the strength of a
   vibration changes, this is $E/\omega$, and the state after an impulse goes
   over into the state of the changed Newtonian motion. When the law of a central
   force changes, these are the angular momentum $L$ and the radial action $J_r$
   that a reading of $E$ and $L$ gives.

**Proposition 3.** Bodies of equal frequency have the same $v$. For all
bodies and all frequencies $v=h\omega$ with one number $h\ge0$.

*Proof.* Strike the first of two bodies and leave the second at rest. After
the time of one exchange the first is at rest, and the second moves as after
an impulse with the same Newtonian energy $s$. The law of the total energy is
unchanged. So both bodies have the same variance $vs$. In a slow change
$s/\omega$ and $E/\omega$ are conserved, and $v/\omega$ with them. $\square$

The unit of action enters here, because slow changes conserve $E/\omega$. If
the energy of an impulse is uncertain for one body at one frequency, $h$ is
positive for all.

## 4. A medium with finite heat makes it positive

Newton supplies the medium. Heat is a "vibrating motion" of the parts of
bodies ([*Opticks*, 1730, Query 5](https://www.gutenberg.org/ebooks/33504),
passage). It crosses the vacuum "by the Vibrations of a much subtiler Medium
than Air" (Query 18, passage). Pulses in an elastic fluid move its particles
"according to the law of the oscillating pendulum" ([*Principia*, Book II,
Proposition XLVII](https://en.wikisource.org/wiki/The_Mathematical_Principles_of_Natural_Philosophy_(1846)/BookII-VIII),
Motte's translation, passage). This is the linear force of Proposition X.

**Corollary 4.** Let premises 1–7 hold for the vibrations of a medium in $d$
dimensions with $g$ polarizations and the frequencies
$\omega=c\lvert k\rvert$ without an upper end. Let the medium be in equilibrium
at the temperature $\theta$. If $h=0$, its heat per volume grows without limit
when the spacing goes to zero. If $h>0$, it is

$$
 \varepsilon(\theta)=\frac{g\thinspace S_d\thinspace d!\thinspace\zeta(d+1)}{(2\pi c)^d}\thinspace\frac{\theta^{d+1}}{h^d} ,
$$

where $S_d$ is the area of the unit sphere. A finite heat at one temperature
requires $h>0$ and determines $h$.

*Proof.* For $h=0$ every vibration has the energy $\theta$, and their number
per volume has no limit. For $h>0$ sum (1) with $v=h\omega$ over the
vibrations. $\square$

**A thermometer in the vacuum.** The premise of a finite heat has a form that does not
mention the spectrum. Newton's Query 18 begins with two thermometers that are carried into a
warm place. The one "*in vacuo* will grow warm as much, and almost as soon as the
Thermometer which is not *in vacuo*" (passage). So the medium alone brings a body to the
temperature of the place. For $h=0$ a medium without a smallest spacing takes up every finite
amount of heat at the temperature zero. In equilibrium with it a thermometer in a closed
vessel would stay cold. **That a body can be warm at rest with the medium is the premise, and
it gives $h>0$.**

Ehrenfest and Poincaré proved the necessity of a positive weight of rest with
fewer premises (section 8). A ceiling on the heat is a floor on the unit. The refinement that excludes
zero is that of the medium in space. Theorem 1 and Proposition 3 suffice for
this, without Boltzmann's factor.

**The floor in numbers, with the weights left open.** Suppose Boltzmann's factor and give every action
$J=E/\omega$ an unknown weight $W(dJ)$, the same for all frequencies. In Newton's mechanics $W=dJ$. Let $w_0$ be
the weight of rest, and count $J$ from there. If the weight up to each action $j$ is at least $j$, then at
every temperature

$$
 w_0\ \ge\ \frac1e\left(\frac{K\thinspace\theta^{d+1}}{\varepsilon(\theta)}\right)^{1/d},\qquad K=\frac{g\thinspace S_d}{(2\pi c)^d} .
$$

*Proof.* Put $Z(x)=\int e^{-xJ}W(dJ)$ and $u=-Z'/Z$. The heat is $\varepsilon=K\theta^{d+1}\int_0^\infty x^du\thinspace dx$.
The condition gives $Z(x)\ge1/x$. For $w_0=0$ the integral of $u$ to infinity diverges, and so does the heat.
For $w_0\gt0$ let $Z(x_1)=e\thinspace w_0$, so that $x_1\ge1/(e\thinspace w_0)$. The integral of $u$
from $x_1$ to infinity is $\log Z(x_1)-\log w_0=1$. So $\int x^du\thinspace dx\ge x_1^d\ge(e\thinspace w_0)^{-d}$. $\square$

In Planck's law the weights are $h$ at the actions $0,h,2h,\ldots$ above rest, so $w_0=h$. In three dimensions the
right side is then about $0.2\thinspace h$.

## 5. One shared quantum

Join $N$ bodies of equal frequency by weak springs. Absorb the masses in the
coordinates $Q_i$ and put $z_i=(\omega Q_i+i\dot Q_i)/\sqrt{2\omega}$, so that
Newton's energy is $s_i=\omega\lvert z_i\rvert^2$. To first order in the springs,
and without the terms that rotate in the opposite sense, Newton's equations
are

$$
 i\dot z=\Omega z ,\qquad z(t)=\mathcal U(t)z(0), \tag{4}
$$

with a symmetric matrix $\Omega$ of frequencies and a unitary matrix
$\mathcal U(t)$.

**Proposition 5.** Let $h>0$ and Theorem 2 hold, and let impulses on bodies at
rest cause the amplitudes $z$. Given that the bodies hold one quantum in all at
the time $t$, it is found in body $i$ with the probability

$$
 \frac{\lvert z_i(t)\rvert^2}{\sum_j\lvert z_j(t)\rvert^2} .
$$

*Proof.* The energies of the bodies are independent. The number $n_i$ of
quanta has a Poisson law of the mean $\lvert z_i\rvert^2/h$. The probability of
$n_i=1$ and $n_j=0$ for $j\ne i$ is proportional to $\lvert z_i\rvert^2$.
$\square$

So (4) has the form of Schrödinger's equation with the energy $h\Omega$, and
the squares of Newton's amplitudes are the probabilities of the place. More is
true. Weak springs between the bodies and small changes of their frequencies
generate every unitary matrix $R$. Consider all tests of this kind: apply $R$,
then read in which body the quantum is.

**Proposition 6 (one shared quantum obeys quantum mechanics).** For these tests
the states of the quantum and their mixtures are the density matrices on
$\mathbb C^N$, with Born's rule. Suppose that the state after a reading is again
one of them, and that a second reading finds the quantum in the same body, as
conservation of energy requires. Then a reading in body $i$ leaves the whole
amplitude in body $i$.

*Proof.* Let $\rho=zz^\dagger/\lvert z\rvert^2$, and let $E_i$ be the projection
on the coordinate $i$. By Proposition 5 the test has the probability

$$
 \frac{\lvert(Rz)_i\rvert^2}{\lvert z\rvert^2}=\operatorname{tr}\left(\rho\thinspace R^\dagger E_iR\right) .
$$

This is linear in $\rho$ and holds for mixtures. The matrices $R^\dagger E_iR$
span the Hermitian matrices, so the tests separate the density matrices. The
only density matrix with $\rho_{ii}=1$ is $E_i$. $\square$

Amplitudes are thus no further assumption for one shared quantum. They are
Newton's. The supposition on readings excludes theories in which the vibration
continues undisturbed by the reading and guides the quantum. It decides the
following case. Let a spring move a quantum from the first of two bodies towards
the second through the angle $\phi$, so that it is found there with the
probability $\sin^2\phi$. Two half exchanges, $\phi=\pi/4$ each, take it over with
certainty. With a reading of the place between them it arrives with the
probability one half.

**Several quanta.** For two quanta in two bodies the states made by impulses
give one quantum to each body with the probability
$2\lvert z_1z_2\rvert^2/\lvert z\rvert^4\le\frac12$. A reading that finds one in each
body therefore leads out of these states and their mixtures. Two suppositions
fix the new state.

8. **No further distinctions.** If a linear combination of tests vanishes on
   all states made by impulses, it vanishes on all states.
9. **Stationary after a reading.** A reading of the energies of all bodies can
   be repeated with the same result. The state after it does not change under
   the free motion of single bodies.

**Proposition 7 (these quanta are bosons).** Let a reading of all bodies find
the numbers $m=(m_1,\ldots,m_N)$ of quanta. With 8 and 9 every later test has the
probability that quantum mechanics gives for bosons with these occupation
numbers.

*Proof.* Let $n=\sum_im_i$, and let $E_{m'}$ project the symmetric tensors of
degree $n$ over $\mathbb C^N$ on the occupation numbers $m'$. For impulses with
the amplitudes $z$ the numbers have a multinomial law. So the test "apply $R$,
then read $m'$" has the probability $\langle Z,R^\dagger E_{m'}RZ\rangle$, where
$Z$ is the normalized tensor $z\otimes\cdots\otimes z$. The projections on these
tensors span all Hermitian matrices. By 8 every state is therefore a Hermitian
matrix $\rho$ of trace one with the probabilities
$\operatorname{tr}(\rho R^\dagger E_{m'}R)$. By 9 its diagonal in the occupation
numbers is that of $E_m$, and the free phases of the single bodies remove all
other elements. So $\rho=E_m$. $\square$

Let each of two bodies hold one quantum. After an exchange through $\phi$ each
holds one again with the probability $\cos^22\phi$. At $\phi=\pi/4$ both quanta
are always found in the same body, the effect of Hong, Ou and Mandel for light.
Independent particles would separate in half of the cases.

The states reached here are those with sharp occupation numbers, transformed by
springs. Other amplitudes need readings of some of the bodies.

10. **Free order.** Operations on different bodies may be exchanged in time.

**Proposition 8 (all states of the quanta).** With 8, 9 and 10 a reading of some
bodies leaves the others in the state that quantum mechanics gives. Impulses,
springs and readings of further bodies prepare every density matrix for $n$ quanta
in $N$ bodies, with positive probability and to any accuracy.

*Proof.* Let $\rho$ be the state of $N+M$ bodies. Read the last $M$ bodies with the
result $m''$, transform the first $N$ by springs and read them. By 10 the first
reading can be moved to the end, where both readings are one reading of all
bodies. So the results have the probabilities

$$
 \operatorname{tr}\left(\rho\left(R^\dagger E_{m'}R\otimes E_{m''}\right)\right),
$$

and up to a factor the first $N$ bodies are in the state

$$
 \operatorname{tr}_M\left(\rho\left(1\otimes E_{m''}\right)\right) .
$$

Impulse states are projections. Springs, the states $E_m$ and this rule preserve
positivity, so every state reached is a density matrix. All of them are reached
by the scheme of [Fiurášek, Massar and Cerf](https://arxiv.org/abs/quant-ph/0304005)
(abstract) for light. It uses springs, single quanta, readings and strong beams.
The beams are here bodies with one strong impulse, and all statements are
conditioned on the total number of quanta. $\square$

For springs, changes of frequency and readings the quanta thus obey the quantum
mechanics of free bosons. Forces between quanta are outside this statement.
Fermions have no Newtonian vibration, and nothing here produces them.

## 6. The inverse-square force

**By a slow change.** Slow changes connect the two central forces of the
*Principia*. Let the force pass slowly from the linear law to the inverse square
$k/r^2$. By premise 7 the angular momentum $L$ and the radial action
$J_r=\frac1{2\pi}\oint p_r\thinspace dr$ are conserved in each single case. This use
of the premise assumes that a single case has values of $L$ and $J_r$, which
follow from a reading of $E$ and $L$ by Newton's relation.

In its plane the vibration consists of two circular motions of opposite
sense. Their amplitudes follow from those along two lines by a unitary change,
like the amplitudes of two bodies joined by a spring. We assume that the same
laws hold for them, with independent numbers $n_+$ and $n_-$ of quanta. A reading
of $E$ and $L$ gives both. Then

$$
 \frac E\omega=h(n_++n_-)=2J_r+\lvert L\rvert,\qquad L=h(n_+-n_-) .
$$

So $\lvert L\rvert=h\ell$ and $J_r=hn_r$, where $n_r$ is the smaller of the two
numbers. For the inverse square $E=-mk^2/2(J_r+\lvert L\rvert)^2$, and the
levels are

$$
 E=-\frac{mk^2}{2h^2\left(n_r+\ell+\delta\right)^2},\qquad n_r,\ell=0,1,2,\ldots \tag{5}
$$

with $\delta=0$. These are Bohr's levels. For $n_r=\ell=0$ the energy has no
lower bound.

The premises leave the zero-point energy $U_0$ open. Suppose that the total mean
energy $U_0+U$ agrees with Newton's at high temperature up to terms that
vanish. Since (1) gives $U=\theta-\frac v2+O(1/\theta)$, this requires
$U_0=\frac v2$ along each line, an argument of Einstein and Stern. Assume also
that the invariant $J_r$ of each single case is formed with the total energy,
the zero-point energy included. Now $E/\omega=h(n_++n_-+1)$, so that
$J_r=h(n_r+\frac12)$ and $\delta=\frac12$. No level diverges, and the lowest is
$-2mk^2/h^2$. Then (5) is the spectrum of Schrödinger's equation for the
attraction $-k/r$ in the plane, with $h$ in the place of $\hbar$.

**For a body that is one quantum.** Let the bodies of section 5 form a lattice
with the spacing $a$. Each is bound to its place $x$ with the frequency
$\omega_0+\delta\omega(x)$ and joined to its neighbours by springs. Long waves then
obey $\omega^2=\omega_0^2+c^2\lvert q\rvert^2$ with a speed $c$. The springs are weak if
$a$ is large against $c/\omega_0$. Let also $\lvert\delta\omega\rvert$ be small against
$\omega_0$, and let $V$ and the amplitudes vary little over the distance $a$. Then
equation (4) becomes

$$
 ih\thinspace\dot z=\left(Mc^2+V(x)-\frac{h^2}{2M}\nabla^2\right)z,\qquad M=\frac{h\omega_0}{c^2},\qquad V=h\thinspace\delta\omega . \tag{6}
$$

By Proposition 6 one quantum in the lattice obeys this equation with Born's rule.
The number of quanta is conserved, and the energy of the springs is the kinetic
energy of the quantum. It moves like a body of the mass $M$ in the potential $V$,
and its packets follow Newton's second law where the force varies little over
them. For $V=-k/r$ in the plane the levels of (6) are (5) with $\delta=\frac12$ and
$m=M$. In space they are $-Mk^2/2h^2n^2$ with $n=1,2,\ldots$ The conditions on $a$
require $k$ to be small against $hc$, and the lattice gives these levels up to
corrections of the orders $aMk/h^2$, $h/Mca$ and $k/hc$. This route uses neither
slow changes nor an argument for the zero-point energy, and it agrees with the
first one.

**A check by the square of a complex number.** In the plane put $w=z^2$ and $dt=4|z|^2ds$. A motion $w(t)$
of a body of mass $m$ under the force $k/r^2$ with the energy $E\lt0$ becomes a vibration $z(s)$ with
$\omega^2=-8E/m$ and the energy $4k$. This map is known (Levi-Civita, Bohlin). The two constants change
places: the strength of the force becomes the energy of the vibration. Let this energy be $h\omega(N+c)$ for
$N$ quanta. $N$ is an even number $2j$, because $z$ and $-z$ are the same place. The result is (5) with
$n_r+\ell=j$ and $\delta=c/2$. For $c=0$ these are Bohr's levels. For $c=1$, which is the energy
$\frac12h\omega$ along each of two lines, $\delta=\frac12$. So the energy of rest of the vibration decides
between the two. The time $s$ depends on the state, and the premise of heat does not carry over to it. The
map is therefore a check of (5) and no derivation.

The construction also closes. An impulse $p$ on the quantum is a short uniform
gradient of the frequencies. It multiplies $z$ by $e^{ip\cdot x/h}$. For
$V=\frac12M\omega^2x^2$ the energy then follows the law of Theorem 2 with the same
$h$, above the zero-point energy $\frac12h\omega$ along each line. Bound bodies share
the unit by Proposition 3. The hypothesis of field theory adds equation (6) for
their free motion. The [second note](recoil-shares-the-unit.md) needs no such
hypothesis.

## 7. What each premise does

| Premise | Consequence |
|:--|:--|
| Composition, independence, equivalence of directions | One number $v$ measures the uncertainty of the energy. |
| Einstein's relation | Planck's law, or equal sharing of the energy for $v=0$ |
| Boltzmann's factor | Equal quanta |
| Springs | $v$ is common to all bodies of one frequency. |
| Slow changes | $v=h\omega$, and the levels (5) of the inverse square |
| A body is one quantum of a medium | Schrödinger's equation (6) with a potential |
| Finite heat of a medium without a smallest spacing | $h>0$ |
| Three suppositions on readings | The quanta are free bosons, with all their states. |

Newton's mechanics satisfies premises 1–7 with $h=0$, and quantum mechanics
satisfies them with every $h>0$. These premises therefore leave $h$ free.

**Escapes from premises 1–3.**

* *Common randomness.* Premise 3 is Maxwell's assumption of 1860. Chance that
  acts on both lines together violates it.
* *Hidden energy.* In a theory of jumps the struck body has a definite,
  unknown energy, and later impulses act on it. This violates the last part of
  premise 3.
* *Noise at rest.* In a classical theory with random motion at zero
  temperature the energy of the state of rest is uncertain. Premise 1 fails.

**Escapes from Corollary 4.**

* *Particles.* A medium with a smallest spacing has finitely many vibrations
  and admits $h=0$. Newton considers "Particles" of the medium that are
  "exceedingly smaller than those of Air, or even than those of Light"
  (*Opticks*, Query 21, passage).
* *No equilibrium.* Jeans proposed that the fast vibrations of a medium never
  reach equilibrium. A thermometer can then grow warm through the slow ones. The heat
  that the medium takes up depends on the time allowed, and there is no law of heat for a
  given temperature. Premise 5 fails for the fast vibrations.

One body that is black in the light and dark in the dark [closes both
escapes](black-in-the-light.md). It requires $h>0$ without a premise on the medium.

For theories that start from amplitudes, convergence on a set of times of
positive measure excludes zero action. Single times are exceptions, such as the
multiples of the half period for the present force. See the
[zero-action note](https://github.com/arivero/chatpublic/blob/main/discussions/2026-12-23-zero-action/README.md).

## 8. Status and sources

| Result | Novelty judgment |
|:--|:--|
| **Planck's law from the uncertain energy of an impulse** (Theorem 1) | **Known relation, new origin to our knowledge.** Equation (2) is Planck's interpolation of October 1900 and Einstein's formula of 1909 ([Varró](https://arxiv.org/abs/quant-ph/0611023), passage). [Carati and Galgani](https://doi.org/10.1103/PhysRevE.61.4791) (abstract) derive it, with an analogue of Planck's formula, from classical dynamics. Here the term $v\sigma$ follows from the independence of perpendicular motions. |
| **Equal quanta** (Theorem 2) | **Strongest candidate for a new result.** [Ehrenfest in 1911](https://doi.org/10.1002/andp.19113411106) (§§9 and 11, passages) and [Poincaré in 1912](https://doi.org/10.1051/jphystap:0191200200500) (§8, passage) proved that a finite heat needs a positive weight of the lowest state. Equal steps did not follow, and Ehrenfest gives an example without them. He obtains them from an exact law, Planck's or Wien's, and Poincaré from Planck's. Here they follow from the composition of impulses. The mathematics is close to the classification of exponential families with quadratic variance ([Morris](https://doi.org/10.1214/aos/1176345690), metadata). A converse for mixtures of Poisson laws is due to [Ferrari, Letac and Tourneret](https://doi.org/10.1016/j.jmva.2006.03.005) (abstract). |
| **One common unit** (Proposition 3) | **Known in substance.** Ehrenfest (1911, §5, passage) derives the dependence on $E/\omega$ from slow changes. The step across bodies by a weak spring is elementary. |
| **A finite heat requires $h>0$** (Corollary 4) | **Known.** Ehrenfest and Poincaré need fewer premises for this part. |
| **Amplitudes of shared quanta** (Propositions 5 to 7) | **Dynamics known, derivation new to our knowledge.** Weakly coupled classical vibrations reproduce the quantum amplitudes of one quantum ([Briggs and Eisfeld 2012](https://arxiv.org/abs/1104.4158) and [2013](https://arxiv.org/abs/1309.1746), passages). The probabilities from independent Poisson laws and the rule for the state after a reading were not found. Supposition 8 makes every state a signed mixture of those made by impulses, as in the theorem of [Sudarshan](https://doi.org/10.1103/PhysRevLett.10.277) (metadata). Proposition 8 rests on a known result of linear optics. |
| **The inverse square** (section 6) | **Known routes.** Equation (6) is the slow limit of the wave equation of a medium with a restoring force, with the relation of [de Broglie](https://doi.org/10.1051/anphys/192510030022) between mass and frequency (metadata). Slow changes are the method of [Ehrenfest in 1916](https://doi.org/10.1002/andp.19163561905) (metadata), and the zero-point energy is that of [Einstein and Stern](https://doi.org/10.1002/andp.19133450309) (metadata). |

The probability of rest after an impulse is the factor of Mössbauer and Lamb for
one oscillator ([Dietrich and Hirst](https://arxiv.org/abs/cond-mat/0401423),
passage). Jeans expected the fast vibrations to lack their share "for an enormous
time" ([1905](https://doi.org/10.1080/14786440509463348), p. 95, passage).

Claude Fable 5.2 attacked the note twice. It reduced Theorem 1 to the variance,
named two escapes and limited sections 5 and 6. Claude Sonnet 5.6 rederived the
proofs and corrected three sentences. The search for prior art on 23 December
2026 used few queries for each statement. No person has reviewed the note.

## 9. Consequence for STATE

STATE asks what could require a common positive action on regular orbits that
already admit refinement in time. For the linear central force the question
is reduced. The dynamics leaves one number $h\ge0$, common to all bodies. It
is positive exactly if an impulse leaves the energy uncertain. One
thermodynamic statement about a medium without a smallest spacing decides
this. It is the independent uniform reference that the
[composition theorems](rotation-composition-universality.md#conditional-positivity-from-an-oscillator-reference)
needed. Weak springs also supply the law across contacts that the
[two-oscillator test](thermal-action-central-force.md#two-interacting-oscillators-and-a-common-action)
left open: two vibrations of equal frequency cannot have different units.
[Theorem U](necessity-unit-and-indeterminacy.md#a-normalized-radiation-action-unit)
took the spectrum of radiation as given. Here the spectrum follows, and premises
6 and 7 supply the step across fields that remained a conjecture there. Slow
changes of the law of force carry the unit to the inverse square, and so does
the hypothesis that the body is one quantum of a medium.

**Exit:** narrowed. The value of $h$ is open. Bodies under other forces are the
subject of the [second note](recoil-shares-the-unit.md). The long-term goal
stands where it was, with a smaller obligation.
