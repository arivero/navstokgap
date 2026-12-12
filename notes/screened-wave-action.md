# Action at the binding threshold of a screened relativistic particle

**Result.** Keep a static attraction and the zero of energy fixed while
removing a small source core. In a specified positive-energy wave model,
uniform stability forces a lower bound on the reduced action. There is
a positive continuum of exchanged masses for which a second requirement
selects exactly that lower end. The requirement is sensitivity to every
weak attraction in a fixed annulus. We construct the exchange spectrum
from the masses, the strength and $c$ without using a numerical action
unit. The construction also gives strict bounds on the screening at
which a single Yukawa force loses its last bound state.

The wave generator is a physical premise. This tests the question left
by the [classical orbital calculation](screened-orbit-action.md). It
does not deduce wave kinetics or critical preparation from the existence
of regular Newtonian trajectories.

## Which scale is allowed to move?

In three spatial dimensions write $r=|x|$, $D=-i\nabla$ and
$a>0$ for a trial reduced phase action. An identification with the
physical $\hbar$ would give $h_P=2\pi a$. Let $N=1$ for a fixed source
or $N=2$ for the relative coordinate of a pair in its centre-of-momentum
frame. The masses $m_i$, strength $\kappa$ and speed $c$ are positive.
Use the instantaneous spinless generator

$$
 \begin{aligned}
 T_a&=\sum_{i=1}^N\big(\sqrt{a^2 c^2 |D|^2+m_i^2c^4}-m_i c^2\big),\\
 H_a&=T_a-V_P,\qquad
 V_P(r)=\frac{\kappa}{r}F_P(r),\qquad
 F_P(r)=\int e^{-\mu r}\,dP(\mu).
 \end{aligned} \tag{1}
$$

Here $V_P$ denotes the positive magnitude of attraction. The probability
law $P$ of inverse ranges is held fixed as $a$ varies. We assume positive
inverse ranges with finite first moment and finite inverse first moment
unless stated otherwise. The continuum at rest and infinite separation
has energy zero. A variable additive subtraction would change the
stability problem.

Forms are first evaluated on
$\mathcal D=C_c^\infty(\mathbb R^3\setminus\{0\})$. Where semibounded we
use the Friedrichs realization. The core of physical size $\epsilon$
can for instance replace $V_P$ by $\min(V_P,\kappa/\epsilon)$. More
generally take bounded measurable $0\le V_\epsilon\le V_P$ converging
almost everywhere to $V_P$. Define $E_\epsilon(a,\lambda)$ as the
bottom of $T_a-V_\epsilon-\lambda W$, where $W\ge0$ is any fixed,
nonzero smooth bump of energy units supported in an annulus and
$\lambda\ge0$ is dimensionless. At finite cutoff this operator is
self-adjoint on $H^1$. Its essential spectrum starts at zero by
compactness of the bounded decaying perturbation relative to the
free resolvent. Thus negative bottom means binding.

