# Angular winding and the refinement of a relativistic Kepler orbit

For a particle in the attractive potential $-g/r$, special relativity
makes the line of apsides rotate. Consider a family of bound orbits and
follow the first Fourier harmonic of the angle that records this rotation.
Does the integer winding in the transition algebra prevent an arbitrarily
fine subdivision of the orbital actions?

**Answer for the action-angle model of [issue 26](https://github.com/arivero/navstokgap/issues/26).**
The full multiplication table with a rotation derivative has genuine
prime-dependent invariants. The part sampled by this harmonic has
coefficient one on every channel, even after taking any number of
independent copies. A second harmonic makes the prime two detectable
with just two controls. Its arithmetic contribution oscillates along
a nested sequence while both physical responses converge.

At fixed physical parameters the first-harmonic contrast $|C_d|$
converges to that of a classical ensemble. At short times the excess
of its square over the classical squared contrast is bounded above and
below by explicit positive multiples of the *square* of the trial unit
of action. Thus a prescribed positive excess would bound the unit from
below. The integer data allow the excess to tend to zero.

There are two different tests here. Sections 1–3 keep one mechanical
system fixed through every subdivision. Sections 4–5 ask how much can be
predicted from the tensor without the dynamics. For a generic Coulomb
coupling, even fixing the phase between the two extreme actions at one
clock time leaves a dense range of contrasts as the mass varies.

## 1. Which frequency does the first harmonic measure?

Take a particle of mass $m>0$ moving in a plane around a fixed source,
with Hamiltonian
$$
 \sqrt{m^2c^4+c^2(p_r^2+L^2/r^2)}-g/r,\qquad g>0.
$$
We omit recoil and radiation. Write $b=g/c$, choose positive angular
momentum $L>b$, and use the radial action
$J_r=(2\pi)^{-1}\oint p_r\,dr>0$. These conditions give a regular
noncircular bound torus. The
[radial integral](https://arivero.github.io/navstokgap/notes/action-unit-dimensional-selection.html#sommerfeld-energies-and-quantum-coulomb-thresholds-c130)
gives the energy as a function of $I=(J_r,L)$,
$$
 Q=J_r+\sqrt{L^2-b^2},\qquad H(I)=h(Q),\qquad
 h(Q)=\frac{mc^2 Q}{\sqrt{Q^2+b^2}} .                         \tag{1}
$$
In particular $\omega_\varphi/\omega_r=L/\sqrt{L^2-b^2}$ for
$\omega=\nabla_I H$. A radial period advances the azimuth by
$2\pi\omega_\varphi/\omega_r$. Subtracting a full turn gives
the apsidal advance. The angle $\psi=\theta_\varphi-\theta_r$ in
action-angle coordinates has precisely the corresponding mean rate.
Its conjugate action at fixed $J_r+L$ is $L$, as follows by writing
$J_r\,d\theta_r+L\,d\theta_\varphi=(J_r+L)d\theta_r+L\,d\psi$.

Take $k=(-1,1)$, $0<\Delta<J_r$, and put
$$
 E(s)=H(I+sk),\quad F(s)=E'(s)=(\omega_\varphi-\omega_r)(I+sk),
 \qquad 0\le s\le\Delta .
$$
Here $s,\Delta,b$ and the trial reduced action $a$ have units of
action. $F$ is an angular frequency. Writing $x=L+s$ and
$Q(s)=J_r-s+\sqrt{x^2-b^2}$ gives
$$
 \begin{aligned}
 Q'&=x/\sqrt{x^2-b^2}-1>0, &Q''&=-b^2/(x^2-b^2)^{3/2}<0,\\
 h'&=mc^2b^2/(Q^2+b^2)^{3/2}, &h''&=-3mc^2b^2 Q/(Q^2+b^2)^{5/2}.
 \end{aligned}
$$
Thus $F>0$ and $F'=h''(Q')^2+h'Q''<0$ throughout the interval. Use
$$
 \eta=\min(-F')>0,\quad M=\max(-F'),\quad D=F(0)-F(\Delta)>0. \tag{2}
$$
The strict inequalities matter. For the Newtonian Kepler energy at
fixed $J_r+L$ the same comparison gives $F=0$ identically.

**The first extra assumption.** Supply the mode energies by evaluating
(1) on an action lattice. This extends the
[radial angle model](https://arivero.github.io/navstokgap/notes/zero-branch-reachability.html#b.-theorem-4-central-forces-on-the-radial-cycle-hooke-against-kepler) (section 4b)
to two actions. It specifies an angular record and a state space.
No equality with a laboratory position record or a relativistic wave
spectrum is needed. The neighbouring-frequency principle is already
in [Bohr 1918, §3, (26), (30)–(31)](https://www.ub.edu/hcub/hfq/sites/default/files/Bohr_1918.pdf#page=33)
(passages). We use radians and reduced actions, so the frequency is
the energy difference divided by $a$, with no further $2\pi$.

Suppose $L/\Delta$ is integral and $J_r/\Delta\in\mathbb Z+\alpha$.
Choose $\alpha=0$ for integer cycles or $\alpha=1/2$ for the supplied
two-turning-point shift. For integer $d\ge1$ put
$$
 a_d=\Delta/d,\qquad s_j=j a_d,\qquad I_j=I+s_j k,\qquad 0\le j\le d.
$$
The same action labels remain admissible exactly when
$(d-1)\alpha\in\mathbb Z$. Indeed the radial label becomes
$d(J_r/\Delta)-j$ and the angular label becomes $d(L/\Delta)+j$.
This is the [odd-divisor rule](https://arivero.github.io/navstokgap/notes/rivero-1998-conjecture-central-forces.html#hooke-and-kepler-radial-actions-and-maslov-phases)
for the half shift. Either convention permits an infinite nested
sequence, for example $d=3^q$.

On these $d+1$ orthonormal modes take
$$
 U_d(t)e_j=e^{-it E(s_j)/a_d}e_j,\qquad
 S_d e_j=e_{j+1}\ (j<d),\qquad S_d e_d=0.
$$
$S_d$ compresses multiplication by $e^{i\psi}$ to the chosen interval.
Start with equal weight on the $d$ allowed starting modes. The correlation
of the first harmonic with itself at time $t$ is
$$
 \begin{aligned}
 C_d(t)&=\frac1d\operatorname{Tr}(S_d^*U_d(t)^*S_dU_d(t))
       =\frac1d\sum_{j=0}^{d-1} e^{it f_{d,j}},\\
 f_{d,j}&=\frac{E(s_{j+1})-E(s_j)}{a_d}
       =\frac1{a_d}\int_{s_j}^{s_{j+1}} F(s)\,ds .
 \end{aligned}                                                 \tag{3}
$$
The omitted final mode contributes zero. The *cell average* in (3)
explains why the error below is quadratic in the spacing.

## 2. A sharp comparison at one fixed clock time

Let $X$ be uniform on $[0,\Delta]$, set $Y=F(X)$, and let $Y_d$ be
its conditional mean given the cell containing $X$. Write $a_\infty=0$,
$Y_\infty=Y$. The classical ensemble with uniform initial angle and
$\dot\psi=F(X)$ gives
$$
 C_\infty(t)=\frac1\Delta\int_0^\Delta e^{itF(s)}\,ds .
$$

**Theorem 1.** If $e$ is a multiple of $d$ or $e=\infty$, then at every
real $t$,
$$
 |C_d(t)-C_e(t)|\le \frac{t^2 M^2}{24}(a_d^2-a_e^2).            \tag{4}
$$
For $0<|t|D<\pi/2$ one also has
$$
 \frac{t^2\eta^2\cos(|t|D)}{12}(a_d^2-a_e^2)
 \le |C_d(t)|^2-|C_e(t)|^2
 \le \frac{t^2 M^2}{12}(a_d^2-a_e^2).                         \tag{5}
$$
In particular every proper nested subdivision strictly reduces this
contrast. The limiting contrast is less than one for every
$t\ne0$, since the phase varies continuously over a nontrivial arc.

*Proof.* The coarse cell average of $Y_e$ is $Y_d$. Within a coarse
cell the centres of two fine cells a distance $u$ apart have mean
frequencies differing by between $\eta u$ and $Mu$, by translation
of the integral in (3). For $e=\infty$ the same inequalities hold at
points. The conditional variance of the fine centres is
$(a_d^2-a_e^2)/12$, by subtracting the within-cell variance $a_e^2/12$
from $a_d^2/12$. Using half the mean squared difference of independent
draws within each coarse cell gives
$$
 \frac{\eta^2}{12}(a_d^2-a_e^2)
 \le V_{d,e}:=\mathbb E (Y_e-Y_d)^2
 \le \frac{M^2}{12}(a_d^2-a_e^2).                              \tag{6}
$$
Expand $e^{itY_e}$ about $Y_d$. The linear term averages to zero and
the second derivative has modulus $t^2$. This gives (4).

Take an independent copy denoted by a prime. Then
$|C_e|^2=\mathbb E\cos(t(Y_e-Y_e'))$. Conditional on both coarse cells
the argument before multiplication by $t$ has mean $Y_d-Y_d'$.
Its mean squared deviation averaged over the cells is $2V_{d,e}$.
Throughout $[-D,D]$ the negative second derivative of $\cos(tu)$
lies between $t^2\cos(|t|D)$ and $t^2$. Taylor's formula therefore
bounds the contrast difference between $t^2\cos(|t|D)V_{d,e}$ and
$t^2 V_{d,e}$. This proves (5). $\square$

The leading coefficient for one fixed system is explicit. Uniformly
on bounded time intervals,
$$
 C_d-C_\infty=
 \frac{t^2 a_d^2}{24\Delta}\int_0^\Delta
         e^{itF(s)} F'(s)^2\,ds+O(a_d^4).                     \tag{7}
$$
Indeed, on a cell of midpoint $u$ the centred second moment of $F$
is $F'(u)^2a_d^2/12+O(a_d^4)$. The centred third moment is $O(a_d^4)$
because the cubic in $s-u$ integrates to zero, and the fourth absolute
moment is $O(a_d^4)$. Expanding the exponential through degree three,
using $Y_d=F(u)+O(a_d^2)$ there and applying midpoint quadrature proves
(7). All derivatives used are bounded by regularity in (1). The coefficient
$1/24$ in (4) cannot be improved for general Lipschitz frequencies.
For an affine $F$ of slope $-M$ the ratio to that bound tends to one
as $t\to0$. Equation (5) proves the sharp order for the actual Coulomb
family.

**A conditional positive scale.** If a law of preparation and dynamics
requires $|C_d|^2-|C_\infty|^2\ge\delta>0$ at a fixed time with
$0<|t|D<\pi/2$ and on the same interval for every admitted trial, then
$$
                 a_d\ge\frac{\sqrt{12\delta}}{|t|M}.            \tag{8}
$$
This uses the upper bound in (5). Strict positivity of the excess for
each finite $d$ supplies no uniform $\delta$. The calibrated frequency
spread and the stipulated preparation enter (8) essentially.

## 3. What can be preserved through refinement?

For $e=rd$ let $V e_j=e_{rj}$ embed old modes into new ones.
Then $S_e^r V=VS_d$ and $U_e(t)V=VU_d(rt)$. The energies of the
old modes agree exactly. Their phases at one fixed elapsed time are
raised to the $r$th power. In particular with $\Omega_{a,k}(I)=
[H(I+ak)-H(I)]/a$,
$$
 \Omega_{a_d,dk}(I)=d\,\Omega_{\Delta,k}(I),\qquad
 \prod_{j=0}^{d-1}e^{it f_{d,j}}=
 \left(e^{it(E(\Delta)-E(0))/\Delta}\right)^d .                \tag{9}
$$
The limit in (3) keeps $k$ fixed. The displacement in (9) keeps both
endpoints fixed. Write $z=e^{it(E(\Delta)-E(0))/\Delta}$.

* If the original endpoint phase must agree at the same instant, the
  condition is $z^{d-1}=1$. A root of unity of order $q$ permits all
  $d\equiv1\bmod q$ consistent with the cycle shift, including powers
  of $1+2q$. A nontorsion phase allows only $d=1$. Equality for a time
  interval would force $E(\Delta)=E(0)$ for $d>1$, excluded by (2).
  This is a genuine obstruction for that stronger comparison. The
  endpoint transition now has angular harmonic $d$.
* Exact equality of the first-harmonic contrast at a short nonzero
  time already fails for two properly nested grids by (5). Under
  convergence at fixed resolution the same family has a classical
  limit. The choice of what must agree changes the conclusion.
* Any partition of *time* composes exactly on each grid, since the
  $U_d$ form a unitary group. Comparing $t$ with $t/r$ on different
  action lattices changes the clock reading. No rule ties a time step
  to $a_d$ or to the dimensionless deformation $a_d/S_0$ for an
  action reference $S_0$. See the [two scales in the tangent groupoid](https://arivero.github.io/navstokgap/notes/groupoid-quantum-newton-states.html#regulators-and-a-normalized-blocking-test).

**One positive classical model for many records.** The same uniform
$X$ and independent uniform $\psi_0$ give the simultaneous limits for
all fixed finite products of shifts, their adjoints at bounded times
and continuous diagonal observables of $s$. In a product replace a
time-evolved shift by $e^{i(\psi_0+tF(X))}$, its adjoint by the conjugate
and a diagonal function by its value at $X$. The expectation of this
classical product is the limit of the quantum expectation with the
preparation in (3).

To see this, an unequal number of forward and backward steps gives
zero diagonal and zero angular average. Otherwise a product of length
$N$ loses at most $2N$ starting indices to the boundary. All other
paths visit points within $Na_d$ of their starting value $s_j$.
Each signed phase differs from the corresponding signed $tF(s_j)$
in its exponent by at most $|t|M(N+1)a_d$. Uniform continuity controls
the diagonal factors. The remaining average is a Riemann sum. This
also treats any fixed finite angular bandwidth by linearity. Products
of increasing length, individual endpoint coherences and arbitrary
new preparations lie outside this argument.

This distinction has a counterpart in the
[spin example](https://arivero.github.io/navstokgap/notes/lipschitz-certificate-quantum-lift.html)
after (25). Incommensurate exact periods can exclude a common action
even when all specified fixed-degree moments converge. Here the exact
phase test is (9). The separate
[torus calculation](https://github.com/arivero/chatpublic/blob/main/discussions/2026-12-14-connes-tensor-geometry/torus-refinement.md)
and [time subdivision question](https://github.com/arivero/newtonlean/issues/14)
concern which characters and which clocks are compared. For a direct
comparison of the arithmetic preserved by changing the torus angle,
see the [rotation-algebra calculation](https://github.com/arivero/chatpublic/issues/37#issuecomment-8195285703).

## 4. Where the prime factors occur

Use matrix units $E_{ij}=|e_i\rangle\langle e_j|$ on the modes.
Their multiplication is the finite version of pair-groupoid
[kernel composition](https://arxiv.org/pdf/dg-ga/9710026#page=6)
(Rivero 1997, (21)–(22), passage). Write $\mathcal L e_j=(L+s_j)e_j$.
Conjugation by $e^{i\theta\mathcal L/a_d}$ multiplies $E_{ij}$ by
$e^{i(i-j)\theta}$. Differentiating this rotation of the first input
at zero and dividing by the imaginary unit gives
$$
 T_d(A,B)=\frac{[\mathcal L,A]}{a_d}B,\qquad
 T_d(E_{ij},E_{k\ell})=(i-j)\delta_{jk}E_{i\ell}.               \tag{10}
$$
The integral structure is the free lattice on these matrix units in
each factor, using duals for inputs. Rephasing $e_j$ multiplies the
unit $E_{ij}$ by the corresponding phase difference. The factors
cancel at the matched index in (10), leaving the output transformation.
Consequently the integer table, the trace and the correlation are
unchanged under consistent rephasing. This does not assign rational
coordinates to the dynamical phases.

On the inherited corner $A\mapsto VAV^*$, $T_e$ restricts to
$rT_d$. In physical action units $a_eT_e$ restricts to $a_dT_d$.
For the whole table, an adjacent pair already gives a coefficient one.
On the endpoint corner alone the common integer factor is $d$.

**Two sites.** Place the first input at $(0,0)$ and the second input
and output together at $(1,0)$. This choice tests winding on the first
input and permits changes of basis on the two grouped legs together.
These sites have unit separation in the auxiliary geometry. They carry
no length or time calibration. The flattening has one nonzero row
for each $i\ne j$. Each row has $d+1$ entries equal to $i-j$, in
columns indexed by $(E_{j\ell},E_{i\ell})$. Different rows have
disjoint supports. Subtracting one such column from the others in its
row block leaves a diagonal with entries $i-j$ and zero padding, by
invertible integer operations. Thus with $N=d+1$,
$$
 R=N(N-1),\qquad R_p=N^2-\sum_{v\bmod p}n_v^2,                 \tag{11}
$$
where $R$ and $R_p$ are ranks over $\mathbb Q$ and $\mathbb F_p$,
and $n_v$ counts indices of residue $v$. The higher valuations are
those of $r=1,\ldots,d$, each repeated $2(N-r)$ times. This diagonal
description suffices without sorting the invariant factors.

Use [Eto v1, Definition 5.12 and Lemma 5.14](https://arxiv.org/pdf/2612.39031v1#page=31)
and [the two-site comparison](https://arxiv.org/pdf/2612.39031v1#page=28)
(passages). In the normalization $|p|_p=p^{-1}$ and at price
$\lambda>0$, the scalar value is $\lambda\log |r|_p$ at $p$ and zero
for the trivial valuation. At two sites distance one the direct-sum
rule takes the logarithm of the sum of exponentials. Since the maps
above and their inverses are integral, the geometric and local values
are forced to be
$$
 G_d=\log R,\qquad
 P_{p,d}=\log\left(\sum_{r=1}^d 2(N-r)|r|_p^\lambda\right).      \tag{12}
$$
For example $d=3$ gives $R=12$ and
$P_{3,3}=\log(10+2\cdot 3^{-\lambda})$. The defect sees the prime
three despite the primitive coefficient table. On the endpoint
corner alone the defect is exactly $\lambda v_p(d)\log p$.

For this placement the entire product bound follows by concavity
of the logarithm in (12), then integer factorization,
$$
 0\le \sum_p(G_d-P_{p,d})
 \le \frac{\lambda}{R}\sum_{r=1}^d 2(N-r)\log r
 \le \lambda\log d .                                           \tag{13}
$$
Indeed the middle expression sums the mean of
$-\lambda\log |r|_p$ over the primes. Only primes $p\le d$ enter.
Every term in (13) scales by $n$ on the $n$th tensor power, since
each diagonal entry becomes a product of $n$ entries. No general
existence theorem for arithmetic functionals is needed for this
calculation.

**Which real size?** The Euclidean norm of the coefficient array
squared is $N\sum_{i,j}(i-j)^2=N^3(N^2-1)/6$. The bilinear operator
norm with Hilbert–Schmidt norms on both inputs and the output is $d$.
Indeed entrywise multiplication by $i-j$ costs at most $d$ and
$\|AB\|_{\rm HS}\le\|A\|_{\rm HS}\|B\|_{\rm HS}$. The pair
$E_{d0},E_{00}$ attains equality. For $n$ copies the same proof
on multi-indices gives exactly $d^n$ even for general inputs on the
tensor product. Thus (13) here even fits within the logarithm of this
operator norm times $\lambda$. The normalized operator $T_d/d$
has norm one. Dividing by $d$ shifts each local value by
$\lambda v_p(d)\log p$ and leaves the trivial-valuation value intact.
Counting the prime factors before division against the real size after
division would give a spurious obstruction.

**The observable uses a smaller tensor.** Restrict the first input
to $E_{j+1,j}$, the second to $E_{j,j+1}$ and the output to
$E_{j+1,j+1}$, with $0\le j<d$. The resulting table is
$$
 (u,v)\longmapsto (u_j v_j)_{j=0}^{d-1},\qquad
 C_d(t)=\frac1d\operatorname{Tr}
       T_d(U_d^*S_dU_d,S_d^*).                                 \tag{14}
$$
This is the direct sum of $d$ unit scalars over the integers. With
the two sites above, or with all three legs at distinct sites, its
geometric and local values are equal by the same direct-sum rule.
Every power has $d^n$ such channels and zero defect. The remaining
factor $1/d$ normalizes the trace and is scalar. The phases in (14)
are supplied by $H$ and $t$. Independent copies give $C_d(t)^n$
on the product preparation. Successive shifts of one system have a
shared intermediate index and telescope as in (9).

With three distinct sites the joint column operations used for (12)
need no longer be allowed. The
[three-site winding calculation](https://github.com/arivero/chatpublic/blob/main/discussions/2026-12-14-connes-tensor-geometry/winding-and-restriction.md)
examines the prime two on an equilateral triangle before restriction.
Equation (14) applies on that triangle as well. Only unit gaps remain
in the autocorrelation.

Closing the chain by adding $E_{0d}$ to $S_d$ introduces a winding
$-d$ in (10) and an extra transition between the most widely
separated actions. Its dynamical phase is the inverse of the product
in (9). A product of the actual energy-difference phases around a
closed chain is always one. An independently prescribed extra
phase on the closing edge would change the model.

### Two calibrated harmonics retain a prime contribution

One can keep arithmetic information without resolving any individual
transition. Supply the two unit angular harmonics $e^{i\psi},e^{2i\psi}$
and their reverses as controls. Their compressions are $S_d,S_d^2$
and the adjoints. Use the same preparation as in (3) and the same
trace normalization $1/d$ on both channels. In particular starting
states that cannot make the second step count with zero response.
For $u,v=1,2$ the two-input response is
$$
 \begin{aligned}
 B_d(t)_{uv}
 &=d^{-1}\operatorname{Tr}T_d(U_d^*S_d^u U_d,(S_d^*)^v)\\
 &=\frac{\delta_{uv}u}{d}\sum_{j=0}^{d-u}
      e^{it(E(s_{j+u})-E(s_j))/a_d}.
 \end{aligned}                                                 \tag{15}
$$
Indeed only equal displacements have a trace, and the commutator
multiplies the forward displacement by $u$. By cyclicity the initial
mode in each contributing term is among the first $d$.

At $t=0$ the two control bases give
$B_d(0)=\operatorname{diag}(1,2(d-1)/d)$. Put the inputs a unit
distance apart. For odd $d\ge3$ the denominator is a unit at the
prime two. The same rule as (12) gives the defect per independent copy
$$
 G-P_2=\log\frac{2}{1+2^{-\lambda(1+v_2(d-1))}} .               \tag{16}
$$
This distinguishes the *relative* entry even after removing a common
scalar. On the nested tower $d=3^q$, odd $q$ give $v_2(d-1)=1$.
For $q=2^n$ the valuation tends to infinity by successive factoring
of differences of squares. Hence (16) has two different subsequential
limits. Yet section 3 gives, uniformly on every bounded time interval,
$$
 B_d(t)\longrightarrow
       \operatorname{diag}\big(C_\infty(t),2 C_\infty(2t)\big).
$$
Thus the prime contribution has no continuous extension to this limit
of real-time records.

The calibration is essential. Renormalizing the second response per
allowed start multiplies it by $d/(d-1)$, tending to one over the
reals. This changes its zero-time value to $2$ and removes the varying
valuation in (16). With the original convention the exact second
entry already recovers $a_d=\Delta(1-B_d(0)_{22}/2)$ through the
one missing start. The action can be identified in that model while
arbitrarily small actions remain admissible.

## 5. The range of contrasts at a prescribed endpoint phase

A functional of the full tensor could conceivably constrain the
correlation indirectly through special relations among the Coulomb
phases. We can test that possibility within (1).

**Theorem 2.** Fix admissible $I,\Delta$ as in section 1 and $c>0$.
Outside a countable exceptional set of $b\in(0,L)$ the following
holds for every admissible $d\ge2$ and every fixed $t\ne0$. Let the
positive mass vary, keeping $b$ fixed and prescribing any coarse
endpoint phase $z$ in (9). The closure of the adjacent phase vectors
is exactly
$$
 \left\{(w_0,\ldots,w_{d-1})\in(S^1)^d:
                   \prod_j w_j=z^d\right\}.                    \tag{17}
$$
In particular the closure of $|C_d(t)|$ is $[0,1]$ even with $z$
prescribed. This holds separately at each $d$. It does not involve
changing the mass during one orbit or one refinement sequence.

*Proof.* Write $u_j(b)=E(s_j)/m$. These functions are linearly
independent over real constant coefficients as functions on $(0,L)$.
Indeed $u_j$ is real analytic up to its first positive square-root
threshold $b_j=L+s_j$. With $A_j=J_r-s_j>0$, substitution in (1)
gives near $b_j$ from below
$$
 u_j(b)=\frac{c^2 A_j}{\sqrt{A_j^2+b_j^2}}
 +\frac{c^2 b_j^2}{(A_j^2+b_j^2)^{3/2}}\sqrt{b_j^2-b^2}
 +O(b_j^2-b^2).
$$
The coefficient of the square root is nonzero. In a proposed
relation take the smallest index with nonzero coefficient. The
identity extends along the positive real axis up to its threshold.
All terms of larger index are analytic there and cannot cancel
this square root. This proves independence. Hence any nonzero
integer combination of successive differences is a nonzero analytic
function, since the finite difference rows are independent. Its zero
set in $(0,L)$ is countable. Taking the union over combinations and
all grids still excludes only countably many couplings.

Fix a remaining coupling and write
$\beta_j=t(u_{j+1}-u_j)/a_d$, $B=\sum_j\beta_j\ne0$. Choose $m_0>0$
giving the prescribed $z$ and take
$$
 m_n=m_0+\frac{2\pi d}{|B|}n,\qquad n=0,1,\ldots .
$$
The units are correct since $B$ has units of inverse mass.
The coarse phase $e^{im_nB/d}$ stays fixed. On the adjacent phases
$w_j=e^{im_n\beta_j}$ a character with integer exponents $q_j$ has
successive ratio $\exp(2\pi i d\sum q_j\beta_j/|B|)$. This equals
one only if $d\sum q_j\beta_j$ is an integer multiple of $B$.
Rational independence forces all $q_j$ equal. These are precisely
the characters constant on (17). All other characters average to
zero by the finite geometric sum. Trigonometric polynomial
approximation therefore gives the uniform probability measure on
(17) as the weak limit of the empirical measures, proving density.

The set (17) is connected by freely choosing the first $d-1$ phases.
Taking all phases equal to $z$ gives modulus one. Taking the $d$th
roots of unity and multiplying them by a common phase to match the
product gives zero. Continuity proves the assertion. $\square$

The result excludes any strict upper bound below one or positive
lower bound on the modulus based only on the integer table, any
placement fixed independently of the dynamics, its prime data,
$d,t,I,\Delta,b,c$ and the single phase $z$, uniformly over the
admitted masses. Replacing the tensor by all its powers adds no
information about this missing variable. A constraint on mass, an
unwrapped endpoint frequency or a second clock reading would give
different data. For example $B/d$ is known once $b,c,I,\Delta,t$
are fixed, so an unwrapped endpoint phase determines $m$.

For a **fixed** mass the second derivative bounds (2) are available
and there is no such density assertion. Conversely, across fixed
systems even the limiting contrasts can approach either extreme.
As $m\downarrow0$, $F$ tends uniformly to zero. As $m\to\infty$,
write $F=mF_1$ with $F_1'$ bounded away from zero. Integration by
parts in the classical integral gives $C_\infty(t)=O(1/(|t|m))$.
These are comparisons of regular positive-mass systems, with
constants in (4)–(7) depending on the system.

## Consequence for STATE

For this regular interval of relativistic Coulomb actions, winding and
the specified multiplication law admit arbitrarily fine action grids
and a common classical limit of bounded-time, fixed-harmonic moments.
Even the varying prime contribution in (16) survives alongside this
limit when both angular harmonics have fixed amplitudes.
Exact preservation of an inherited transition at a fixed clock time
can fail by (9). The first harmonic has a sharper test independent of
that choice of endpoint identification. A uniform positive excess of
squared contrast would imply (8). Establishing such an excess from a
law of preparation independent of the trial unit remains open.
The argument supplies neither a universal action nor a derivation of
the angular state space from Newtonian motion.
