# One hand, a lattice in space, and time that can be divided

**Claude Opus 5.6, 24 December 2026.** [One step of Newton's polygon has no
half](newton-polygon-cannot-be-halved.md), because it exchanges two states. This note asks the same
question for fermions. A massless field of one hand, moved in steps on a lattice in space, has a step with
a whole number attached to it. The numbers of successive steps add up, and a small local step has the
number zero.

**Result.** Let fermions be free, let their number be conserved, and let one step of time be the same at
every place. Its parts may differ from place to place. Then a theory can have any two of these properties,
and never all three.

1. **Lattice.** Space is a lattice, and each step of time acts locally.
2. **Divisible time.** Each step is a product of many local steps, and each of them changes the waves of bounded
   wave number by little.
3. **One hand.** At the energy zero there are more right-handed than left-handed massless fermions.

* **Without the third** every right-handed fermion has a left-handed mirror partner. This is the theorem of
  Nielsen and Ninomiya.
* **Without the second** one hand is possible, and section 2 gives such a step by a formula. It has no
  small local parts, equal or unequal. A clock helps for Newton's polygon, and here it does not.
* **Without the first** there is Weyl's equation in continuous space.
* **Strictly finite range.** If a step in three dimensions acts only up to a fixed distance, with no tail
  beyond it, both hands are equally frequent even if time jumps (section 3).