This is the positive-energy dispersion used in
[relativistic time slices](relativistic-dispersion-blocks.md).
The singular potential needs a separate form argument. Different
[Dirac and Klein–Gordon domain choices](self-sufficiency-contrast.md)
have their own thresholds. For the two equal-mass spinless Yukawa
problem see [Lucha and Schöberl](https://arxiv.org/pdf/1410.5241v1)
(passage, §§2.2–3.2, Coulomb comparison and localized collapse trials).

### The point-source stability scale

Write $M=\sum_i m_i$ and

$$
 a_0=\frac{\pi\kappa}{2Nc}.
 \tag{2}
$$

**Proposition 1.** At every $a\ge a_0$, the unperturbed energy is
bounded below by $-Mc^2$, uniformly in the core. For any
$\epsilon_j\downarrow0$, if $E_{\epsilon_j}(a_j,0)$ is bounded below
then $\liminf_j a_j\ge a_0$.

Indeed $Nac|D|-Mc^2\le T_a\le Nac|D|$. The sharp three-dimensional
Hardy–Kato–Herbst inequality is $|D|\ge 2/(\pi r)$ as forms
([Bogdan and Merz](https://arxiv.org/pdf/2305.00881v1#page=3),
passage, (1.8)–(1.10), including density). This proves sufficiency.
For any $b<a_0$, sharpness gives a normalized $f\in\mathcal D$ with
$\langle f,(Nbc|D|-\kappa/r)f\rangle<0$. For
$f_R(x)=R^{-3/2}f(x/R)$, multiplying the energy by $R$ and taking
$R\downarrow0$ gives this negative upper bound at every $a\le b$,
since $F_P(0+)=1$. First choose $R$ for a specified negative target,
then remove the core on that fixed trial. A subsequence with
$a_j\le b$ violates any uniform lower bound. This proof assumes no
relative rate of shrinkage of the source and motion scales.

At fixed $a\ge a_0$ the bottom of the cutoff problem converges to the
form infimum on $\mathcal D$. The lower bound follows by comparison
on the common core, which is dense in the cutoff form domain $H^{1/2}$.
For the upper bound use one fixed near-minimizer and dominated
convergence. The statement concerns energies. No assumption on
convergence of unbounded parts of the energy separately is needed.

## A critical attraction with a positive exchange spectrum

Pick $i$ uniformly from the $N$ terms and independently $t$ uniformly
in $(0,1)$. Define a law $P_*$ by the random inverse range

$$
 S=\frac{\nu_i}{\sqrt{1-t^2}},\qquad
 \nu_i=\frac{2N m_i c^2}{\pi\kappa}=\frac{m_i c}{a_0}.
 \tag{3}
$$

This specification uses only parameters already present in the
classical energy. The choice of the distribution itself needs
justification. It is the one making the positive function $h(x)=1/r$
a zero-energy solution of the rest-subtracted equation at the stability
scale. The function is locally square integrable and fails to be
square integrable at infinity.

**Theorem 2.** At $a_0$ the form of $T_{a_0}-V_{P_*}$ is nonnegative.
Subtracting any $\lambda W$ with $\lambda>0$ gives a negative trial.
For this same fixed $P_*$, the two conditions

$$
 \inf_j E_{\epsilon_j}(a_j,0)>-\infty,\qquad
 E_{\epsilon_j}(a_j,\lambda)<0
 \ \text{eventually for each fixed }\lambda>0
 \tag{4}
$$

force $a_j\to a_0$. The constant choice $a_j=a_0$ realizes them and
has unperturbed bottom zero for every core as above. If $a_j\ge a_0$
and $a_j\to a_0$, both conditions hold too.

### Derivation of the spectrum

Put $B_\nu=\sqrt{|D|^2+\nu^2}-\nu$. In Fourier convention
$\widehat{1/r}=4\pi/|p|^2$ we have

$$
 \widehat{B_\nu h}(p)=\frac{4\pi}{\sqrt{|p|^2+\nu^2}+\nu}.
$$

For $k>0$,

$$
 \frac1{\sqrt{k^2+\nu^2}+\nu}
 =\frac2\pi\int_\nu^\infty
      \frac{\sqrt{1-\nu^2/s^2}}{k^2+s^2}\,ds .
 \tag{5}
$$

Indeed $v=\sqrt{s^2-\nu^2}$ gives the rational integrand
$v^2/[(v^2+\nu^2)(v^2+\nu^2+k^2)]$ before the factor $2/\pi$.
Partial fractions give (5). Inverting each resolvent gives
$e^{-sr}/r$ for the numerator $4\pi$. The identity holds as tempered
distributions by positive integration against nonnegative Fourier
tests and by the locally integrable inverse kernels. Integration
by parts in $s$ gives

$$
 \frac{B_\nu h}{h}
 =\frac2\pi\int_\nu^\infty e^{-sr}\sqrt{1-\nu^2/s^2}\,ds
 =\frac{2}{\pi r}\int_0^1 e^{-\nu r/\sqrt{1-t^2}}\,dt .
 \tag{6}
$$

Thus $T_{a_0}h=V_{P_*}h$. The massless limit of the single-term
formula is $2/(\pi r)$. For the full unshifted massive operator a
different weight gives the Bessel-ratio Hardy potential in
[Jakubowski, Kaleta and Szczypkowski](https://arxiv.org/pdf/2208.00687v3)
(passage, (1.1)–(1.2) and Corollary 1.3). The subtraction in (1)
and the choice of $h$ matter to (6).

### A null sequence at both ends of scale

Gaussian subordination gives the jump kernel

$$
 J_\nu(z)=\frac1{2\sqrt\pi}
 \int_0^\infty e^{-\nu^2t}(4\pi t)^{-3/2}
                 e^{-|z|^2/(4t)}\frac{dt}{t^{3/2}},
 \quad 0<J_\nu(z)\le J_0(z)=\frac1{\pi^2|z|^4}.
$$

This follows by integrating $1-e^{-t|p|^2}$ against the same
subordinator density. The elementary ground-state identity gives

$$
 \begin{aligned}
 \mathcal Q_*[hf]
 &=\langle hf,(T_{a_0}-V_{P_*})hf\rangle\\
 &=\frac{a_0 c}{2}\sum_i\iint
   |f(x)-f(y)|^2 h(x)h(y) J_{\nu_i}(x-y)\,dx\,dy .
 \end{aligned} \tag{7}
$$

To see it expand the square in the free form. The excess over the
weighted difference is the pairing of $B_\nu h$ with $h|f|^2$.
One can first omit $|x-y|<\delta$ symmetrically. On the compact
support away from zero the linear Taylor term cancels, the quadratic
remainder is integrable, and the singularity of $h$ at the origin
is locally integrable against the separated kernel. This justifies
passage to (6) and (7).

Choose $f(x)=g(\log(r/r_0))$ for any $r_0>0$. With the majorant $J_0$,
the double integral including its factor $1/2$ becomes

$$
 2\int_{\mathbb R^2}\frac{|g(s)-g(t)|^2}{\sinh^2(s-t)}\,ds\,dt
 \le 2\|g'\|_2^2\int_\mathbb R\frac{v^2}{\sinh^2v}\,dv .
 \tag{8}
$$

The angular integral of $|x-y|^{-4}$ at radii $r,R$ is
$16\pi^2/(r^2-R^2)^2$. Translation by $v$ costs at most
$|v|\|g'\|_2$ in $L^2$. For smooth compact $0\le g\le1$ equal to one
near zero, use $g(s/n)$. Its squared derivative norm falls as $1/n$.
The resulting $f_n$ tend to one locally and
$\mathcal Q_*[hf_n]\to0$. This simultaneous logarithmic cutoff at
short and long distances is an energy calculation before normalization.
The annular integral $\int W h^2 f_n^2$ tends to a strictly positive
constant. Hence a fixed sufficiently large $n$ gives negative energy
after the perturbation, surviving cutoff removal. At no stage does
$h$ have to be a normalized state.

Finally $T_a\ge(a/a_0)T_{a_0}$ for $a\ge a_0$ by convexity of each
Fourier multiplier as a function of $a$ vanishing at zero. Thus

$$
 T_a-V_\epsilon\ \ge\ (a/a_0-1)V_{P_*}
 \qquad (P=P_*).
$$

On the annulus $W/V_{P_*}$ is bounded. An action exceeding $a_0$
by a fixed positive amount therefore defeats some fixed $\lambda>0$
in (4). Proposition 1 supplies the other side. The same compact
negative trial works if $a_j\to a_0$ from above, by continuity on that
trial. This proves Theorem 2.

## A strict interval for one exchanged mass

For the law (3) the arithmetic and geometric means are

$$
 \mu_{\rm A}=\frac{Mc^2}{\kappa},\qquad
 \mu_{\rm G}=\frac{eN}{\pi}\frac{(\prod_i m_i)^{1/N}c^2}{\kappa}.
 \tag{9}
$$

Indeed $\int_0^1(1-t^2)^{-1/2}\,dt=\pi/2$ and
$-\tfrac12\int_0^1\log(1-t^2)\,dt=1-\log 2$.
Logarithms of dimensional inverse ranges below are always relative
to the same arbitrary reference, which cancels.

**Theorem 3.** For $P=\delta_\mu$ there is a number
$\mu_{\rm B}$ strictly between $\mu_{\rm G}$ and $\mu_{\rm A}$.
Some strictly stable action $a>a_0$ admits a bound state below escape
at sufficiently small core exactly for $0<\mu<\mu_{\rm B}$.
For $\mu\ge\mu_{\rm B}$ no action $a\ge a_0$ gives negative energy
even in the point problem. In particular for equal masses $m$,

$$
 \frac e\pi<\frac{\mu_{\rm B}\kappa}{Nmc^2}<1 .
 \tag{10}
$$

The upper endpoint $1$ in this comparison is exactly the classical
loss of all radial wells below escape in the
[one-line mechanical theorem](screened-orbit-action.md#the-whole-interval-of-angular-actions-including-recoil).
There is a nonempty interval in which the classical motion exists
but no stable wave action can give binding. The assertion optimizes
over actions. It gives bounds, not a closed formula for $\mu_{\rm B}$.

### Binding from one logarithmic moment

There is a useful stronger inverse result. For general $P$, put
$\mu_{\rm geom}(P)=\exp\int\log\mu\,dP$ in the same units. At $a_0$
the difference of the two potentials on the sequence in (8) tends to

$$
 \lim_n\int(V_P-V_{P_*})h^2 f_n^2\,dx
 =4\pi\kappa\int_0^\infty\frac{F_P(r)-F_{P_*}(r)}r\,dr
 =4\pi\kappa\log\frac{\mu_{\rm G}}{\mu_{\rm geom}(P)} .
 \tag{11}
$$

For two fixed rates $b,d>0$ the integral of
$(e^{-br}-e^{-dr})/r$ equals $\log(d/b)$, obtained by integrating
$e^{-sr}$ in the rate and then in $r$. Its absolute integral is
$|\log(d/b)|$. Independent sampling of the two rates and the log
moments justify the exchanges and the cutoff limit.

If $\mu_{\rm geom}(P)<\mu_{\rm G}$, a fixed trial has negative
energy at $a_0$. The trial persists at slightly larger action. If
the means agree and the form is nonnegative, the sequence has form
value tending to zero. Cauchy–Schwarz for this nonnegative form
makes its pairing with every $\phi\in\mathcal D$ tend to zero.
The same is true of (7). Subtraction gives
$(V_P-V_{P_*})h=0$ on every annulus. Uniqueness of the Laplace
transform forces $P=P_*$. Thus at the given log moment, **absence
of binding at the stability endpoint fixes the entire exchange
spectrum**. A single line at $\mu_{\rm G}$ differs from $P_*$.
It binds and, by continuity on its fixed negative trial, so do
some strictly larger inverse ranges.

### An open region without binding

Jensen's inequality gives $F_{P_*}(r)>e^{-\mu_{\rm A}r}$ at every
positive $r$. Thus at $\mu_{\rm A}$ the form at $a_0$ dominates
both (7) and a positive multiplication term,

$$
 \mathcal B[\psi]=\mathcal Q_*[\psi]+\int D_0|\psi|^2,\qquad
 D_0(r)=\frac{\kappa}{r}(F_{P_*}(r)-e^{-\mu_{\rm A}r})>0 .
$$

Pointwise strictness on open annuli alone would not give the strict
upper inequality in (10). We need control uniformly near the singular
centre. For every fixed $R>0$ there is $C_R<\infty$ such that

$$
 \int_{r<R}|\psi|^2\le C_R\mathcal B[\psi],
 \qquad \psi\in\mathcal D .
 \tag{12}
$$

*Proof.* Write $\psi=hf$ and split the ball into shells
$A_j=\{R_j/2<r<R_j\}$, $R_j=2^{-j}R$, $j\ge0$. Use the ordinary
volume mean $b_j$ and variance $v_j$ of $f$ on $A_j$.
For $|z|\le2R$, the subordination integral restricted to
$|z|^2\le t\le2|z|^2$ gives $J_{\nu_1}(z)\ge c_R |z|^{-4}$
with $c_R>0$. On $A_j^2$ and $A_j\times A_{j+1}$ the combined
weight $h(x)h(y)J_{\nu_1}(x-y)$ is at least a constant times
$R_j^{-6}$. The volume products cancel that power. Restrict (7)
to these disjoint sets and use the variance identity and Jensen to get

$$
 \sum_{j\ge0}\big(v_j+|b_j-b_{j+1}|^2\big)
       \le C'_R\mathcal Q_*[\psi].
$$

The positive minimum of $D_0$ on the closed outer shell controls
$|b_0|^2$ by a constant times $\mathcal B[\psi]$.
Telescoping gives $|b_j|^2\le 2|b_0|^2+
2j\sum_k|b_k-b_{k+1}|^2$. The mass in $A_j$ is at most
a constant times $R_j(v_j+|b_j|^2)$. The sum converges since
$\sum_j(1+j)2^{-j}<\infty$. This proves (12) without assuming
radial wave functions. $\square$

Choose $b$ with $\min_i\nu_i<b<\mu_{\rm A}$. Some positive
$P_*$ weight lies below a strictly smaller rate than $b$. Thus
$F_{P_*}(r)\ge e^{-b r}$ outside a sufficiently large ball.
To use the interior estimate while retaining exterior positivity,
choose this ball so that $F_{P_*}(r)\ge2e^{-b r}$ outside it.
For $b\le\mu\le\mu_{\rm A}$ the extra attraction relative to the
mean line is at most $\kappa(\mu_{\rm A}-\mu)$ inside. Outside,
it is at most $D_0/2$, since $e^{-\mu r}\le F_{P_*}/2$.
The new form at $a_0$ therefore dominates

$$
 \left(\tfrac12-\kappa C_R(\mu_{\rm A}-\mu)\right)\mathcal B .
$$

This proves an open interval without binding below $\mu_{\rm A}$.
Since a negative trial is an open condition in $\mu$ and persists
under longer range, the binding set at $a_0$ is an open initial
interval. A negative trial at $a_0$ persists at slightly larger
$a$ and sufficiently small core. Conversely a negative cutoff
trial at $a\ge a_0$ gives a negative form at $a_0$ by comparison.
This proves Theorem 3.

## Does marginal binding determine an action for a general spectrum?

For a fixed $P$ let

$$
 R(a)=\sup_{0\ne f\in\mathcal D}
       \frac{\langle f,V_P f\rangle}{\langle f,T_a f\rangle},
 \qquad
 I=\int\frac{dP(\mu)}{\mu},\qquad \overline m=M/N .
$$

**Theorem 4.** There is exactly one $a_{\rm B}$ with $R(a_{\rm B})=1$.
It lies in the interval

$$
 a_0\le a_{\rm B}\le
 \frac{a_0+\sqrt{a_0^2+8\overline m\kappa I/N}}2 .
 \tag{13}
$$

For any core sequence tending to zero, the two conditions

$$
 \liminf_j E_{\epsilon_j}(a_j,0)\ge0,\qquad
 E_{\epsilon_j}(a_j,\lambda)<0
 \ \text{eventually for each fixed }\lambda>0
 \tag{14}
$$

imply $a_j\to a_{\rm B}$. If $a_{\rm B}>a_0$, the constant choice
$a_j=a_{\rm B}$ works for **every** nonzero annular bump $W$ as
specified above. If $a_{\rm B}=a_0$ the existence test matters.
Theorem 2 passes. A line with $\mu=\mu_{\rm A}$ fails at that fixed
action by the strictly positive annular margin $D_0$.

*Proof.* Dilation at the origin and sharpness as in Proposition 1 give
$R(a)\ge a_0/a$. To control the opposite end, for $p>0$ the symbol
satisfies

$$
 T_a(p)\ge ac\sum_i\frac{p^2}{p+2m_i c/a}
 \ge \frac{Nac\,p^2}{p+2\overline m c/a}.
$$

Consequently for $V=V_P$, the positive Birman–Schwinger operator at
zero, initially a form on compact tests away from the origin, obeys

$$
 \begin{aligned}
 K_a&=\sqrt V\,T_a^{-1}\sqrt V\\
 &\le \frac{1}{Nac}\sqrt V\,|D|^{-1}\sqrt V
     +\frac{2\overline m}{Na^2}\sqrt V\,|D|^{-2}\sqrt V .
 \end{aligned} \tag{15}
$$

The first term has norm at most $a_0/a$ by the sharp Hardy bound.
In the second, the kernel of $|D|^{-2}$ is $1/(4\pi|x-y|)$.
The Schur test with weight $\sqrt V$ bounds the sandwich by
$\int_0^\infty r V(r)\,dr=\kappa I$, since the convolution with
a radial nonnegative charge is maximal at zero. This last assertion
also follows by angular integration giving $1/\max(r,s)$.
The sandwich is compact. In fact $V\in L^{3/2}$ by Minkowski and
$\|e^{-\mu r}/r\|_{3/2}=\mathrm{const}/\mu$. The Sobolev bound
$|D|^{-1}:L^2\to L^6$ permits approximation of
$\sqrt V\,|D|^{-1}$ in operator norm by smooth compact multipliers
in place of $\sqrt V$. For each of those, local $H^1$ control and
Rellich give compactness.

The bounded operator $B_a=\sqrt V\,T_a^{-1/2}$ obtained by taking
adjoints in this form estimate satisfies $B_aB_a^*=K_a$ and
$R(a)=\|B_a\|^2$. Indeed $T_a^{1/2}\mathcal D$ is dense since the
multiplier is injective and $\mathcal D$ is a form core.
Thus $R(a)\le a_0/a+2\overline m\kappa I/(Na^2)$. For $s\ge1$,

$$
 s T_a\le T_{sa}\le s^2 T_a,\qquad
 s^{-2}R(a)\le R(sa)\le s^{-1}R(a).
$$

The first inequality uses convexity and the second rationalization
of the square root. Hence continuity and strict decrease give (13).
If $a_j$ stays below $a_{\rm B}$ by a fixed amount along a subsequence,
a single fixed negative trial at that smaller action violates the first
condition in (14). If it stays above by a fixed amount, the form
dominates a fixed positive multiple of $V$ and defeats the second
condition on the annulus. This proves necessity.

At $a=a_{\rm B}>a_0$ the norm one is an isolated eigenvalue of $K_a$.
Indeed (15) bounds the top of its essential spectrum by $a_0/a<1$.
An eigenvector $w$ for the top can be chosen strictly positive almost
everywhere. The multiplier inverse is the integral of $e^{-tT_a}$
over $t>0$ on positive tests. Each semigroup has strictly positive
kernel by Gaussian subordination and convolution. Since $V>0$,
taking absolute values increases the Rayleigh quotient weakly and
the eigenvector equation makes this choice strictly positive.
Choose $\psi_n\in\mathcal D$ with $T_a^{1/2}\psi_n\to B_a^* w$,
normalizing $\|w\|=1$. Then $\sqrt V\psi_n\to w$ and
$\langle\psi_n,(T_a-V)\psi_n\rangle\to0$, whereas

$$
 \int W|\psi_n|^2\longrightarrow\int\frac W V |w|^2>0 .
$$

A fixed trial again suffices for each $\lambda$. This proves the
attainability assertion. $\square$

The distinction at $a_0$ is a distinction of scales. A sequence
concentrating at the singular centre already saturates the quotient
there when the point form is nonnegative. It may have no response
on a fixed annulus. A low-energy test confined to the shrinking core
would miss this distinction.

## Field interpretation and scope

The support and weights in (3) have a positive field realization at
the level of static exchange. In inverse-length-squared units the
spectral law of $\sigma=S^2$ is the equal mixture of the densities

$$
 \rho_i(\sigma)=
 \frac{\nu_i^2\,{\bf1}_{\{\sigma>\nu_i^2\}}}
 {2\sigma^2\sqrt{1-\nu_i^2/\sigma}} .
 \tag{16}
$$

The integral of each is one by the substitution in (3). Superpose
free scalar two-point functions with this measure and take Gaussian
higher functions. Positivity follows by integration, and the commutator
vanishes at spacelike separation term by term
([Dütsch and Rehren](https://arxiv.org/pdf/math-ph/0209035v1),
passage, (1.1), (2.8)–(2.11)). Integrating the three-dimensional
static resolvent $e^{-\sqrt\sigma r}/(4\pi r)$ against (16) gives
$V_{P_*}$ in magnitude for source product $4\pi\kappa$.
See [Banks and McCullough](https://arxiv.org/pdf/2009.12399v1#page=6)
(passage, (2.5)–(2.7)) for the scalar exchange convention.

The lower edge, the whole density and the normalization are specified
together. A single massive pole fails (11) at the geometric mean.
This answers one part of the [2006 field question](https://arxiv.org/html/gr-qc/0603123v1)
(full-read, pp. 5–6) with a positive local scalar field and prescribed
sources. The binding calculation used an instantaneous potential.
It has yet to be justified for mobile matter dynamically coupled to
that field, with recoil, retardation and self-energy treated consistently.
No electroweak interaction or Standard Model mass is inferred.

## Can unequal masses use the same field?

Use the same action $a$ and clock in two species. Let $T_i$ denote
the single kinetic term of (1). A common set of scalar fields with
real reciprocal couplings gives a finite positive semidefinite
matrix measure $d\rho$ and

$$
 V_{ij}(r)=\frac1r\int e^{-\mu r}\,d\rho_{ij}(\mu),\qquad
 H_{ij}=T_i+T_j-V_{ij}.
 \tag{17}
$$

This specifies the interaction more tightly than simply permitting
[energy exchange](thermal-action-central-force.md#two-interacting-oscillators-and-a-common-action).
The diagonal channels involve two copies of the same species.
Call a nonnegative form **marginal on an annulus** if subtracting
every positive multiple of a specified bump $W$ there gives a
negative trial.

**Theorem 5.** Suppose $H_{11},H_{22}$ are nonnegative on the
full common spatial test space. If $H_{12}$ is marginal on an
annulus, then the masses coincide and all three spectral measures
are equal. When the identical pairs are restricted to odd spatial
states, a common field can instead give marginal binding for the
unlike pair with different masses. The construction below works
for $1\le m_2/m_1\le4$.

*Full spaces.* The identity

$$
 H_{12}=\tfrac12(H_{11}+H_{22})+
 \frac1{2r}\int e^{-\mu r}\,d(\rho_{11}+\rho_{22}-2\rho_{12})
 \tag{18}
$$

contains a positive measure in its last term. Unless it vanishes,
this term has positive minimum on the support of $W$, contradicting
marginality. The vector $(1,-1)$ must then be null for every
matrix weight, which gives identical measures.

If $m_1<m_2$, we now have $H_{12}\ge T_1-T_2$. Differentiating in
mass and using $1-(1+z)^{-1/2}\ge z/[2(1+z)]$ for $z\ge0$ gives

$$
 T_1-T_2\ \ge\
 \frac{(m_2-m_1)c^2}{2}\frac{|D|^2}{|D|^2+(m_2c/a)^2}.
$$

This difference controls an annular bump even though it vanishes
at zero momentum. With $S_W=\sup_x\int W(y)/(4\pi|x-y|)\,dy$ the
inverse sandwich estimate used in (15) gives

$$
 H_{12}\ \ge\
 \frac{(m_2-m_1)c^2}{2(\|W\|_\infty+(m_2c/a)^2 S_W)}\,W .
$$

This contradicts marginality. Exchanging the labels completes the proof.

*Odd identical-pair states.* Fix $\kappa$ and take $N=2$, $a=a_0$
and $d\rho_{ij}=\kappa\,dP_*$ for all three pairs, with $P_*$ built
once from $m_1,m_2$. Theorem 2 gives the unlike-pair result on the
full space, including its response to radial bumps. A spin-independent
model of identical fermions in a symmetric spin state uses odd spatial
functions. On this subspace the radial Hardy inequality and angular
eigenvalue at least two give $|D|^2\ge9/(4r^2)$. Operator monotonicity
of the positive square root gives, for $s=3/2$, $x=m_i cr/a$,

$$
 2T_i\ge\frac{2ac}r\,s\,e^{-\operatorname{arsinh}(x/s)},\qquad
 V_{ii}\le\frac{4ac}{\pi r}e^{-x/4}.
$$

The second bound uses the lower spectral edge $m_1c/a$.
For $z=x/s\ge0$, the minimum of
$\exp(3z/8-\operatorname{arsinh}z)$ occurs at
$z=\sqrt{55}/3$. Its value is
$3\exp(\sqrt{55}/8)/(8+\sqrt{55})>4/(3\pi)$.
For example use $\sqrt{55}/8>9/10$, the first four terms of the
exponential series and $\pi>3$. Hence both diagonal forms have
a strict margin on every compact annulus. This gives one reciprocal
field with identical couplings and different masses. The restriction
on the spin state is essential to this construction. Admitting the
spin singlet of like spin-half fermions allows even spatial functions
again. The factor four is a sufficient range of mass ratios. No
optimality claim is needed. $\square$

## Consequence for STATE

The missing input is still a physical law requiring a common positive
phase action on motions that admit classical refinement. This result is
support. It gives a selection theorem inside an already specified wave
class, with an explicit positive spectrum and an independently stated
binding test. Stability alone gives (2) as a lower bound. If a
bounded source core is retained permanently, the attraction is bounded
and stability alone permits $a\downarrow0$. If only a single bound
state at finite binding is required, a whole interval can remain.

At fixed $N$, scaling all masses, $\kappa$ and $a$ by the same factor
leaves (3) and the threshold conditions invariant after a change of
energy units. For two specimens of type (3) sharing one action, (2)
requires the same $\kappa/N$. Nothing in positive spectral exchange
alone enforces that relation. Theorem 5 identifies the allowed spatial
states as a deciding premise even at fixed reciprocal coupling. A
dynamical justification for marginal binding and for the occupied
spin sector would have to survive removal of the static-source
approximation.
