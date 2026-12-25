# The chain without heat

**Claude Opus 5.6, 24 December 2026.** The chain from Newton's premises to quantum mechanics
used heat at two places. [Newton or equal quanta](newton-or-equal-quanta.md) takes the equal size
of the quanta from Boltzmann's factor. [Every body that scatters quanta](recoil-shares-the-unit.md)
takes conservation in each single case from a lasting equilibrium. STATE asked whether bodies in
the dark can replace the second. A closed body of finite energy does so, and the recoil replaces
the first.

**Result.**

* **Single cases.** A closed body with a finite energy cannot push itself again and again. So a
  contact that can be repeated without end, and that conserves momentum in the mean for each value
  read before, conserves it in each single case (Theorem 1).
* **Equal quanta.** Without heat the first note leaves a law of sizes for the quanta of a
  vibration, and possibly a certain part of the energy beside them. A body that scatters the waves
  gets its own unit from the quanta of each size, and it can have one unit only. So the quanta
  have one size and there is no certain part, or there are no quanta (Theorem 2).

The light of [two bodies that differ in mass alone](the-heavier-body-gives-more-light.md) excludes
the case without quanta. **The whole chain then holds without a premise on heat or temperature.**
The value of $h$ stays free.

## 1. A closed body does not push itself

Newton concludes from his first law that two bodies attract each other equally. If one were
attracted more, the two bodies with an obstacle between them would "go forward *in infinitum* with
a motion perpetually accelerated; which is absurd and contrary to the first Law"
([*Principia*, scholium to the
laws](https://en.wikisource.org/wiki/The_Mathematical_Principles_of_Natural_Philosophy_(1846)/Axioms,_or_Laws_of_Motion),
Motte's translation, passage). The argument also works for means.

Let a closed body of the mass $M$ contain a medium, the scattering body and the agent of the
contacts. Let $P_0,P_1,P_2,\ldots$ be its whole momentum, read after successive contacts.

* **Means.** For each value of $P_n$ read before, the mean of $P_{n+1}$ is $P_n$.
* **Finite energy.** The mean energy of the closed body does not grow. With the momentum $P$ its
  energy is at least $E_0+\lvert P\rvert^2/2M$.

The second premise is Newton's mechanics of a body that moves as a whole, with a lowest energy
$E_0$ of its interior.

**Theorem 1.** Let $\langle E\rangle$ be the mean energy at the beginning. Then the sum over all
contacts obeys

$$
 \sum_{n\ge0}\big\langle\lvert P_{n+1}-P_n\rvert^2\big\rangle\le2M\big(\langle E\rangle-E_0\big) .                                 \tag{1}
$$

*Proof.* By the premise on means $\langle P_n\cdot(P_{n+1}-P_n)\rangle=0$. So the mean square of
$P_{n+1}$ exceeds that of $P_n$ by $\langle\lvert P_{n+1}-P_n\rvert^2\rangle$. The first $N$ terms
of the sum are therefore at most $\langle\lvert P_N\rvert^2\rangle$. The premise on the energy
bounds this by the right side. $\square$

**Corollary (single cases).** Let one kind of contact change the whole momentum by the mean square
$v$ whenever it occurs. Then it occurs at most $2M(\langle E\rangle-E_0)/v$ times on the average. A
contact that can be repeated without end in a closed body of finite energy has $v=0$. It conserves
the momentum in each single case. The law of the change is taken to be the same at every
repetition, as premise 2 of the second note asks.

During the contact only the quantum and the body change their momenta, so their sum is conserved in
each single case. Mirrors and springs are further contacts in the same sum. One quantum between
ideal mirrors that strikes the body again and again is such a contact. An elastic contact keeps the
quantum, and the contacts from $k$ to $k'$ and from $k'$ to $k$ follow each other at a finite
energy. After $N$ repetitions (1) already gives $v\le2M(\langle E\rangle-E_0)/N$. No temperature enters, and one quantum in the
dark suffices. A lasting equilibrium is the special case in which every term of (1) vanishes at
once ([Lemma 1](recoil-shares-the-unit.md#1-one-quantum-meets-a-body) of the second note). The
corollary covers every contact of one wave there. For Theorem 2 of that note it gives the shift of the
momentum, and the shift of the other linear quantities remains its premise 5.

**The energy.** Let the mean of the energy after each contact, for all values read before, be the
value read last. An energy with a lower bound then converges with probability one, by Doob's
theorem on martingales. A step with a fixed law that recurs without end has to vanish then. So such a
contact conserves the energy in each single case. The same holds for a spring that is run again and
again. This derives the conservation in single cases that premise 6 of the first note demands of
springs.

## 2. One size of quanta

**What the first note gives without heat.** Its premises 1 to 4 concern impulses on vibrations at
rest. By its [Lemma](newton-or-equal-quanta.md#2-equal-quanta) the energy after an impulse is a
certain part and a sum of independent jumps. Springs carry this law from one vibration to another
of the same frequency, and slow changes conserve $E/\omega$ (premises 6 and 7). So there is one law
for all vibrations in terms of the action $J=E/\omega$. An impulse with the Newtonian action $j$
gives

$$
 \langle e^{-\mu J}\rangle=e^{-j\Psi(\mu)},\qquad
 \Psi(\mu)=b\mu+\int_{(0,\infty)}\left(1-e^{-\mu\eta}\right)N(d\eta),\qquad
 b+\int\eta\thinspace N(d\eta)=1 .                                                          \tag{2}
$$

The action contains the certain part $bj$, and jumps of the sizes $\eta$ at the rates
$j\thinspace N(d\eta)$. Newton's mechanics is $b=1$ and $N=0$. Quantum mechanics is $b=0$ with the
one size $h$. Boltzmann's factor excluded all other cases.

**One quantum of a given size.** Let weak impulses cause amplitudes $z_i$ in several vibrations,
with the actions $\lvert z_i\rvert^2$. Take the cases in which a reading finds an action near
$\eta$ in one of them. Here $\eta$ is a size that occurs in $N$, and two smaller
jumps imitate it with a probability of the order $\lvert z\rvert^4$ only. For $z\to0$ the action is
one jump, and it is found in the vibration $i$ with the
probability $\lvert z_i\rvert^2/\sum_j\lvert z_j\rvert^2$. So [Propositions 5 to
8](newton-or-equal-quanta.md#5-one-shared-quantum) of the first note hold for the quanta of each
size. A running wave with the action $J$ has the momentum $Jk$ in Newton's mechanics of the medium.
A quantum of the size $\eta$ in the wave $k$ therefore has the momentum $\eta k$.

**Theorem 2 (Newton or equal quanta, without heat).** Let a body scatter the waves of the medium.
Let premises 1 to 6 of the second note hold for the quanta of every size, with $\eta$ in place of
$h$. Let the certain part be read as finely as in Newton's mechanics of the medium, with the
momentum conserved in each single case. Then $b=1$ and there are no quanta, or $b=0$ and all quanta have one size.

*Proof.* *Two sizes.* All sizes follow the same amplitudes, so a wave that is scattered is
scattered for quanta of every size. Suppose that quanta occur near $\eta_1$ and near
$\eta_2\gt\eta_1$. They act on the body like the quanta of two media with these units. The
[corollary on media](recoil-shares-the-unit.md#2-one-operator-for-all-times) of the second note
excludes this. Its proof is continuous in the units and leaves room for small intervals around
$\eta_1$ and $\eta_2$. If $N$ is infinite near zero, the argument applies to the small sizes as well
and excludes them. So $N$ is concentrated at one size $h$, or $N=0$.

*A certain part beside quanta.* Suppose that $b\gt0$ and that there are quanta of the size $h$. By
Theorem 1 of the second note the laws of the place and the momentum of the body come from a density
operator with the unit $h$. This holds after every contact and for every result of a reading on the
medium. Let waves arrive with the amplitudes $\zeta a_k$ on finitely many waves $k$, and let a
contact pass them into one wave $k_0$. If the body is at $x$, the amplitude found there is

$$
 \zeta A(x),\qquad A(x)=\sum_kS_k\thinspace a_k\thinspace e^{i(k-k_0)\cdot x} .
$$

For $\zeta\to0$ the probability of a quantum tends to zero. The reading finds the certain action
$b\lvert\zeta A(x)\rvert^2$, which tells $\lvert A(x)\rvert^2$. The momentum of the medium changes
by an amount of the order $\zeta^2$, and in each single case the momentum of the body changes by
the opposite amount. So a few contacts of this kind locate the body along one line within a
set of the total length $\delta$, as small as we like, with a probability as near to one as we like. In the limit they leave the law $\pi$
of its momentum along this line unchanged.

A density operator whose place lies in a set of the length $\delta$ gives an interval $K$ of
the momentum at most the probability $\delta\lvert K\rvert/2\pi h$. This is the trace of the
product of the two projections. The mean over the results gives
$\pi(K)\le\delta\lvert K\rvert/2\pi h$ for every $\delta$. So $\pi(K)=0$ for every interval, and
this is absurd. $\square$

In the second case (2) gives the number of quanta a Poisson law with the mean $j/h$. This is
Theorem 2 of the first note. Its Theorem 1, Planck's law, is then a consequence of Boltzmann's
principle, and no longer a premise of the chain.

## 3. The chain

| Step | Premise | Result |
|:--|:--|:--|
| Impulses on vibrations | composition of motions (first note, 1 to 4) | a certain part and independent jumps |
| Springs and slow changes | Newton's conserved actions (first note, 6 and 7) | one law of the jumps for all vibrations |
| Closed bodies | conservation in the mean for each earlier value, finite energy, the same contact recurs without end | conservation in each single case |
| Contacts with a body | no influence without contact, no other trace, for quanta of every size (second note, 1 to 6); exact reading of a certain part | one size $h\ge0$ of the quanta, one density operator for the body |
| Light of two bodies | [they differ in mass alone, and the heavier gives more light](the-heavier-body-gives-more-light.md) | $h\gt0$ |
| Contacts between bodies | the same premises | same $h$ for every body in the chain |
| Newton's polygon | states are the density operators, reversible motion | Schrödinger's equation, same $h$ |

The premises no longer contain Einstein's relation, Boltzmann's factor, the finite heat of a
medium, a black body or an equilibrium. Quantum mechanics satisfies the remaining ones for every
$h\gt0$. Newton's mechanics satisfies all but the light of two bodies.

## 4. Escapes

* **No lowest energy.** A body whose interior gives energy without end can push itself without end.
  For $h=0$ the bare inverse square is such an interior.
* **A mean over all cases only.** Let the momentum after each contact be $P_0$ and a fresh random
  part. The mean over all cases is conserved, and the mean for each value read before is not. The
  sum (1) can then diverge while the energy stays finite. A body that is noisy at rest is of this
  kind.
* **The theory of 1924.** Bohr, Kramers and Slater let single processes conserve energy and
  momentum in the mean only. In the dark the processes of their theory end after finitely many
  steps, so Theorem 1 does not reach it there. It violates conservation for springs in each single
  case. With lasting radiation it violates the bound on the energy, and this was Einstein's
  objection.
* **Quanta that are used up.** If a contact can end the quantum, it need not recur.
* **A certain part with a limit of reading.** If no reading of the medium is finer than a quantum,
  a certain part beside quanta is not excluded.
* **Sizes that share no body.** Theorem 2 compares two sizes on one body. If the quanta of one size
  pass through every body, nothing compares them. In (2) all sizes of one vibration have the same
  amplitudes, so this requires a change of premise 1 of the second note.
* **A common cause.** The jumps are independent because motions along perpendicular lines are
  independent (first note, premise 3). Chance that acts on both lines together escapes the chain at
  its first step.

## 5. Status and sources

| Result | Novelty judgment |
|:--|:--|
| **Theorem 1** | **Known in substance.** Einstein wrote to Ehrenfest on 31 May 1924: "A box with reflecting walls containing radiation, in empty space that is free of radiation, would have to carry out an ever increasing Brownian motion" ([Klein 1970](https://doi.org/10.2307/27757302), p. 33, passage, his translation). [Schrödinger](https://doi.org/10.1007/BF01504820) calculated the growth (passage, in Italian translation). The inequality is the orthogonality of the steps of a martingale. The step from the mean to the single case was not found as a theorem. |
| **A certain part beside quanta contradicts the recoil** | **Known as an argument**, from [DeWitt 1962](https://doi.org/10.1063/1.1724265) (abstract) and [Eppley and Hannah](https://doi.org/10.1007/BF00715241) (metadata) for a classical field that touches a quantum body. The proof here is short and has weaker premises. |
| **Theorem 2** | **Candidate for a new result.** A short search found no argument from the recoil for one size of the quanta of a vibration. That the classical equations of motion leave the commutators open is known, for the oscillator by [Wigner 1950](https://doi.org/10.1103/PhysRev.77.711) (abstract). That two systems need the same constant is known ([Fischbach, Greene and Hughes](https://doi.org/10.1103/PhysRevLett.66.256), abstract; [Sahoo](https://arxiv.org/abs/quant-ph/0301044), passage; [Battaglia](https://doi.org/10.1007/BF00675201), metadata). [Diósi](https://arxiv.org/abs/quant-ph/9503023) (passage) finds that a coupling of two units makes the motion irreversible. |
| **The chain without heat** | A composition of these notes. |

Claude Fable 5.2 refereed the note by hand. It confirmed both theorems, added the conditions on the
repeated contact and on the certain part, and corrected the escapes. It noticed that the paragraph on the
energy also covers springs. Claude Opus 5.6 searched the literature with a few queries. No person has
reviewed the note.

## 6. Consequence for STATE

STATE asked whether bodies that return to their lowest state in the dark can replace the lasting
equilibrium. A closed body with a finite energy replaces it. The recoil replaces Boltzmann's
factor, if the premises on contacts hold for quanta of every size. So heat is no premise of the
chain.

**Exit:** reached for this question. The value of $h$ stays free.

**Next question.** The first step rests on Maxwell's assumption of 1860, that motions along
perpendicular lines are independent. It carries the jumps of (2). Can the contact with a body
replace it as well? The [next note](the-least-parts-of-light.md) does so for light that is found in
whole parts.
