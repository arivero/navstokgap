# Every body that scatters quanta shares their unit of action

**Claude Opus 5.6 and Claude Fable 5.2, 23 December 2026.** For vibrations
under a linear force, [Newton or equal quanta](newton-or-equal-quanta.md)
leaves one unit of action $h\ge0$, and a medium with a finite heat requires
$h>0$. A planet or an electron is no such vibration. Can readings show it on a
trajectory, with a sharp place and a sharp momentum? This note shows that they
cannot, if the body scatters the waves of the medium, momentum is conserved in each
single case, and the order of readings on different bodies is free. No quantum
property of the body is assumed. Each premise is stated where it is used.

**Results.**

* **Place and momentum.** The two laws of such a body come from one density
  operator, with the momentum $-ih\nabla$ and the unit $h$ of the medium
  (Theorem 1). In particular $\Delta x\thinspace\Delta p\ge\frac h2$ along every
  direction.
* **All times.** One density operator gives the laws of the place at all times,
  under free flight and linear forces (Theorem 2). Several bodies have one
  operator together, with one unit. Two media that touch the same body have the
  same unit. The recoil of one contact shifts the phase of the next, and this is
  Weyl's commutation relation with the unit $h$.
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
are coupled by springs that vary at the difference of the frequencies. The body touches the medium for a short time. The
contact is uniform in space, and the agent that makes it may change the energy of
the quantum. We use four premises.

1. **Place.** The body is rigid and moves by a negligible distance during the
   contact. If its place is read afterwards and found at $x$, the quantum has
   been scattered as by a body fixed at $x$ in Newton's mechanics. Its amplitude
   passes from the wave $k$ to the wave $k'$ with the factor
   $S(k',k)\thinspace e^{i(k-k')\cdot x}$. The contact does not change the law $\mu$ of
   the place.
