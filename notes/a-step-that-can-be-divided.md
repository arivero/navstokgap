# Dividing a pushed step: a theorem on points, and a reason for amplitudes

**Claude Fable 5.2 and Claude Opus 5.6, 24 December 2026.** Newton's polygon joins free motion
and pushes at equal intervals (*Principia*, Book I, Proposition I). [An earlier
note](how-much-action-in-one-step.md) shows that with a unit of action such a step is the motion of
an energy, and that without a unit it is the motion of none. The unit was supposed there. This
note asks for a reason that does not suppose it.

**Premise D.** What happens in the time $\tau$ happens in $N$ equal parts, and each part changes
little when $N$ is large.

**Result.**

* **Points violate the premise.** A step made of a free motion and a push is not the $N$-th power
  of any small motion of points if the paths that enter and leave a point of rest cross at an angle
  (Theorem 1). The pendulum with pushes is an example. [Newton's own polygon](newton-polygon-cannot-be-halved.md) violates
  the premise for a simpler reason, at every interval and for every power of the distance except the first.
* **Amplitudes always obey it.** Every step has a root of every order, and the root of high order
  is close to rest (Proposition 2).
* **No unit is supposed.** The step then has a frequency. The unit of the [first
  note](newton-or-equal-quanta.md) turns the frequency into an energy.
* **One step and the gap.** In a finite box one Euclidean step has a unique vacuum and a gap for
  every $h\gt0$. No property of a single step gives the gap of the infinite system (section 4).
* **A gap needs time that can be divided.** An infinite system whose real time runs in equal steps
  has no gap at any $h$, unless every motion repeats after $N$ steps (Theorem 4). So pushes at
  regular times can describe a part of a world with a gap, and never the whole.

So for pushes with such a crossing, a motion that can be divided without end is no motion of points.
The premise says nothing against continuous forces.

## 1. Points

**Theorem 1.** Let $S$ be a diffeomorphism of a surface (invertible, smooth to first order in both
directions) with a saddle point of rest $p$ (a hyperbolic fixed point). Let the curve that leaves $p$ and the curve
that enters $p$ cross at an angle at a point $q\ne p$. Then there are a ball $D$ around $p$ and a
number $\varepsilon\gt0$ with this property: no map $R$ that moves every point of $D$ by less than
$\varepsilon$ has a power $R^N=S$, for any $N\ge1$.

*Proof.* $R^N=S$ gives $RS=R^{N+1}=SR$. So $R$ commutes with $S$ and with its inverse.

Take the points whose whole backward orbit under $S$ stays within $\delta$ of $p$. For small
$\delta$, say $\delta\le\delta_0$, they lie on one smooth arc $\Gamma_-$ through $p$. The same holds
for forward orbits and an arc $\Gamma_+$. This is the theorem of the stable manifold. Let $D$ be the
closed ball of radius $\delta_0/2$ around $p$, and let $\varepsilon\le\delta_0/2$.

The point $q$ leaves $p$, so for some $n$ the point $y=S^{-n}q$ and its backward orbit lie in $D$.
The backward orbit of $Ry$ consists of the points $S^{-k}Ry=R\thinspace S^{-k}y$. They lie within
$\varepsilon+\delta_0/2\le\delta_0$ of $p$. So $Ry$ lies on $\Gamma_-$. In the same way $Ry'$ lies on
$\Gamma_+$, where $y'=S^mq$ for some $m$.

Therefore $Rq=S^nRy$ lies on the arc $S^n\Gamma_-$, and $Rq=S^{-m}Ry'$ lies on the arc
$S^{-m}\Gamma_+$. Both arcs contain $q$ and cross there at an angle, so near $q$ they meet nowhere
else. By continuity of $S^n$ the point $Rq$ is as close to $q$ as we like if $\varepsilon$ is small.
Hence $Rq=q$, and $Sq=R^Nq=q$. But the points $S^kq$ approach $p\ne q$. $\square$

The root $R$ need not be continuous, nor keep areas, nor belong to a family of roots. It is only
asked to move the points near one point of rest by little.

**Corollary.** Let the $N$ equal parts of a step $S$ of this kind move the points of the ball $D$ by at
most $C/N$. Then $N$ is bounded. For the pendulum with pushes at equal intervals the crossing is proved
for every strength of the push ([2021](https://www.jstage.jst.go.jp/article/forma/36/1/36_15/_article/-char/en),
Theorem 1.1, statement read, proof not checked), and for short intervals by
[Gelfreich](https://doi.org/10.1007/s002200050553) (corollary to the main theorem, preprint read).

**A shorter way.** Let a state $u$ return after $q\ge2$ steps and not earlier, and let no other state
near $u$ return after $q$ steps. A part $R$ that moves $u$ by little keeps it, because
$S^qRu=RS^qu=Ru$. Then $S=R^N$ keeps it too, a contradiction. The pendulum has such a state for every
interval and every strength of the push. With the speed of half a turn per interval it is pushed only at
the bottom and at the top, where the push has no effect. So the step exchanges two states. Take the
interval as the unit of time, and let a push change the speed by $-K\sin x$. The derivative of two steps
at these states has the trace $2-K^2$ and the determinant one. For $K\gt0$ it has no eigenvalue one, so
no other state nearby returns after two steps. This needs no crossing of paths.

**What the premise does not exclude.**

* A motion with a conserved energy on a line has all its roots, the motions during $\tau/N$.
  Continuous forces are of this kind, and so is a push $-kx$ proportional to the distance as long as
  $k\tau^2\lt4$. A stronger attraction of this kind already has no square root.
* A single root that is not small can exist: $S=R^2$ with $R$ a pushed step.
* That most points, outside a set of small measure, move by little is too weak a premise. Some maps with
  such crossings lie in a flow whose motions are defined only up to sets of measure zero (literature of
  Bernoulli flows, from records only). A bound for almost all points near the whole path of $q$ is
  enough. The points that stay close to this path during $n$ steps, before and after, have a positive
  measure and lie close to $q$, and a part maps almost all of them into points that stay close during
  $n-m$ steps, with a fixed $m$. For large $n$ they are still close to $q$ after $N$ parts, and $S$ has moved them to $Sq$.
* Probabilities can fail as well. The exchange of two states is a step of a chain and has no root
  of order two.
* Pushes at random times are divisible for points. If the pushes come at a constant rate and the
  body moves by a fixed law between them, the probabilities at later times form a continuous family,
  and every part of a stretch of time is a motion of the same kind. The theorem needs pushes at
  regular times.

**Finitely many states.** For a system with finitely many states at each energy the premise fails at once.
Let the step be a one-to-one map of the states that conserves the energy, and suppose that for every $N$ it
is the $N$-fold repetition of such a map. Then nothing moves. At an energy with $\nu$ states every such map
$R$ obeys $R^{\nu!}=1$, and it is enough to take $N=\nu!$. Hardy's continuity axiom (section 6) separates
classical from quantum probability by the same fact.

## 2. Amplitudes

**Proposition 2.** (a) Every unitary step $U$ has for every $N$ a unitary root $V$, $V^N=U$, with
$\lVert V-1\rVert\le2\sin\frac\pi{2N}$. (b) If the roots form a family with $V_sV_t=V_{s+t}$ and
$V_\tau=U$, and $V_t\psi\to\psi$ for $t\to0$, then $V_t=e^{-itG}$ with one self-adjoint $G$.

*Proof.* (a) Write the phases of $U$ as $e^{-i\theta}$ with $-\pi\lt\theta\le\pi$, and give $V$ the
phases $e^{-i\theta/N}$ (spectral theorem). Then $\lvert e^{-i\theta/N}-1\rvert=2\sin\frac{\lvert\theta\rvert}{2N}$.
(b) is the theorem of Stone. $\square$

So a push of any strength can be divided. $G$ is a frequency, fixed level by level up to multiples of
the rate $1/\tau$ of the steps. If the step carries less than half a quantum of action, the root in (a)
belongs to the one energy of [Theorem 1 of the earlier
note](how-much-action-in-one-step.md#2-the-energy-of-a-step).

For $h=0$ the step also moves densities in the space of positions and momenta in a linear way, and
(a) gives roots there. A root that keeps densities positive is again a map of points, up to sets of
measure zero (Ionescu Tulcea, quoted in [2512.19893](https://arxiv.org/abs/2512.19893), p. 5).
Theorem 1 excludes it when it moves the points by little, also if it is defined almost everywhere only
(section 1). What remains for $h=0$ are roots that turn densities negative or that move points far.

## 3. What this adds to the chain

[The chain of notes](the-chain-without-heat.md) finds one unit $h\ge0$ common to all bodies and
needs an observation to exclude zero. Here a premise about time does it for one class of motions. If
bodies are moved by pushes with such a crossing, and if every stretch of time can be divided into
equal parts that change little, then points have to be given up. Positive densities carried by a
continuous motion have to be given up as well. A reason for
regular pushes is still missing. The least parts of light, each scattered in one act, do not supply
it, because they arrive at random times.

**How large must the unit be?** The energy that a pushed step of points lacks shows as a leak. In
each step a small area $\Phi$ of positions and momenta crosses the curves that would be closed for a
conserved energy. Quantum motion through such a leak is suppressed for $h\gg\Phi$ and follows the
points for $h\ll\Phi$, with one universal curve in $\Phi/h$
([1206.3118](https://arxiv.org/abs/1206.3118), abstract read). An experiment with caesium atoms in a
pulsed standing wave, a pendulum with regular pushes, found the same
([quant-ph/9902025](https://arxiv.org/abs/quant-ph/9902025), abstract read). For fine steps the area
between the crossing curves falls like $e^{-c/\tau}$ (from memory). So a very small unit is enough.
With an area $A_0$ of the size of the motion, every $h\gt0$ hides the leak as soon as $\tau$ is
shorter than about $c/\ln(A_0/h)$. For $h=0$ no step is fine enough.

## 4. One step and the gap

On a lattice the energy of a gauge field is read from one Euclidean step $T$ with the kernel
$e^{-S/h}$, where $S$ is the action between two neighbouring times.

**Proposition 3 (known).** Let $T$ be a positive self-adjoint operator on a compact space of fields
with a continuous kernel.

1. If no state is sent to zero, $T=e^{-aH}$ for exactly one self-adjoint $H$.
2. If the kernel is strictly positive, the largest eigenvalue $\lambda_0$ is simple. The gap
   $\frac1a\log\frac{\lambda_0}{\lambda_1}$ is positive and is read from one step.

*Proof.* (1) A positive number has one real logarithm. (2) Let $T\psi=\lambda_0\psi$ with real
$\psi$. Then $\langle\lvert\psi\rvert,T\lvert\psi\rvert\rangle\ge\lambda_0\lVert\psi\rVert^2$, so
$\lvert\psi\rvert$ belongs to $\lambda_0$ too, and it is positive everywhere because $T$ makes it so.
The same holds for $\lvert\psi\rvert-\psi$ unless it vanishes. So $\psi$ has one sign, and two
orthogonal functions cannot both have one sign. $T$ is compact, so $\lambda_1\lt\lambda_0$. $\square$

* **Where the unit enters.** The kernel is strictly positive for every $h\gt0$, whatever the action.
  For $h\to0$ only the least action counts. If a symmetry exchanges two minima of the action, each
  becomes a vacuum of its own, and $\lambda_1/\lambda_0$ tends to one like $e^{-c/h}$.
* **Two kinds of gap.** At a single harmonic minimum $\lambda_1/\lambda_0=e^{-a\omega}$ at every
  $h$. The step gives the frequency $\omega$, and the unit makes an energy of it. For the pure
  gauge field the frequency itself is expected to come from the unit, as $\frac1ae^{-c/g^2h}$, which is
  smaller than every power of $h$. Without a unit [that field has no length of its
  own](unit-of-action-on-the-lattice.md) and waves of every small energy.
* **What one step cannot give.** The massless free field between fixed walls at the distance $L$ has
  $h\gt0$, a positive step with a strictly positive kernel, and the gap $\pi/L$. So these properties
  of one step give no gap for the infinite system.
* **What one box could give.** For the pure gauge field a [working
  derivation](https://github.com/arivero/ym-gap/blob/main/notes/box-purity.md) turns one number into a
  gap for the infinite system. In a single box of fixed physical length $T$ the two opposite time
  slices have to depend on each other little enough, by a measured deficit of at most $\frac1{20}$.
  Then every phase has a gap of at least $1/(5T)$. The deficit is not known at any physical size.
* **Real time.** A unitary step fixes each energy up to multiples of $h/\tau$. A gap can be read from
  one such step only if the whole range of energies lies below $h/\tau$. The next section shows that
  this never happens in an infinite system.

## 5. A real step of an infinite system

What happens at two distant places adds its energies, and so multiplies its phases. On a circle this
leaves no room for a gap.

**Theorem 4.** Let $U$ be the unitary step of an infinite system, and let $V_x$ be the shifts in
space, which commute with $U$. Let $\Omega$ be a vacuum with these properties.

1. $U\Omega=V_x\Omega=\Omega$, and $\langle\psi,V_x\varphi\rangle\to\langle\psi,\Omega\rangle\langle\Omega,\varphi\rangle$
   for $\lvert x\rvert\to\infty$.
2. The observables form a norm-closed algebra $\mathcal A$ that contains the adjoint of each element.
   $U\mathcal AU^{-1}=\mathcal A$ and $V_x\mathcal AV_x^{-1}=\mathcal A$, and the states $A\Omega$ with
   $A\in\mathcal A$ are dense.
3. Observables far apart commute: $\lVert[A,V_xBV_x^{-1}]\rVert\to0$ for all $A,B\in\mathcal A$.

Then the phases of $U$ (its spectrum) form a closed subgroup of the circle. Either every phase
occurs, or $U^N=1$ for some $N$.

*Proof.* Let $\lambda$ and $\mu$ be phases of $U$, with small closed arcs $I$ and $J$ around them. Take a
smooth function $f$ on the circle that vanishes outside $I$, with $f(\lambda)\ne0$ and the Fourier
coefficients $f_k$. For $A\in\mathcal A$ put $A_f=\sum_kf_kU^kAU^{-k}\in\mathcal A$. Then
$A_f\Omega=f(U)A\Omega$. Since $f(U)\ne0$ and the states $A\Omega$ are dense, $A_f\Omega\ne0$ for some $A$.
In the same way choose $g$ for $J$ and $B$ with $B_g\Omega\ne0$.

Let the smooth function $e$ vanish on the arc $IJ$ of all products. Then $e(U)A_fg(U)=0$. It is the sum of
$e_mf_kg_l\thinspace U^{m+k}AU^{l-k}$, and the coefficient of each $U^pAU^q$ is a Fourier coefficient of the
function $\sum e_mf_kg_l\thinspace a^{m+k}b^{l-k}=e(a)f(a/b)g(b)$, which vanishes for all phases $a,b$. So all phases in $\psi_x=A_fV_xB_g\Omega=A_fV_xg(U)B\Omega$ lie in $IJ$.

Write $B_x=V_xB_gV_x^{-1}$. Property 3 and then property 1 give
$\lVert\psi_x\rVert^2=\langle\Omega,B_x^\ast A_f^\ast A_fB_x\Omega\rangle\to\lVert A_f\Omega\rVert^2\lVert B_g\Omega\rVert^2\gt0$.
So every arc around $\lambda\mu$ contains phases of $U$, and $\lambda\mu$ is one of them.

The powers of a phase $\lambda$ come back to $1$ as closely as we like. So $\lambda^{n-1}$ comes as close to
$\lambda^{-1}$, which is therefore a phase of $U$ too. A closed subgroup of the circle is the circle or
consists of the $N$-th roots of one. In the second case $U^N$ has only the phase $1$. $\square$

**Corollary.** The phase of the vacuum is separated from the others by a gap only if $U^N=1$.

For fermions the commutators in property 3 become graded, and the proof is the same. The invariance of
$\mathcal A$ under $U$ is needed. The step that multiplies every state orthogonal to $\Omega$ by one phase
$e^{i\theta}$ has a gap and no period if $\theta/2\pi$ is irrational. It does not map observables of one
place to observables near it.

* **What is left of a mass.** The theorem concerns the spectrum of the step. With equal real steps a
  single particle can still have a smallest phase, and correlations in space can still fall
  exponentially. But several particles together reach the phase of the vacuum. No lowest energy
  protects it.
* **Continuous time.** Let $U(t)=e^{-iHt/\hbar}$ move the observables continuously in norm. The same
  proof shows that sums of energies are energies. On a line such a set can have a gap if no energy is
  negative. If $E\gt0$ and $-F\lt0$ both occur, whole numbers $n,m\ge1$ bring $nE-mF$ as close to zero as
  we like. Then $(n-1)E-mF$ comes close to $-E$, and the set is again a group.
* **Euclidean steps.** For a step with $0\lt T\le1$ and $T\Omega=\Omega$ the energy
  $-\frac\hbar\tau\log T$ is never negative, and $T^{it/\tau}$ is a motion in continuous real time. A
  lattice with steps in imaginary time therefore allows a gap.
* **Small roots.** Proposition 2 gives a root of $U$ that is close to rest. In an infinite system such
  a root mixes distant places. If it had the three properties, its phases would form a group inside
  an arc of less than $120^\circ$ on each side. Then the root and $U$ itself would be the identity.
* **Short steps.** In a lattice system with local forces a regular drive of frequency $\omega$ is absorbed
  at a rate of at most $Ce^{-\kappa\omega}$ ([1507.01474](https://arxiv.org/abs/1507.01474), eq. 3, read). So
  short steps can pass for continuous time during a very long but finite time.
* **For the premise.** Newton lets the number of his triangles grow without end. A world with a gap
  and a step without period needs this limit. The pushes of the sections before then belong to a part of the world under a
  regular drive, and the reason for amplitudes holds for such parts. For the whole the unit enters
  through the gap, because the classical gauge field has no length of its own.

## 6. Status

| Result | Novelty judgment |
|:--|:--|
| Theorem 1 | **Known in another form.** What commutes with an expansive map and moves every point by little is the identity ([Walters 1970](https://doi.org/10.1007/BF01695774), record only; proved again in [1605.06864](https://arxiv.org/abs/1605.06864), Lemma 3.1, read). Open dense sets of maps have no roots at all ([Palis and Yoccoz 1989](https://doi.org/10.24033/asens.1576), Theorem 3). Among polynomial maps of the plane, steps of the form $x'=x+y$, $y'=y+p(x')$ have no polynomial root ([Roberts and Baake](https://arxiv.org/abs/math/0206096), p. 17, read), and Hénon maps have roots of finitely many orders ([Buzzard and Fornæss](https://arxiv.org/abs/math/9506212), read). **No earlier source found** for roots that are small near one point of rest, or for the pendulum with pushes (arXiv, Crossref, OpenAlex, web). |
| Proposition 2 | **Standard** |
| Divisible steps as a reason for amplitudes | **Close to known arguments.** [Aaronson](https://www.scottaaronson.com/democritus/lec9.html) asks that what takes one second should also exist for half a second, and [2108.05715](https://arxiv.org/abs/2108.05715) asks for all roots. Both start from amplitudes and conclude that they are complex. [Hardy](https://arxiv.org/abs/quant-ph/0101012) (Axiom 5) excludes a finite classical system because it has no continuous paths, which positions and momenta have. No source was found that argues from the missing root of a given step. |
| The size of the unit, section 3 | **Known** in quantum chaos for leaky barriers. The estimate for $\tau$ combines it with the splitting of the curves and was not looked for. |
| Section 4 | **Known**, with short proofs |
| Theorem 4 | **Application of a known argument.** For gapped spin systems in continuous time the energies add by the same proof ([1412.2970](https://arxiv.org/abs/1412.2970), Proposition 5.3, read), which follows quantum field theory. For discrete time two consequences are known: the energy of one step cannot add over distant parts, because it is bounded ([1405.1548](https://arxiv.org/abs/1405.1548), p. 162, read), and the phases of a driven system fill the circle densely, argued by counting states ([2610.28336](https://arxiv.org/abs/2610.28336), p. 1, read). A [review](https://arxiv.org/abs/1904.13318) asks when a cellular automaton has a ground state (section on open problems, read). The same conclusion, a closed group, is known for the modular spectrum of a clustering state of an asymptotically abelian algebra ([Størmer 1972](https://doi.org/10.1007/BF01645629), abstract seen through a search). An ergodic automorphism has the whole circle as its spectrum, unless the algebra is commutative and of finite dimension ([Størmer 1974](https://doi.org/10.1016/0022-1236%2874%2990019-6), known from a review). This does not seem to cover a single pure vacuum. **No earlier source found** for the statement that the phases of a time step form a closed group, so that a gap makes the step periodic (about 30 searches). |
| An approximate energy for steps with a clock | **Known bounds on slow heating**, all read: Abanin, De Roeck and Huveneers ([2015](https://doi.org/10.1103/PhysRevLett.115.256803), and with Ho [2017](https://doi.org/10.1007/s00220-017-2930-x)), [Kuwahara, Mori and Saito](https://doi.org/10.1016/j.aop.2016.01.012), [Mori, Kuwahara and Saito](https://doi.org/10.1103/PhysRevLett.116.120401), [Else, Bauer and Nayak](https://doi.org/10.1103/PhysRevX.7.011026). None of them controls a whole state uniformly in the volume. |

Claude Fable 5.2 found Theorem 1 and wrote the first version. Claude Opus 5.6 checked the proofs by
hand, found Theorem 4, wrote this text and, in separate readings, searched the literature. Claude
Sonnet 5.6 redid the proofs, tightened the assumptions of Theorem 4 and corrected several side remarks. No person has reviewed the note.

**Open.**

1. Why should a force act by pushes at regular times? Single quanta that arrive at random do not
   suffice (section 1). A clock that belongs to the law of the whole world is excluded by Theorem 4
   if there is a gap and the step has no period. What remains is a regular drive of a part by the rest.
   If the pushes come at random, points conserve [no energy that holds a
   body](newton-polygon-cannot-be-halved.md#6-pushes-at-other-times).
2. Do the paths of the polygon for the inverse square cross in this way? It has two degrees of
   freedom and no point of rest. The premise itself is settled for it by a simpler path: [Newton's polygon
   cannot be halved](newton-polygon-cannot-be-halved.md), because its step exchanges the two sides of a rectangle.
3. What takes the place of the gap if time has steps? The phases of several particles add on the circle and
   fill it. A mass could then be defined by the decay of correlations with the distance.
3. Is the unique energy of a step a smooth function of position and momentum once $h$ exceeds the
   leak? The quoted work shows it for the spreading of waves. A theorem on the energy itself is
   missing.