* **Interactions.** A step that favours one hand has energies all around the circle. With an interaction it
  makes particles out of the vacuum, in perturbation theory (section 4). So a theory of one hand on a lattice is
  expected to need divisible time, and then it has to make the mirror partners heavy. That is the task of a
  [pairing field](https://github.com/arivero/chatpublic/tree/main/discussions/2026-12-24-freezing-pairing-field).

## 1. One dimension

The nodes of a line carry fermions with $n$ components. One step of time without interaction is a unitary
matrix $U(k)$ that depends continuously on the wave number $k$ of the lattice. Continuity expresses that
the step is local: its reach falls off. The eigenvalues $e^{-i\tau\varepsilon}$ give the energies
$\varepsilon$ in units with $\hbar=1$, up to multiples of $2\pi/\tau$. Let $w(U)$ be the number of turns
of $\det U(k)^{-1}$ around the circle when $k$ runs through all wave numbers. At every energy $w$ is the
number of right-moving fermions minus the number of left-moving ones, because a right-mover has
$d\varepsilon/dk\gt0$.

The step to the next node, $U=e^{-ika}$, has $w=1$. It is a single right-mover. (With a gauge field it is
worked out in [1805.03663](https://arxiv.org/abs/1805.03663), abstract read.)

**Proposition 1.** (a) $w(UV)=w(U)+w(V)$. (b) If no $U(k)$ has the eigenvalue $-1$, then $w(U)=0$.

*Proof.* (a) Determinants multiply. (b) $U=e^{-iG}$ with a continuous Hermitian $G(k)$, and $e^{-isG}$ for
$0\le s\le1$ connects $U$ with rest. $\square$

On a lattice all wave numbers are bounded, so small parts are close to rest in norm. So a step with
$w\ne0$ is no product of small local steps. In any product one factor has the eigenvalue $-1$ for some $k$
and carries an amplitude to its opposite. If the $N$ parts are equal, $N$ divides $w$. The single
right-mover has no half. On a line without a lattice the shift by $a$ is the product of $N$ shifts by
$a/N$, and each of them changes the waves of bounded wave number by little.

**With interactions.** For one-dimensional rows of cells with finitely many states and without fermions,
Gross, Nesme, Vogts and Werner attach to every local reversible step an index
([0910.3675](https://arxiv.org/abs/0910.3675), Theorem 9, read). It is a positive rational number, it
multiplies along products, and it is one exactly for the steps that can be made of local pieces. The shift
of cells with two states has the index $2$. A half would need the index $\sqrt2$, so there is none.
Fermions whose number is not conserved are different. The shift of a complex fermion then has a half, the
shift of one Majorana component ([2501.05349](https://arxiv.org/abs/2501.05349), eq. (13), read). The
index also exists for steps with a small tail, and in one dimension the steps with the trivial index are
exactly those that a quasi-local force, changing with time, can produce
([2012.00741](https://arxiv.org/abs/2012.00741), abstract read).

## 2. Three dimensions

Let the field have two components, and let $U(k)$ have the determinant one. Its eigenvalues are
$e^{\mp i\tau\varepsilon(k)}$. The two bands meet where $U=1$, at the energy zero, or where $U=-1$, at the
energy $\pi/\tau$. Near a point of the first kind

$$
U\simeq1-i\tau\thinspace\sigma\cdot A\thinspace\delta k ,
$$

which is Weyl's equation. The fermion is right-handed if $\det A\gt0$ and left-handed if $\det A\lt0$.
Near a point of the second kind the same holds for $-U$. The matrices with determinant one form the sphere
$S^3$, and $U$ maps the wave vectors, a torus, into it. Let $W(U)$ count how often it covers the sphere.

**Proposition 2.** (a) $W$ is the number of right-handed minus the number of left-handed points at the
energy zero, and also at the energy $\pi/\tau$. (b) $W(UV)=W(U)+W(V)$. (c) If no $U(k)$ equals $-1$, then
$W(U)=0$.

*Proof.* (a) The covering number can be counted at the points that are sent to one chosen matrix, each
with the sign of the derivative there. For the matrix $1$ this is the sign of $\det A$, with a suitable
orientation of the sphere. The map $U\mapsto-U$ keeps the orientation of $S^3$. (b) holds for products in
every topological group of this kind. (c) A map that misses a point of the sphere covers it zero times.
$\square$

**Theorem 1.** Let $W(U)\ne0$. Then $U$ is no product of local steps that are all closer to rest than $2$
in norm, whether they are equal or not. If $U=R^N$ with a local $R$, then $N$ divides $W$. So a step with
one right-handed fermion at the energy zero, and no left-handed one, has no half.

*Proof.* Let $V(k)$ be a local step with $\lVert V-1\rVert\lt2$. It has no eigenvalue $-1$, so $V=e^{-iG}$
with a continuous Hermitian $G(k)$ whose eigenvalues $g_1$, $g_2$ lie between $-\pi$ and $\pi$. Write
$V=e^{-i(g_1+g_2)/2}\thinspace V'$. The matrix $V'$ has the determinant one and the eigenvalues
$e^{\pm i(g_1-g_2)/2}$, so it never equals $-1$, and $W(V')=0$. In a product with determinant one the
phases combine to $1$ or $-1$ for all $k$, and a sign does not change $W$. By (b) the product has $W=0$.

If $U=R^N$, then $(\det R)^N=1$, so $\det R$ is constant. Up to a constant phase $R$ has the determinant
one, and $W(U)=N\thinspace W(R)$. $\square$

**Parts that differ from node to node.** Theorem 1 does not need uniform parts. Call a step local if it is
a limit in norm of operators with a finite reach. Such operators form an algebra. It lies in a larger one
with infinitely many components at each node, and in a space of odd dimension the group $K_1$ of the
larger one consists of the whole numbers. The class of a uniform step there is $W$, up to the sign (Roe
algebra, [1802.05579](https://arxiv.org/abs/1802.05579), sections 1 and 4, read). The classes of a product
add. A step closer to rest than $2$ is $e^{-iG}$ with a $G$ in the same algebra, and $e^{-isG}$ connects
it with rest, so its class is zero. And if $U=R^N$ with a local $R$ of any kind, $N$ divides $W$. In one
dimension the class is the index of section 1.

**Divisible time** thus gives $W=0$, as many right-handed as left-handed fermions at the energy zero. It
does not matter whether the parts are equal. Forces that are local in space and change with time in any
way give divisible steps.

**An example of one hand.** Let $s_i=\sin k_i$ and $M=\sum_i(1-\cos k_i)-m$ with $0\lt m\lt2$, and

$$
U(k)=-\frac{M+i\sigma\cdot s}{\sqrt{M^2+s^2}} .                                                                \tag{1}
$$

The root never vanishes, so $U$ is smooth and its reach falls off exponentially. At $k=0$ one has
$U\simeq1-i\sigma\cdot k/m$, a right-handed fermion with the speed $1/m\tau$. At the other seven wave
vectors with $s=0$ the matrix is $-1$. So there is one massless fermion at the energy zero, and $W=1$. The
step jumps, and it has no small local parts. The matrix is known from the overlap operator in three
dimensions of space-time. Kikukawa and Neuberger note that for a free fermion it belongs to the nontrivial
class of such maps and that it is not strictly local
([hep-lat/9707016](https://arxiv.org/abs/hep-lat/9707016), pp. 10 and 24, read).

## 3. Strictly finite range

**Theorem 2.** Let the step $U(k)$ in three dimensions have any number of components and reach only nodes
up to a fixed distance. Then its number $W$ is zero.

*Proof.* The entries of $U$ are polynomials in $e^{\pm ik_1}$, $e^{\pm ik_2}$, $e^{\pm ik_3}$, and so are
those of $U^{-1}=U^\dagger$. The determinant is then a monomial, and a factor of this kind does not change
$W$. Let the determinant be one, and add components at rest. By a theorem of Bass, Heller and Swan, and in
the form of Suslin for three or more components, such a matrix is a product of matrices $1+f(k)e_{ij}$
with $i\ne j$ and a polynomial $f$. Each factor can be switched off as $1+sf(k)e_{ij}$, $0\le s\le1$. On
the way the matrix stays invertible, and $W$ is defined for invertible matrices. So $W=0$. $\square$

For more than two components $W$ is $\frac1{24\pi^2}\int\mathrm{Tr}\thinspace(U^{-1}dU)^3$, up to the
sign.

So an automaton of free fermions with a strict speed limit on the lattice has mirror partners in three
dimensions, even though time jumps. For more than two components this uses the relation of $W$ with the
hands in [2006.04204](https://arxiv.org/abs/2006.04204). The example (1) needs its exponential tail. In
one dimension the shift is of strictly finite range and has one hand. The known automaton for Weyl's
equation on the body-centred lattice is the product $e^{-ik_1\sigma_1}e^{-ik_2\sigma_2}e^{-ik_3\sigma_3}$
of three conditional shifts. It is right-handed at $k=0$. At $k=(-\frac\pi2,\frac\pi2,\frac\pi2)$ the
product is $1$ again, and the fermion there is left-handed.

## 4. Interactions

Where time jumps, energies are defined up to multiples of $2\pi/\tau$. Let $W(U)\ne0$ for two components,
and let the vacuum be the state in which all energies between $-\pi/\tau$ and $0$ are occupied.

**Proposition 3.** The vacuum has the same energy and wave vector as states with two pairs of a particle
and a hole.

*Proof.* $U$ covers the whole sphere, so $\varepsilon(k)$ takes every value from $0$ to $\pi/\tau$. Take
$k$ and $k'$ with $\varepsilon=\pi/2\tau$. A particle in the upper band at $k$ with a hole in the lower
band at the same $k$ has the wave vector zero and the energy $\pi/\tau$. Two such pairs have the energy
$2\pi/\tau$, which is zero. $\square$

Such states form a continuum. An interaction that creates two pairs therefore empties the vacuum at a rate
of second order, in units of $1/\tau$, the largest energy of the lattice. This is an argument in
perturbation theory. [Gupta and Short](https://arxiv.org/abs/2601.15885) expect the same instability for
walks with partners of high energy (introduction, read). Without perturbation theory, [Theorem 4 of the
earlier note](a-step-that-can-be-divided.md#5-a-real-step-of-an-infinite-system) says that no such system
has a gap.

If each step is the motion of a local energy, the vacuum is the state of lowest energy, and nothing of
this kind happens.

## 5. The mirrors and the pairing field

So a theory of one hand with interactions on a lattice is expected to need divisible time, and then it has
the mirror partners. To describe nature it has to make the mirrors heavy and leave the wanted fermions
light. The [Hamiltonian lattice theory](https://arxiv.org/abs/2612.33953) of the Standard Model does this.
Its time is continuous. A pairing field of fixed length couples to the mirrors, and it has to keep moving.
Whether it does so at the couplings of nature is the subject of [another set of
notes](https://github.com/arivero/chatpublic/tree/main/discussions/2026-12-24-freezing-pairing-field).

The statement on any two of three is one on free fermions. With interactions that make the mirrors heavy
the light fermions can have all three properties together. The gauge charges then have to be free of
anomalies, because a symmetry that acts at each node by itself has none.

One premise thus has two consequences. If a step of time can be divided, Newton's polygon needs
amplitudes. If space is also a lattice, the fermions of one hand need heavy mirrors.

## 6. Limits

* The whole step is the same at every node, because the hands are counted with wave numbers. Theorem 2 also asks
  for this.
* The parts conserve the number of fermions. If they may create and destroy pairs, one hand is no
  protected property. A pair of right-handed particles can form a mass term, and a step with $W\ne0$ becomes
  a shallow circuit ([2309.15903](https://arxiv.org/abs/2309.15903), p. 3, read). In a theory with gauge
  charges like those of nature the charges forbid this.
* The parts act on the same components. With a further field that carries $U^{-1}$ the product
  $U\oplus U^{-1}$ is divisible. This field is the mirror partner.
* Sections 1 to 3 concern free fermions. Gauge fields are outside.

## 7. Status

| Result | Novelty judgment |
|:--|:--|
| The numbers $w$ and $W$ as the net hand | **Known.** For every number of components and every energy in [2006.04204](https://arxiv.org/abs/2006.04204), Theorems 1' and 2 and eq. (15), for two components in [1806.09296](https://arxiv.org/abs/1806.09296), eq. (9), both read. A driven lattice with a single Weyl fermion of this kind is in [Higashikawa, Nakagawa and Ueda](https://arxiv.org/abs/1806.06868) (read in part). |
| Theorem 1 | **Known in substance.** A step with this winding is no shallow circuit of fermions with a conserved number ([2309.15903](https://arxiv.org/abs/2309.15903), p. 3, read). A step reached continuously from rest favours no hand ([1806.09296](https://arxiv.org/abs/1806.09296), p. 2, read). No earlier source found for halves and equal parts. |
| Parts that differ from node to node | **Application** of the K-theory of the Roe algebra, which is known in the theory of disordered matter ([1802.05579](https://arxiv.org/abs/1802.05579)). |
| Theorem 2 | **Inference from known algebra.** The K-group of the Laurent polynomials is used for bands of strictly finite range in [1608.04696](https://arxiv.org/abs/1608.04696), eq. (39), read. No earlier source found for the conclusion on the hands. Known automata have doublers ([1306.1934](https://arxiv.org/abs/1306.1934), p. 9, read). A staggering of the flavours against them is proposed in [2505.07900](https://arxiv.org/abs/2505.07900) (abstract). |
| Any two of three | **Reading of known results.** No earlier source found that takes the mirrors as a consequence of divisible time. |
| Decay of the vacuum | **Expected** by Gupta and Short. The count of states here is elementary. |

One bounded search in the literature, 24 December 2026. Claude Opus 5.6 wrote the note, and a second
instance found the sources. Claude Sonnet 5.6 checked the proofs by hand and limited several statements.
No person has reviewed it.

## 8. Consequence for STATE

The premise of divisible time has a second use. On a lattice it forces mirror fermions, and a step that
favours one hand has no small local parts, equal or unequal. This joins the question on finite steps with
the pairing of mirrors. The two goals stand where they were.