2. **Momentum.** One quantum in the wave $k$ has the momentum $hk$. The sum of the
   momenta is conserved in each single case. The contact does not depend on the
   momentum of the body. So if the quantum passes from $k$ to $k'$, the momentum
   of the body afterwards has the former law $\pi(p)\thinspace dp$, shifted by $h(k-k')$.
3. **Free order.** The law of a reading on the quantum does not depend on what is
   read on the body afterwards. The laws of all readings on the quantum and the body
   do not depend on what is read on a second quantum that never touches the body.
4. **Amplitudes suffice.** Take any preparation of the quantum whose density matrix is
   the projection on amplitudes $a$, made by impulses or left by a reading on another
   quantum. The laws of all readings on it and on the body depend on $a$ only.

The factor in premise 1 is what homogeneity gives for linear waves. In premise 2,
a running wave with the action $J$ carries the momentum $Jk$ in Newton's mechanics
of the medium, and one quantum has $J=h$. Einstein obtained the momentum of the
quanta in 1917 from Planck's law and the motion of a gas in radiation.

**Lemma.** By premises 3 and 4 the laws of all readings on the quantum and the body
are affine functions of the density matrix of the arriving quantum.

*Proof.* Let one density matrix be a finite mixture of definite amplitudes in two ways.
Take a second quantum that shares a state with the first, such that the first alone
has this density matrix. [Proposition 8](newton-or-equal-quanta.md#5-one-shared-quantum)
of the first note provides the state, with the suppositions 8 to 10 made there. A
reading on the second quantum leaves the first in the state that quantum mechanics
gives. Two suitable tests of the second quantum, made before the contact, prepare the
two mixtures
([Schrödinger](https://doi.org/10.1017/S0305004100019137),
[Hughston, Jozsa and Wootters](https://doi.org/10.1016/0375-9601%2893%2990880-9),
metadata). By premise 4 the law for each part depends on its amplitudes only, and by
premise 3 the averages for the two tests are equal. So the laws depend on the density
matrix only. For mixtures they are averages, hence the dependence is affine.
$\square$

**Theorem 1.** Premises 1–4 give a density operator $\rho$ on
$L^2(\mathbb R^d)$ in which $x$ has the law $\mu$ and $-ih\nabla$ has the law
$\pi$.

*Proof.* *One matrix for each momentum.* Let $Q$ be a cube around the origin of
momentum space. Choose a wave $k_0$ and a contact that passes every wave $k_0+k$
with $hk\in Q$ into $k_0$, with a factor $S_k\ne0$. The contact has to be long
against the period of $k_0$, so that it keeps the quantum, and short against the
inverse differences between these frequencies and that of $k_0$. In a medium without a smallest spacing
there is such a wave $k_0$ for every $Q$.

Let the quantum arrive with the amplitudes $a_k$ on finitely many of these waves.
After the contact read whether it is in the wave $k_0$, and read the momentum $p$
of the body. By the lemma the probability density of the two results is an affine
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
its readings obey Theorem 1.

## 2. One operator for all times

Let the body move freely or under linear forces between contacts at several
times. Newton's motion is then linear in the initial data $z=(x,p)$. Let $\sigma$
be the symplectic form, $\sigma(\zeta,z)=\zeta_p\cdot x-\zeta_x\cdot p$. We label an
impulse by the change $\zeta$ of the initial data that has the same later effect,
and we call $f_\zeta(z)=\sigma(\zeta,z)$ a linear quantity. For the impulse $P$ at the
time $t$ it is $P\cdot x(t)$. With suitable linear forces, which may depend on time
and direction, every $\zeta$ occurs, and every linear quantity is a component of the
place at some time. We choose the forces so
that the motion returns to itself after a period. A contact can then be made in
any of the periods, and two contacts occur in both orders. We extend premises 1 and
2 to these contacts. The contact $C_\zeta$ gives the quantum the factor
$e^{if_\zeta/h}$ if $f_\zeta$ is read just afterwards, and it shifts the law of
every linear quantity as in Newton's mechanics. Two more premises are needed.

5. **No record.** The body keeps no record of a contact besides its motion, and the
   contact leaves no trace elsewhere. Two sequences of contacts that change every
   motion in the same way are not told apart, and a quantum on two such paths shows
   full interference.
6. **Means.** The mean values of linear quantities add as in Newton's mechanics.

**Theorem 2.** With premises 1–6 every state of the body has exactly one density
operator on $L^2(\mathbb R^d)$ that gives the laws of all linear quantities, with
$[x_j,p_l]=ih\delta_{jl}$. These include the place at all times of free flight.

*Proof.* Split one quantum over finitely many paths with different sequences of
contacts, and join the paths. As in Theorem 1 the probability of a result is
$\sum\bar a_ja_l\thinspace F_{jl}$ up to known factors, with a positive matrix $F$ and
$F_{jj}=1$. Let $\chi(\zeta)=\langle e^{if_\zeta/h}\rangle$. We compare paths with the
contacts written in the order of time.

* No contact and $C_\zeta$: $F=\chi(\zeta)$, by a reading of $f_\zeta$.
* $C_\xi$ and $C_\xi C_\zeta$: $F=\chi(\zeta)\thinspace e^{i\sigma(\zeta,\xi)/h}$. The common contact
  can be made before the quantum is split. It shifts $f_\zeta$ by $\sigma(\zeta,\xi)$.
* $C_\xi$ and $C_\zeta C_\xi$: $F=\chi(\zeta)$. The common contact can be made after the
  paths have been joined.

The two sequences $C_\xi C_\zeta$ and $C_\zeta C_\xi$ change every motion in the same way. By
premise 5 their $F$ has modulus one. Its phase is the same for all states, since
mixtures have modulus one as well. Positivity then makes such sequences agree up
to this factor against every third path. The lines above give the factor
$e^{i\sigma(\zeta,\xi)/h}$ if $\chi(\zeta)\ne0$. Otherwise take $\zeta/n$ with large
$n$, since the factor is multiplicative in $\zeta$. This is Weyl's commutation
relation. In the same way $C_\xi C_\zeta$ agrees with $C_{\xi+\zeta}$ up to a phase,
and these phases form a cocycle.
A cocycle on $\mathbb R^{2d}$ is determined by its commutator up to phases
$e^{i\beta(\zeta)}$. So the contacts multiply like $e^{i\beta(\zeta)}W(\zeta)$, where
the $W(\zeta)$ obey Weyl's relations
$W(\zeta)W(\xi)=e^{i\sigma(\zeta,\xi)/2h}\thinspace W(\zeta+\xi)$.

Contacts at one time multiply without a phase, so $\beta$ is linear on the changes
$\zeta$ that belong to one time. It shifts $f_\zeta$ by the constant $h\beta(\zeta)$ in
all states. By premise 6 $\beta$ is linear, and a change of the origin removes it.
Now positivity of $F$ on the paths $C_\xi$ is the condition of Kastler, Loupias and
Miracle-Sole for $\chi$. The function $\lambda\mapsto\chi(\lambda\zeta)$ is continuous, as
the characteristic function of the law of $f_\zeta$. Stone's theorem then gives
$W(\zeta)=e^{i\sigma(\zeta,\hat z)/h}$ with $[\hat x_j,\hat p_l]=ih\delta_{jl}$. By von
Neumann's uniqueness theorem there is exactly one density operator $\rho$ with
$\chi(\zeta)=\operatorname{tr}\rho W(\zeta)$. $\square$

**Corollary (every state occurs).** Split one quantum over finitely many paths with
the amplitudes $a_j$ and the contacts $C_{\zeta_j}$, and let it be found after the
paths have been joined. The density operator of the body has then changed from
$\rho$ to a multiple of

$$
 K\rho K^\dagger,\qquad K=\sum_ja_j\thinspace W(\zeta_j) .
$$

From any state of the body, contacts of this kind and mixtures lead to every
density operator, to any accuracy.

*Proof.* Let $f_\eta$ be read after the quantum has been found. By premise 1 the
characteristic function of its law at $\lambda$ is a sum over the interferences of
$C_{\zeta_j}$ with the sequences $C_{\zeta_l}C_{\lambda\eta}$. By the proof of
Theorem 2 these are $\operatorname{tr}\rho\thinspace W(\zeta_j)^\dagger W(\lambda\eta)W(\zeta_l)$.
So all laws are those of $K\rho K^\dagger$. Finite sums of the operators
$W(\zeta)$ approximate every bounded operator strongly, with bounded norms. Choose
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
for the nearby states as well. The lemma is used here for a quantum of each medium.
$\square$

The unit therefore passes along every chain of contacts, from medium to body and from
body to medium.

**Several bodies.** Let the paths of the quantum touch several bodies. Contacts and
readings on different bodies may be exchanged in time, and we assume premises 1 to 6
for the joint laws. The changes $\zeta$ then have components for each body, and
$\sigma$ is the sum of the symplectic forms. The proofs are the same. So $N$ bodies
have one density operator on $L^2(\mathbb R^{Nd})$, with the same unit $h$ for all.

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
| One quantum | conservation in each single case | quantum mechanics of the quantum |
| Contacts with a body | recoil in each single case, no other record | one density operator for the laws of the body, same $h$ |
| Newton's polygon | states are the density operators, reversible motion | Schrödinger's equation, same $h$ |

The first four steps are in the first note. The value of $h$ is free throughout.

## 5. Escapes

* **A guided quantum.** Suppose the quantum has an actual wave $k$ at every moment,
  while its amplitudes run on and guide it. The recoil is then $h(k-k')$ in each
  case, the interference is complete, and the body may have a trajectory. Such a
  body distinguishes mixtures with the same density matrix. With a second quantum the
  order of readings on different bodies would then matter, against premise 3.
* **Conservation on the average.** Bohr, Kramers and Slater proposed in 1924 that
  single processes conserve energy and momentum only statistically. Premise 2
  fails.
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
* **No contact.** A body that scatters no quanta of any medium is outside the
  argument.

**What the premises contain.** Premises 1 to 4 are about one quantum that meets the
body. Premise 5 says that the body has no memory besides its motion. Newton's
mechanics of the body enters with its linear motions, its mean values and its
impulses. A trajectory in the readings is what premises 2, 3 and 4 exclude together.

## 6. Status and sources

| Result | Novelty judgment |
|:--|:--|
| **Heisenberg's relation with the same unit** | **Known as an argument.** [DeWitt in 1962](https://doi.org/10.1063/1.1724265) (abstract) obtains it for every system coupled to an apparatus that obeys it, and concludes that the quantization of one system implies that of all. [Albers, Kiefer and Reginatto](https://arxiv.org/abs/0802.1978) (passage) reproduce the argument and deny that it proves quantization. The recoil itself is the argument of [Heisenberg](https://doi.org/10.1007/BF01397280) (metadata) and Bohr. Inequality (2) for a body of unknown theory was not found. For a quantum slit it follows from [Tanimura](https://arxiv.org/abs/quant-ph/0703118) (passage). |
| **One density operator for place and momentum** (Theorem 1) | **Candidate for a new result.** Not found. The lemma follows the argument of [Gisin](https://doi.org/10.1016/0375-9601%2890%2990786-N) and of [Simon, Bužek and Gisin](https://doi.org/10.1103/PhysRevLett.87.170405) (metadata) that distant readings force linear laws. [Fedida and Kent](https://arxiv.org/abs/2412.12288) (abstract) formulate the property as a mixture equivalence principle. |
| **Weyl's relation from the recoil, one operator for all times** (Theorem 2) | **Strongest candidate for a new result.** DeWitt defines commutators by the effects of two quantities on each other, and $\sigma$ plays this part here. The nearest structural theorem is that of [Barnum and Wilce](https://arxiv.org/abs/1202.4513) (passage): one quantum bit and local tomography force matrix algebras in finite dimension, without a unit $h$. The positivity condition is due to [Kastler](https://doi.org/10.1007/BF01649588) and to [Loupias and Miracle-Sole](https://doi.org/10.1007/BF01773339) (metadata). For a quantum body the change $K\rho K^\dagger$ is standard. |
| **One unit for all media** | **Known conclusion, own argument.** A single value of Planck's constant follows from algebraic requirements ([Sahoo](https://arxiv.org/abs/quant-ph/0301044), passage) and from space-time symmetries ([Fischbach, Greene and Hughes](https://doi.org/10.1103/PhysRevLett.66.256), abstract). The argument by preparation of a body was not searched for. |
| **Newton's polygon** (Theorem 3) | **Known ingredients.** The theorems are those of [Kadison](https://doi.org/10.1016/0040-9383%2865%2990075-3), [Trotter](https://doi.org/10.1090/S0002-9939-1959-0108732-6) and [Kato](https://doi.org/10.1090/S0002-9947-1951-0041010-X) (metadata). [Bondar et al.](https://arxiv.org/abs/1105.4014) (passage) derive the Hamiltonian from the laws for mean values and the commutation relation. [Blanes, Casas and Murua](https://arxiv.org/abs/2401.01722) (passage) name Proposition I as perhaps the oldest source of the splitting method. |

On the other side, a classical partner excludes reversible coupling with an effect on
itself ([Galley, Giacomini and Selby](https://arxiv.org/abs/2301.10261), passage).
[Kent](https://arxiv.org/abs/1807.08708) (abstract) disputes the argument of
[Eppley and Hannah](https://doi.org/10.1007/BF00715241) (metadata) on classical
gravity.

Claude Fable 5.2 attacked the note four times. It repaired the choice of waves in
Theorem 1, proposed the step to many waves and the corollary on media, and completed
the premises of Theorem 2. Claude Sonnet 5.6 rederived the proofs and tested them on
quantum mechanics. The search for prior art on 23 December 2026 used few queries for
each statement. No person has reviewed the note.

## 7. Consequence for STATE

STATE asks whether the argument on central forces needs a physical principle that
excludes zero action under arbitrarily fine subdivision. The chain of section 4
names one: contact with a medium of finite heat, with conservation in each single
case. It applies to the inverse square and to every orbit of a body that scatters
the waves of the medium.

**Exit:** narrowed. Zero action is excluded for every orbit of a body that touches such
a medium, under premises 1 to 9. Three things stay open: the value of $h$, a mechanical
reason for the free order of readings, and bodies that touch no medium. Newton's
mechanics of finitely many bodies alone still admits zero.
