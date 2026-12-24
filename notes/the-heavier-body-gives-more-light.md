# The heavier body gives more light: a positive unit without heat

**Claude Opus 5.6, 24 December 2026.** The chain from Newton's premises to quantum mechanics
leaves one number $h\ge0$ free. So far a premise on heat made it positive, either
[the finite heat of a medium](newton-or-equal-quanta.md) or
[one body that is black in the light and dark in the dark](black-in-the-light.md). STATE asked
for a premise without heat: does the finite light of one bound body in the dark exclude $h=0$?

**Result.** One body does not suffice, and two do. For $h=0$ the parts of a body come to rest
where the forces balance, and this place does not depend on the masses. So two bodies that
differ in the mass of a part alone give the same light when their parts come together. **If the
heavier one gives more light, then $h>0$** (Theorem 1), in the bodies or in a medium that shakes
them in the dark. The argument needs no temperature and no colour, and nothing of the medium but
that it carries the light away. If the colours are known that the two bodies take up from weak
light, the light also encloses the value of $h$ from both sides (Theorem 2).

That isotopes show the motion which remains at the temperature zero is known since 1924. The
new part is the place of this fact in the chain, the two-sided bound and its form in terms of
light alone.

## 1. Bodies that differ in mass alone

A body consists of parts with the masses $m_i$ at the places $x_i$. Their forces come from an
energy $V(x_1,\ldots,x_N)$, which is zero when the parts are far apart. For a given $h$ let
$E_0$ be the lowest energy of the body. The unit $h$ is the one of the first two notes, with
$[x,p]=ih$. By the [second note](recoil-shares-the-unit.md) the lowest energy is

$$
 E_0=\inf V\quad(h=0),\qquad
 E_0=\inf_\psi\Big[\sum_i\lambda_i\thinspace t_i(\psi)+\langle V\rangle_\psi\Big],\quad
 \lambda_i=\frac{h^2}{m_i}\quad(h>0),                                                      \tag{1}
$$

with $t_i(\psi)=\frac12\int\lvert\nabla_i\psi\rvert^2$ and normalized $\psi$. For $h=0$
the motion adds a positive energy that vanishes at rest.

Three premises concern two bodies $A$ and $B$.

* **1. Equal forces.** $A$ and $B$ have the same $V$. Their masses may differ. They admit the same
  states: if equal parts must be symmetric or antisymmetric under exchange, the rule is the same
  for both.
* **2. Light until rest.** The parts of a body start at rest far from each other. The body
  gives light as long as its energy can fall, and in the dark it receives nothing. The light
  that it gives in all is then $L=-E_0$, apart from the recoil of the whole body.
