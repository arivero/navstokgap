# Time subdivision at a critical attraction

A free resolvent and one evaluation of the static attraction per cell
suffice for a real-time wave limit on every positive time grid. This
holds even when the kinetic and potential energies can both diverge
on a state of finite combined energy. The source core and time mesh
can shrink at unrelated rates. We prove strong convergence in the
combined energy norm on prepared finite-energy states, uniformly on
bounded time intervals. The same step covers Euclidean time. A direct
exponential insertion of the attractive potential can instead blow up
under joint refinement.

Two finite facts make the limit possible. At least half the kinetic
term must be taken implicitly for a uniform free-mode stability theorem
in this family. The squared error in the integrated weak equation is
at most linear in the mesh, with a sharp coefficient. The
[rational proofs in NewtonLean](https://github.com/arivero/newtonlean/blob/dc8832e2c089e94c2641925752d3524f0cbc3434/ModernLib/Diagnostic/WaveSlice.lean)
include both statements for real time. The continuum statements below
are written proofs.

## Two compositions and a singular force

[Rivero 1998](../docs/Rivero_FeynmanFormula_1998.md) (full-read,
(5)–(10)) asks how a time mesh and an action regulator can be controlled
together. [Revisiting the Tangent Groupoid](https://a.rivero.nom.es/research/ode.pdf)
(passage, 8 August 2002, pp. 1–4 and 11–12) compares composition at
a fixed resolution with addition of elapsed times. The final discussion
leaves the physical reference scale to measurement. We give one
construction in which chart changes cancel exactly, elapsed times add
in the limit, and a stability test constrains the action independently
of both operations.

Use the [screened wave model](screened-wave-action.md). In three
dimensions let $D=-i\nabla$, $r=|x|$, $m_i>0$, $N=1$ or $2$,
$M=\sum_i m_i$, $a$ a reduced action and $c$ the speed of light.
With $P$ a probability law on nonnegative inverse ranges, put

$$
 \begin{aligned}
 T_a &=\sum_i\left(\sqrt{a^2c^2 |D|^2+m_i^2c^4}-m_i c^2\right),\\
 V(r)&=\frac{\kappa}{r}\int e^{-\mu r}\,dP(\mu),\qquad \kappa>0,\\
 G_a&=T_a+C,\qquad H_a=G_a-V,\qquad C>Mc^2 .
 \end{aligned} \tag{1}
$$

The energy shift is fixed in physical units. Undo it in the final
propagator by the scalar $e^{zCt/a}$. Use $z=i$ in real time
and $z=1$ in Euclidean time.

Write $t_a$ for the form of $G_a$ and
$q_a$ for the Friedrichs form of $H_a$ from the common smooth core
$\mathcal D=C_c^\infty(\mathbb R^3\setminus\{0\})$. We take
$a\ge a_0=\pi\kappa/(2Nc)$. By the
[point-source estimate](screened-wave-action.md#the-point-source-stability-scale),

$$
 (C-Mc^2)\|f\|^2\le q_a[f]\le t_a[f]
 \qquad(f\in H^{1/2}).
 \tag{2}
$$

The kinetic form domain is $H^{1/2}$. Its elements belong to the
completed energy space $\mathcal Q_a=D(q_a)$. At the endpoint we never
assume the reverse inclusion. In particular evaluating $G_a u$ and
$V u$ separately on a general limiting state would beg the domain
question.

### A failure under refinement

For a capped potential $V_\epsilon=\min(V,\kappa/\epsilon)$ consider

$$
 B_{s,\epsilon}=e^{-sG_a/2}e^{sV_\epsilon}e^{-sG_a/2},
 \qquad s=\tau/a .
$$

Choose a normalized smooth compactly supported $f$ positive near zero.
Then $e^{-sG_a/2}f$ tends uniformly to $f$ by Fourier domination. For
small $\epsilon$, $V_\epsilon=\kappa/\epsilon$ on $r<\epsilon/2$.
Hence $\langle f,B_{s,\epsilon} f\rangle\ge b\epsilon^3 e^{s\kappa/\epsilon}$
for some fixed $b>0$. Along
$\epsilon=\ell_0(s/s_0)^2$ for fixed reference units $\ell_0,s_0>0$ this
diverges. Even the product at a fixed positive duration fails on equal
grids. For $s=t/(na)$, the spectral Jensen inequality bounds
$\langle f,B_{s,\epsilon}^n f\rangle$ below by the $n$th power of
the one-cell expectation. This tests that particular exponential
rule. It is consistent with convergence at a fixed bounded potential.

## One static insertion

Suppress subscripts temporarily. Let $G$ have positive closed form
$t$, and let $q$ be a closed positive form with
$D(t)\subset D(q)$, $q\le t$ there and $q\ge bI$ for $b>0$.
The inner product and forms are linear in the second entry.
For the starting state $u\in D(q)$, physical duration $\tau>0$,
$s=\tau/a$ and $1/2\le\theta\le1$, solve for $d\in D(t)$ by

$$
 \langle v,d\rangle+zs\theta\,t(v,d)=-zs\,q(v,u)
       \qquad(v\in D(t)),\qquad u'=u+d .
 \tag{3}
$$

The right side is bounded in the form norm of $t$. In that norm the
left side has operator $G^{-1}+zs\theta I$, invertible with inverse
norm at most $1/(s\theta)$ for $z=i,1$. This proves existence and
uniqueness. For regular data the rule reads

$$
 (I+zs\theta G)u'=(I-zs(1-\theta)G+zsV)u .
 \tag{4}
$$

Here $q=t-V$ and $V$ is the attractive magnitude. Only a free
resolvent is inverted. For rough data (3) defines the same update
without imposing separate finite energies on $u$.

### Real time

Let $J$ be multiplication by $i$ and use real parts for the following
quadratic expansions. Tests $d,Jd$ give
$\operatorname{Re}q(d,u)=-\theta t[d]$ and
$s\operatorname{Re}q(Jd,u)=\|d\|^2$. Consequently

$$
 \begin{aligned}
 q[u']+(2\theta-1)t[d]+(t-q)[d]&=q[u],\\
 2\theta\|d\|^2+s\,q[u+\theta d-\theta Jd]
      +2s\theta^2(t-q)[d]&=s\,q[u].
 \end{aligned} \tag{5}
$$

These identities use $t$ only on increments. In particular
$2\theta\|d\|^2\le s q[u]$. The threshold $1/2$ is sharp. On a
free eigenmode of energy $E$ the squared amplification is

$$
 \frac{1+(1-\theta)^2s^2E^2}{1+\theta^2s^2E^2}.
$$

For a fixed $0\le\theta<1/2$ and an unbounded free spectrum as in (1)
the equal-step product norms at fixed duration are unbounded. For
any fixed $n$ the essential supremum sees $sE$ arbitrarily large.
The uniform boundedness principle precludes strong convergence for
all initial energy vectors.

### Euclidean time

Testing (3) with $d$ for $z=1$ gives

$$
 q[u']+2\|d\|^2/s+(2\theta-1)t[d]+(t-q)[d]=q[u].
 \tag{6}
$$

At $\theta=1$, the update $(I+sG)^{-1}(I+sV)$ also preserves
nonnegativity for bounded $V\ge0$. This follows from Gaussian
subordination of the free semigroup and its Laplace integral for the
resolvent. For the singular interaction the property passes to the
limit on nonnegative kinetic-form data by the bounded-core
approximation. At fixed $s$ the right sides converge in the dual
kinetic norm by Cauchy–Schwarz for $V-V_\epsilon$ and dominated
convergence. The positive heat limit does not give a path probability
for real time.

### What can be tested at the last vertex

On a row of cells write $s_j=\tau_j/a$, $S=\sum s_j$, $h=\max s_j$.
For $z=i$ or $1$, $v\in D(G)$ and $q[u_0]\le E_0$,

$$
 \left|\langle v,u_{\rm end}-u_0\rangle+
       z\sum_j s_j q(v,u_{j-1})\right|
 \le S\|Gv\|\sqrt{h E_0/2}.
 \tag{7}
$$

Indeed (5) or (6) gives
$\theta_j^2\|d_j\|^2\le s_j E_0/2$.
Sum (3) and use $|t(v,d_j)|\le\|Gv\|\|d_j\|$.
Every prefix or subinterval obeys the corresponding estimate.
The real pairing with $Jd$ in the
[Lean note](https://github.com/arivero/newtonlean/blob/dc8832e2c089e94c2641925752d3524f0cbc3434/research/action-arguments/261212gptcodexv1Arg014.md)
is one quadrature of this identity. A unit-frequency real-time mode
with $s=\theta=1$ attains the bound. Crucially, a bound on $Gu_j$
was never used.

## Simultaneous removal of the time and source cutoffs

Use any sequence of partitions of $[0,T]$ with maximum physical
duration tending to zero. On row $n$ take one $a_n\ge a_0$ with
$a_n\to a\ge a_0$, and one measurable $0\le V_n\le V$ with
$V_n\to V$ almost everywhere. These include the uncut choice $V_n=V$.
The row operators and forms are
$G_n=T_{a_n}+C$, $t_n$ and $q_n=t_n-V_n$ on the smooth core,
with Friedrichs completion for $q_n$. The $\theta_j$ may vary
arbitrarily in $[1/2,1]$ within each row. Neither the data $V_n,a_n$
nor the energy zero are changed from one cell to the next on a row.

**Theorem.** Suppose $u_{0,n}\to u_0$ in $L^2$, $u_0\in\mathcal Q_a$,
$u_{0,n}\in D(q_n)$ and
$q_n[u_{0,n}]\to q_a[u_0]$. For real or Euclidean time (3) gives

$$
 \max_{j}\big\|u_{j,n}-e^{-zt_{j,n}H_a/a}u_0\big\|_{\mathcal Q_a}
 \longrightarrow0.
 \tag{8}
$$

Here $\|u\|_{\mathcal Q_a}^2=q_a[u]$ and $t_{j,n}$ in an exponent
is elapsed physical time. Fixed kinetic-form inputs qualify.
Every limiting finite-energy vector admits such preparations, even
if it has infinite free energy. There is no relative rate condition
between the mesh, $a_n-a$ and the core size. The side $a_n\ge a_0$
is part of the hypothesis.

### Comparing the energy spaces

Write $q=q_a$ and $t=t_a$. On $\mathcal D$ put
$D_n=t_n-t$ and $B_n=V-V_n$. If $a=a_0$ then $D_n\ge0$. If
$a>a_0$, the bound $q\ge(1-a_0/a)t$ holds since
$V\le Na_0 c |D|$ and $G_a\ge Nac|D|$.
The multiplier derivative in action is bounded by $Nc|p|$, so
$|D_n[f]|\le(|a_n-a|/a)t[f]$. In either case

$$
 q_n=q+D_n+B_n\ \ge\ (1-o(1))q .
 \tag{9}
$$

The inequality extends by completion and embeds $D(q_n)$ in
$\mathcal Q_a$ for large $n$. At the endpoint the two additional
nonnegative forms are bounded above by $q_n$ and extend separately
on this space by density. Above the endpoint the signed difference
$D_n$ has relative form bound $o(1)$ against $q$, and
$B_n\le q_n$ for large $n$ since $t_n\ge V$.
Thus for every fixed $v\in\mathcal D$ and any $q_n$-bounded vectors
$w_n$,

$$
 q_n(v,w_n)-q(v,w_n)\longrightarrow0,
 \qquad \sup_n\|G_n v\|<\infty .
 \tag{10}
$$

For the nonnegative differences use Cauchy–Schwarz and convergence
on $v$, and for a signed multiplier use its absolute value.
These estimates are uniform on the bounded balls in question.
Dominated convergence gives $q_n[v]\to q[v]$ for fixed
$v\in H^{1/2}$. To prepare an arbitrary limiting vector, approximate
it by a sequence in $\mathcal D$ in the $q$ norm, passing to the next
approximant only once its row energy is close to its limiting energy.

### Identifying the evolution

Linearly interpolate the computed vertices. By (5), (6) and (9)
the curves are bounded in $\mathcal Q_a$. On $\mathcal D$ the
scalar pairings with the curves have uniformly bounded slopes
by (3), (10) and the jump bounds. A diagonal subsequence on a
countable dense set gives uniform convergence of scalar pairings
on $[0,T]$, first for those tests and then for all $L^2$ tests.
These tests are dense in the energy dual, since the embedding
$\mathcal Q_a\hookrightarrow L^2$ is continuous and injective.
Hence this is uniform weak convergence in $\mathcal Q_a$ to a
weakly continuous $u$. The left and right step functions have the
same limit, since their $L^2$ jumps tend uniformly to zero.

Now (7) and (10) give, with physical time denoted by $b$,

$$
 \langle v,u(b)-u_0\rangle=
 -\frac z a\int_0^b q(v,u(s))\,ds .
 \tag{11}
$$

This holds first on $\mathcal D$, then for all $v\in\mathcal Q_a$
by form density. On every bounded spectral subspace of $H_a$
this is a bounded linear evolution equation: test with its projected
vectors, which belong to the operator domain. Uniqueness there
and exhaustion identify $u(b)=e^{-zbH_a/a}u_0$. No assertion
that $\mathcal D$ is an operator core at critical coupling is
needed. Every convergent subsequence has this limit.

### Recovering the strong norm

Take any times at row vertices tending to $b$. For $z=i$ the
exact solution conserves $q$. The upper bound from (5), (9) and the
initial energy therefore matches the weak lower bound at $b$.
Equality of the limiting norms gives strong convergence.

For $z=1$ the linear interpolants $U_n$ also satisfy, at each vertex
$b_n$,

$$
 q_n[U_n(b_n)]+2a_n\int_0^{b_n}\|\dot U_n\|^2
       \le q_n[u_{0,n}] .
$$

This follows by summing (6). The derivatives have weak limits in
$L^2([0,T],L^2)$, identified with $\dot u$ by the scalar pairings.
Apply lower semicontinuity up to any time strictly smaller than $b$
and then increase to $b$. The exact heat solution satisfies

$$
 q[u(b)]+2a\int_0^b\|\dot u\|^2=q[u_0]
$$

by integration on each spectral value. Thus the same norm argument
applies, including at the initial endpoint. The exact solution is
strongly continuous in $\mathcal Q_a$. Sequential compactness of the
time interval proves (8) and the analogous uniform conclusion for
linear interpolation. $\square$

The control also allows any finite number of fixed bounded insertions
that are continuous in the relevant energy spaces and preserve the
preparation condition. For example between two intervals in the
uncut fixed-action problem insert a smooth compact multiplier away
from the origin. On that annulus local kinetic control follows from
(7) of the [binding note](screened-wave-action.md#a-null-sequence-at-both-ends-of-scale).
In particular,
the positive kernel controls the local $H^{1/2}$ differences, with
the separated part bounded by the local mass and the kinetic kernel
tail. Equivalently a smooth two-function localization of the
subordinated form has bounded error, because
$\int\min(1,|z|^2)J_0(z)\,dz<\infty$. The attraction commutes with the
cutoffs and is bounded on the retained annulus.

### An all-state range

At $\theta=1$ the result extends by density to strong $L^2$ convergence
for **all** fixed $L^2$ inputs, provided $a_n\ge2\kappa/(Nc)$.
The ordinary three-dimensional Hardy inequality gives

$$
 \|V_n f\|\le2\kappa\||D|f\|\le\|G_n f\|,\qquad f\in H^1 .
$$

For real time,
$\|(I-isV_n)f\|^2=\|f\|^2+s^2\|V_n f\|^2
\le\|(I-isG_n)f\|^2$. The same comparison for $I+sV_n$ follows
using $V_n\le G_n$ as forms for the linear terms. Apply the bound
to the adjoint of (4) to get $L^2$ contraction. Density then gives
the stated extension. The constant in this one-step real-time
contraction test is sharp for the point interaction by concentrating
near-sharp Hardy trials at the origin. For that necessity, cancel the
identity terms in the adjoint test, rescale on $\mathcal D$ and use
$rV(r)\to\kappa$ and the leading multiplier $Nac|p|$.
Throughout $a_0\le a<2\kappa/(Nc)$ the combined energy conclusion
(8) remains valid. Failure of the one-step norm test alone proves no
failure of $L^2$ product convergence.

## What changes under a zoom?

Let $(U_\lambda f)(x)=\lambda^{-3/2}f(x/\lambda)$, $\lambda>0$.
In the following change of chart the coordinates on the right use
$r'=r/\lambda$. Direct conjugation yields

$$
 U_\lambda^{-1}H(a,m,P,\kappa,C)U_\lambda
   =\lambda^{-1}H(a,\lambda m,P_\lambda,\kappa,\lambda C),
 \quad P_\lambda=\operatorname{Law}(\lambda\mu),\quad\mu\sim P .
 \tag{12}
$$

A capped core becomes $\epsilon/\lambda$. The same identity holds for
$G$. Thus (3) in the new chart has durations $\tau/\lambda$ and the
same $a$, $\kappa$ and $\theta$. In particular the critical law
$P_*$ of the binding calculation maps to precisely the law for the
new masses. This zoom is the degree-one relativistic scaling.
It differs from the degree-two scaling of a free Schrödinger kinetic
energy. It changes parameters as specified in (12).

For cell maps $Q_j$ in one physical frame, compute each in its own
chart by $\widetilde Q_j=U_j^{-1}Q_j U_j$. The intermediate argument
is transferred by $U_{j+1}^{-1}U_j$. Hence exactly at finite mesh

$$
 U_n\widetilde Q_n (U_n^{-1}U_{n-1})\widetilde Q_{n-1}
 \cdots (U_2^{-1}U_1)\widetilde Q_1 U_1^{-1}=Q_n\cdots Q_1.
$$

These chart changes may be arbitrary. The estimated mesh is measured
after returning to common physical units. Fixed-chart composition and
addition of physical durations are compatible in the limit. No
semigroup identity for a finite raw step was assumed.

## A finite resolution test for the static premise

Use the unshifted $T_a$ here and put $A_s=(I+sT_a)^{-1/2}$.
For $z=1,\theta=1$, the symmetrically represented single step is

$$
 P_s=A_s(I+sV)A_s,\qquad
 I-P_s=s A_s(T_a-V)A_s .
$$

Both equalities are form identities defining bounded operators.
The range of $A_s$ is $H^{1/2}$. Thus $P_s\le I$ for one $s>0$
exactly when the unshifted form is nonnegative, and then for every
$s>0$. The same equivalence holds with $V+\lambda W$. At the
[critical positive exchange law](screened-wave-action.md#a-critical-attraction-with-a-positive-exchange-spectrum)
this makes the marginal binding condition independent of time resolution
without identifying the energy and Hilbert norms. This symmetric
representation at one step does not authorize discarding changes of
representation between unequal steps.

### One matrix element detects collapse

A stronger test is available using the actual ordered products,
without an energy norm bound on all states. Take $\theta=z=1$,
$V_n=\min(V,\kappa/\epsilon_n)$ with $\epsilon_n\downarrow0$, and
choose any one fixed smooth compactly supported $f\ge0$ strictly
positive near zero. For this test use a fixed **inverse energy**
$B>0$. Take arbitrary positive $s_j$ summing to $B$ with
$\max s_j\to0$. The corresponding physical duration is $a_n B$.
Let $U_n$ be the row product of (4), with the same $C$ as in (1).

**Proposition.** If $\langle f,U_n f\rangle$ stays bounded for a
sequence $a_n>0$, then $\liminf a_n\ge a_0$. For a fixed $a>0$
boundedness holds exactly for $a\ge a_0$. Sequences approaching
the critical value from below require a finer test.

*Proof.* Suppose along a subsequence $a_n\to b<a_0$, allowing
$b=0$. Choose a normalized nonnegative smooth trial $\phi$ on a
compact annulus with

$$
 Nbc\langle\phi,|D|\phi\rangle
 -\kappa\int|\phi|^2/r<0.
$$

Sharpness supplies the trial. Taking absolute values lowers the
massless difference form, and positive smooth approximation in the
annulus preserves strictness. Set $\phi_R(x)=R^{-3/2}\phi(x/R)$.
Choose a smooth nonnegative cutoff of $V$ supported away from zero,
$W_R\le V$, agreeing with $V$ on the support of $\phi_R$.
For each fixed $R$, eventually $V_n\ge W_R$. Every free resolvent
preserves order on nonnegative functions. Therefore the ordered
product with $W_R$ gives a lower bound on $U_n f$ pointwise.

That bounded-potential product converges strongly to
$e^{-B(G_b-W_R)}$, taking $G_0=C$. To verify it, each step has
norm at most $1+s\|W_R\|_\infty$, and its difference quotient is
$(I+sG_n)^{-1}(W_R-G_n)$ on $H^1$. As $n$ increases and the mesh
vanishes this tends to $W_R-G_b$ uniformly on compact subsets of
$H^1$ by Fourier domination. The exact orbit of $f$ is compact
there by graph-norm continuity for $b>0$. At zero use the explicit
smooth multiplication orbit. Telescoping against that orbit gives
the assertion.

For all sufficiently small $R$, the trial energy at $b$ is at
most $-d/R$ with $d>0$ fixed by the strict inequality above.
Moreover $f\ge c_1 R^{3/2}\phi_R$ for a fixed $c_1>0$. Positivity
of the bounded-potential semigroup and spectral Jensen now give

$$
 \liminf_n\langle f,U_n f\rangle
 \ge c_1^2 R^3
 \langle\phi_R,e^{-B(G_b-W_R)}\phi_R\rangle
 \ge c_1^2 R^3 e^{Bd/R}.
$$

After the row limit send $R$ to zero. This contradicts boundedness.
At fixed $a\ge a_0$, (8) gives the finite limit at duration $aB$.
The same conclusion holds if $a_n\to a$ from within the stable
range, by applying the proof with inverse-energy time as parameter.
$\square$

The test uses unnormalized propagation and the fixed energy zero.
An independent normalization of every row could conceal growth.
Positivity at the centre matters when the action tends to zero.
This result supplies a sufficient physical condition to exclude
that limit in the stated class.

## Consequence for STATE

The missing principle is what would compel a positive phase action on
classically refinable motions. This provides support by constructing the
real-time limit for a singular screened attraction at the lower end of
the stability interval. It also distinguishes a genuine loss of
stability under core removal from failure of an exponential discretization.
One fixed Euclidean matrix element already excludes zero action.
The positive-energy law, point-source class and unnormalized response are
independent premises. The convergence theorem has $a$ bounded away from zero.
There is no joint semiclassical convergence claim, no derivation of the real-time
path measure as a positive probability and no result on the quartic
branch weights in the [earlier conjecture](rivero-1998-conjecture-central-forces.md).