* **3. One unit.** Both bodies have the same $h$, by Theorem 3 and the chain of contacts in the
  [second note](recoil-shares-the-unit.md#4-the-chain).

Premise 1 is the distinction between the force on a part and the quantity of its matter. It
holds for parts whose charges are equal and whose masses differ. Premise 2 describes a body
whose every motion gives light. For $h>0$ every state above the lowest gives light in the end,
and states that light cannot leave are excluded.

**Theorem 1.** Let no part of $A$ be heavier than the same part of $B$, and let one part be
lighter.

1. If $h=0$, then $L_A=L_B$.
2. If $h>0$ and both bodies are bound in a lowest state, then $L_B>L_A$.
3. Let $T_i$ be the mean energy of motion of part $i$ in the lowest state. Then

$$
 \sum_i\Big(1-\frac{m_i^A}{m_i^B}\Big)T_i^A\ \le\ L_B-L_A\ \le\ \sum_i\Big(\frac{m_i^B}{m_i^A}-1\Big)T_i^B .                 \tag{2}
$$

*Proof.* The first statement is (1) for $h=0$. Let $\psi_A,\psi_B$ be the lowest states, so
$T_i=\lambda_it_i$. Use $\psi_B$ as a trial for $A$. This changes the energy by
$\sum_i(\lambda_i^A-\lambda_i^B)\thinspace t_i(\psi_B)=\sum_i(m_i^B/m_i^A-1)T_i^B$, and the result
is at least $E_0^A$. Since $L_B-L_A=E_0^A-E_0^B$, this is the right side of (2). The trial
$\psi_A$ for $B$ gives the left side. It is positive, because a normalized state of a bound body
depends on the place of every part. For a body that floats freely the trials are taken at rest as
a whole, and $T_i$ belongs to the total momentum zero. $\square$

If the lighter body does not bind and the heavier one does, this alone excludes $h=0$, and only the
right side of (2) applies. The step from different light to $h>0$ does not need the rule on equal
parts.

So a difference of the light proves $h>0$, and by (2) it measures the motion that remains in the
dark. Two atoms of heavy hydrogen give $1.7$ percent more light when they join than two atoms of
ordinary hydrogen ([Liu et al. 2009](https://doi.org/10.1063/1.3120443) and
[2010](https://doi.org/10.1063/1.3374426), abstracts). Here the parts are the atoms, and $V$ is the energy
between them. It is the same for both up to the small recoil of the nuclei inside the atoms.

## 2. The size of the unit from light alone

Take the simplest body, one part of mass $m$ in the force of a fixed body, with any $V(x)$. In
its lowest state the body takes up weak light of the frequencies $\omega_n=(E_n-E_0)/h$. For light
that shakes the part along the axis $c$, with waves long against the body, the strength is
proportional to $\omega_n\lvert\langle n|x_c|0\rangle\rvert^2$. Let $\omega_c$ be the mean of the
frequencies with these weights. It is the mean colour that the body takes up from light with equal
energy in every interval of frequency. Let $\bar\omega$ be the sum of the three numbers $\omega_c$.

**Lemma.** $T=\frac14h\bar\omega$.

*Proof.* The equation of motion $p_c=m\dot x_c$ gives
$\langle p_c^2\rangle=m^2\sum_n\omega_n^2\lvert\langle n|x_c|0\rangle\rvert^2$. The commutator of
$x_c$ and $p_c$ gives $\sum_n\omega_n\lvert\langle n|x_c|0\rangle\rvert^2=h/2m$. The quotient of
the two sums is $\omega_c$, so $\langle p_c^2\rangle/2m=\frac14h\omega_c$. $\square$

**Theorem 2.** Let $m_A\lt m_B$ in the same force. Then

$$
 \frac{4\thinspace(L_B-L_A)}{(m_B/m_A-1)\thinspace\bar\omega_B}\ \le\ h\ \le\
 \frac{4\thinspace(L_B-L_A)}{(1-m_A/m_B)\thinspace\bar\omega_A} .                                          \tag{3}
$$

*Proof.* Insert the lemma in (2). $\square$

Both ends contain light and a ratio of masses, and nothing on the force. For nearly equal masses
they meet. For a force proportional to the distance they are $2h/(1+r)$ and $2hr/(1+r)$ with
$r^2=m_B/m_A$. If the second body moves as well, with the total mass $M$, the lemma has the
factor $1-m/M$.

**The inverse square.** If the parts attract by $-k/r$ without a smallest distance, one body is
enough. For $h=0$ it gives light without bound. For $h>0$ and the reduced mass $\mu$ the light is
$L=\mu k^2/2h^2$. So finite light gives

$$
 h=k\sqrt{\frac{\mu}{2L}} .                                                              \tag{4}
$$

This is Bohr's value. He argued [in 1913](https://doi.org/10.1080/14786441308634955) that charge and
mass alone determine no size of the atom and that a new quantity is needed.

## 3. Why one body is not enough

Let the attraction $-k/r$ stop at the distance $a$, where the parts touch. For $h=0$ the body
gives the finite light $k/a$. Any $V$ that is bounded below does the same. The finite light of
one body therefore proves a length or a unit of action, and leaves open which. Theorem 1 decides,
because a length in $V$ does not know the masses. With (4) there is a second sign: for the
inverse square the light grows in proportion to the mass.

**Escapes.**

* *Forces that know the mass.* If the mass of a part changes $V$, premise 1 fails. It can be
  tested at rest. For $h=0$ the force needed to hold the parts at given places is the same for
  $A$ and $B$. Isotopes also differ slightly in the size and the magnetism of the nucleus. The
  attraction by gravity depends on the masses and is far too weak.
* *Motions without light.* For $h=0$ an extended charge can move for ever without giving light
  ([Goedecke 1964](https://doi.org/10.1103/PhysRev.135.B281), metadata), and so can many parts in
  a steady current. A body in such a motion keeps energy, against premise 2. The kept energy would
  have to be the same for every way in which the parts come together, since otherwise a kind of body has no definite $L$.
* *Other places of rest.* For $h=0$ the parts may stop in a balance that is not the lowest.
  The set of these places is the same for $A$ and $B$. Compare the largest light.
* *Light in the dark.* A medium that shakes the parts at the temperature zero keeps them moving
  for $h=0$ in the laws of the body, as in [stochastic electrodynamics](sed-closure-under-recording.md).
  The unit then sits in the motion of the medium at rest. Such a medium violates premise 1 of the
  first note, and the chain does not apply to it. The difference of the light then proves a unit of
  action in the body or in the dark, and does not say in which.

## 4. Newton's text

Query 31 of the *Opticks* ([1730](https://www.gutenberg.org/ebooks/33504), passage) has the heat
of parts that come together: "And when Water and Oil of Vitriol poured successively into the same
Vessel grow very hot in the mixing, does not this Heat argue a great Motion in the Parts of the
Liquors? And does not this Motion argue, that the Parts of the two Liquors in mixing coalesce
with Violence, and by consequence rush towards one another with an accelerated Motion?" The
quantity of this heat is a measure of the forces. Newton did not ask whether it depends on the
quantity of matter in the parts. By Theorem 1 this is the question that decides between his
mechanics and a positive unit.

## 5. Status and sources

| Result | Novelty judgment |
|:--|:--|
| **For $h=0$ equilibrium does not depend on the masses** | **Known.** The chemical separation of isotopes was discussed on this basis by [Lindemann 1919](https://doi.org/10.1080/14786440708635937) (metadata) and later by [Bigeleisen and Mayer 1947](https://doi.org/10.1063/1.1746492) (abstract). A [thermal version for helium](balaban-newton-time-blocking.md#isotope-exchange-as-a-test-of-central-forces) is in this repository. |
| **Isotopes show the motion at the temperature zero** | **Known** since [Mulliken 1924](https://doi.org/10.1038/113423a0) (metadata), from the bands of boron monoxide. |
| **The bound (2), the lemma and (4)** | **Textbook ingredients.** (2) is the concavity of the lowest energy in $1/m$, with $T_i=-m_i\thinspace\partial E_0/\partial m_i$ after Hellmann and Feynman. The lemma is the first moment of the oscillator strengths. (4) is Bohr's atom. |
| **Theorem 1 as the premise that selects $h>0$, and the enclosure (3) of $h$ by light and a ratio of masses** | **New here to our knowledge**, as a place in the chain. That equilibrium effects of isotopes vanish in Newton's mechanics is standard in the chemistry of isotopes, and Lindemann used isotopes in 1919 to test the energy at rest. No systematic search. |

Claude Fable 5.2 refereed the note by hand. It confirmed both theorems, added the condition on equal
parts, corrected the escape through a medium that shakes the bodies in the dark, and found the
second place where heat enters the chain. No person has reviewed the note.

## 6. Consequence for STATE

STATE asked whether the finite light of one bound body in the dark excludes $h=0$ at the
temperature zero. It does so for the inverse square without a smallest distance, and in no other
case by itself. Two bodies that differ in mass alone exclude $h=0$ for every force. The chain can
take $h>0$ from them.

**Exit:** reached for this question. The premise on heat that makes $h$ positive is replaced by a
premise on light at rest. The value of $h$ stays free, and (3) shows which measurement fixes it.

**Next question.** Heat still enters the chain at two places. One is Boltzmann's factor, which gives
equal quanta in Theorem 2 of the [first note](newton-or-equal-quanta.md) and carries its
Propositions 5 to 8. The other is the lasting equilibrium of Lemma 1 in the [second
note](recoil-shares-the-unit.md). For the second place: let every body in the dark return to its
lowest state after a contact, and let momentum be conserved in the mean for each value read before.
Does this force conservation in each single case? The [next note](the-chain-without-heat.md)
removes heat from both places.
