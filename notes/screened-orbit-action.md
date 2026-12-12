# Which screened forces can sustain a minimum orbital area?

A minimum length and area, read during a sufficiently short tick, can
force a lower bound on the strength of an attractive interaction. The
sharp question is whether any bound motion realizes it. For the mixed
clock convention proposed in 2006 and a single Yukawa potential of
inverse range $\mu$, a circle below escape exists for some strength
exactly when $\mu\ell<1/4$, where $\ell$ is the imposed length. We give
the entire open interval of strengths. A consistent proper-time
convention changes the endpoint to $1/2$.

There is also a clock-independent restriction. In the fixed-source model
any radial well below escape with purely attractive exchanges of inverse
range at least $\mu_0>0$ needs angular action $L<mc/\mu_0$. Thus the
dimensional seesaw estimate and a nonzero Bohr angular quantum cannot
both describe a light test particle bound by a heavy mediator alone.
Two moving bodies have a different sharp threshold. These are results
about admitted trajectories in specified Hamiltonians. Whether the
dynamics independently requires a positive common action remains open.

## What is being tested

[Rivero, gr-qc/0404086v2](https://arxiv.org/html/gr-qc/0404086v2)
(full-read, 14 March 2005, pp. 1–4) uses a source mass in the first
orbital-radius question and a test mass in the angular condition on
p. 2. The attachment on p. 3 distinguishes cancellation of the
gravitational coupling in four spacetime dimensions from a
radius-independent circular area rate in five. It asks which way the
second equality moves under a correction. With the usual factor $1/2$
in geometric area, a full Planck area per Planck time gives four times
the reduced Compton radius in the Newtonian inverse-square calculation.
A half gives one, as in the
[finite normalization check](https://github.com/arivero/newtonlean/blob/c2072ad85616ec24f9920379268ce9c9280d56ab/research/action-arguments/261125gptcodexv1Arg010.md#3-the-planck-matching-and-its-units)
(passage, §3). We retain the full area in the inequalities below.

[Rivero, gr-qc/0603123v1](https://arxiv.org/html/gr-qc/0603123v1)
(full-read, 30 March 2006, pp. 1–10) imposes an upper time bound in
addition to lower length and area bounds. Page 4 suggests boosting the
length. Pages 5–6 introduce angular quantization and ask about a field
description. We separate these steps. The orbital area in these papers
is distinct from the area between a trajectory and its inertial
continuation in the [Galileo comparison](newton-insertion-action.md#the-source-geometry-and-three-different-areas).

## A well, a circular solution and an escape energy

Use a static attractive field, test mass $m>0$, angular momentum magnitude
$L>0$, light speed $c>0$ and radial coordinate $r>0$. Set $V(\infty)=0$.
The Hamiltonian and its value at a radial turning point are

$$
 H=\sqrt{m^2c^4+c^2(p_r^2+L^2/r^2)}+V(r),\qquad U_L(r)=H(r,0).
$$

This is the [relativistic Coulomb model](action-unit-dimensional-selection.md#singular-and-softened-relativistic-coulomb-cores)
with a changed potential. No curved metric, radiative loss or spin is
included. A radial well means a strict local minimum of $U_L$ with a
neighbouring compact radial oscillation. We say **below escape** when
the energy is less than $mc^2$. A local barrier can also trap motions
above this value. An isolated unstable circular solution is a third case.

At a turning point put

$$
 u=\frac{L}{mcr},\qquad g=\sqrt{1+u^2},\qquad
 \beta=\frac{u}{g},\qquad K=r^2V'(r)>0.
$$

At a circle $v=c\beta$ and $g$ is the Lorentz factor. Since
$r^2 U_L'=K-Lc\beta$, balance requires $K=Lc\beta$. At balance,

$$
 \frac{\omega_r^2}{\omega_\varphi^2}
 =\frac{r^3 U_L''}{K}=\frac1{g^2}+\frac{rK'}K .
 \tag{1}
$$

Indeed $H_{p_rp_r}=1/(mg)$, $H_{rp_r}=0$ at the circle and
$\omega_\varphi=c\beta/r$. This recovers
[Aguirregabiria, Hernández and Rivas](https://arxiv.org/pdf/physics/0407049v1#page=5)
(passage, §III, (13)–(25) and (28)–(30), including their Yukawa test).
For $V'\propto r^{2-D}$ in spacetime dimension $D$, (1) is
$5-D-\beta^2$. At $D=5$ the specified kinetic correction makes every
moving circle unstable. In a theory that also changes the force the
last term of (1) must be calculated anew.

### A positive spectrum and the sharp upper cutoff

Take a nonzero finite positive measure $d\rho(\mu)$ on $[0,\infty)$ and

$$
 V(r)=-\frac1r\int e^{-\mu r}\,d\rho(\mu),\qquad
 K(r)=\int G(\mu r)\,d\rho(\mu),\qquad G(x)=(1+x)e^{-x}.
$$

This is the attractive scalar channel of the
[static exchange construction](https://github.com/arivero/chatpublic/blob/f7eda877cdd69794a8d048184462abdd51f7af26/discussions/2026-12-12-statics-and-scale/static-area.md#a-physical-premise)
(passage, the potential and its logarithmic derivative). Here the
strengths include all mass factors. Positivity of a matrix of exchanges
alone does not ensure the required sign of a cross channel. The
exponentials permit differentiation at every $r>0$. Define

$$
 x=\mu r,\quad q=\mu L/(mc)=ux,\quad
 dw=\frac{e^{-x}}{mc^2r}\,d\rho,\quad
 W=\int dw,\quad B=\int x\,dw,\quad
 \langle f\rangle=\frac{\int f\,dw}{W}.
$$

The weighting uses the potential. At balance $g(W+B)=g^2-1$.
Two identities now separate stability and binding,

$$
 \begin{aligned}
 (1+\langle x\rangle)g^2\frac{\omega_r^2}{\omega_\varphi^2}
   &=\langle 1+x-g^2x^2\rangle
     =\frac54-\langle q^2+(x-1/2)^2\rangle,\\
 (g+1)\left(1-\frac{U_L}{mc^2}\right)&=W-gB .
 \end{aligned} \tag{2}
$$

The first follows from $rK'=-\int x^2 e^{-x}\,d\rho$. The second uses
$U_L/(mc^2)=g-W$. A nondegenerate restoring circle therefore requires
$\langle q^2\rangle<5/4$. Binding below escape requires
$\langle q\rangle<\beta<1$. Both tests hold for arbitrary continuous
spectra. The [Lean proof](https://github.com/arivero/newtonlean/blob/c2072ad85616ec24f9920379268ce9c9280d56ab/ModernLib/Diagnostic/ScreenedOrbit.lean)
checks the finite rational inequalities and two balanced examples.

**Theorem 1.** Suppose the support lies in $[\mu_0,\infty)$ and put
$q_0=\mu_0L/(mc)$. A radial well requires $q_0<\sqrt5/2$. A well below
escape requires $q_0<1$. Both upper limits are sharp over strengths
and spectra with that lower edge.

*Proof.* The sign of the logarithmic derivative of $K/(Lc\beta)$ is
the sign of the first right side of (2) at every radius, without the
balance condition. If $q_0\ge\sqrt5/2$, the ratio decreases strictly.
Equality of the derivative can occur only for one line at $x=1/2$
and $q_0^2=5/4$, hence at most at one radius. A crossing of one is
then a maximum of $U_L$. This excludes even a degenerate minimum.
For any compact allowed radial interval with two distinct turning
points and lower potential in its interior, an interior minimizing
circle has energy at most that of the orbit. The second identity in
(2) applies there. This includes eccentric motion without assuming
that all trajectories are circular.

For a single positive $\mu_0$, take $x=1/2$ and set the strength by
balance. Every $q_0<\sqrt5/2$ gives strict restoring curvature.
For binding choose any $\beta\in(q_0,1)$, set $u=\beta/\sqrt{1-\beta^2}$
and $x=q_0/u$. Then $gx<1$ and $1+x-g^2x^2>0$. Balance gives the
required strength. At $\mu_0=0$ use the Coulomb circle. A strict
minimum has small compact oscillations since $H$ increases strictly
with $|p_r|$ and has positive momentum curvature. Energy bounds momentum
on such a compact annulus, so the solutions are complete. $\square$

A weak long-range component can evade a support condition. Its size
matters. At any circular minimum, the fraction of $K$ from
$\mu\ge\mu_H>0$ satisfies, with $Q=\mu_H L/(mc)$,

$$
 \frac{K_H}{K}\le
 \frac{u(u+Q)}{Q^2(1+u^2)}
 \le \frac{1+\sqrt{1+Q^2}}{2Q^2}.
 \tag{3}
$$

Indeed the force-weighted mean of $x^2/(1+x)$ is at most $1/g^2$ by
(1). The function increases on $x\ge0$. Bounding its heavy part by
its value at $Q/u$ gives the first inequality. The maximum of
$(u^2+Qu)/(1+u^2)$ is the larger eigenvalue of the symmetric two by two
matrix with diagonal $1,0$ and off-diagonal $Q/2$. For $Q>\sqrt5/2$
the second bound is below one and sharp as a supremum. Choose the
maximizing $u$, split the required $Lc\beta$ between a massless line
and a line at $\mu_H$, and approach the first bound from below.
This asserts local stability only.

## The short clock as an existence problem

For this section take a single line of strength $\kappa>0$ and inverse
range $\mu\ge0$. At a circle the traversed arc and geometric area
in source time $\Delta t$ are $v\Delta t$ and $rv\Delta t/2$.
Require them to exceed $\ell$ and $\ell^2$, respectively, with a tick
shorter than $\ell/c$. In the original coordinate convention the
length requirement is impossible since $v<c$. There are two useful
alternatives.

- **Mixed.** As on p. 4, take $gv\Delta t$ in the length condition
  and retain $rv\Delta t/2$ in the area condition.
- **Proper.** Use a proper-time tick $\Delta\tau<\ell/c$. Both
  source-frame increments then use $\Delta t=g\Delta\tau$.

Existence of a positive tick is enough. We impose no floor on an
arbitrary mathematical subdivision. With $y=1/g$, $R=r/\ell$,
$d=\mu\ell$, the conditions for a circle below escape become

$$
 \begin{aligned}
 &u>1,\quad 0<y<1/\sqrt2,\quad \beta=\sqrt{1-y^2},\\
 &R>R_0,\qquad
 R_0=\begin{cases}
  2/\beta &\text{mixed},\\
  2/u &\text{proper},
 \end{cases}
 \qquad dR<y .
 \end{aligned} \tag{4}
$$

For example, the dimensionless mixed tick must exceed both $1/u$
and $2/(R\beta)$ and be less than one. The last inequality in (4)
is (2). It already ensures strict radial stability for one line.
The strength is fixed by

$$
 C=\frac{\kappa}{mc^2\ell}=\frac{R\beta^2}{yG(dR)} .
 \tag{5}
$$

### All strengths when the action is free

**Theorem 2.** For $d>0$ the allowed strengths are exactly the open
intervals below. An empty domain means that no strength works.

In the mixed case the domain is $0<d<1/4$. Write
$y_-^2=(1-\sqrt{1-16d^2})/2$ with $y_->0$. Then

$$
 \frac{2}{G(2\sqrt2\,d)}
 < C < \frac{(1-y_-)e^{y_-}}{d}. \tag{6}
$$

In the proper case the domain is $0<d<1/2$. Write
$\beta_*=\max(1/\sqrt2,2d)$ and $y_*=\sqrt{1-\beta_*^2}$. Then

$$
 \frac{2\beta_*}{G(2d y_*/\beta_*)}
 < C < \frac1d. \tag{7}
$$

At $d=0$ the intervals are $(2,\infty)$ and $(\sqrt2,\infty)$,
respectively.

*Proof.* The mixed interval for $R$ is nonempty exactly when
$2d<\beta y$. On $0<y<1/\sqrt2$, $\beta y$ increases to $1/2$.
This gives $y_-<y<1/\sqrt2$. For the proper clock the test is
$2d<\beta$, hence $0<y<y_*$. In either case the allowed open strip
is connected and (5) increases strictly in $R$.

At the upper boundary $R=y/d$, (5) becomes $(1-y)e^y/d$, decreasing
in $y$. At the lower boundary it becomes $2u/G(2d/\beta)$ or
$2\beta/G(2d/u)$. Put $\eta(x)=x^2/(1+x)$. The logarithmic derivatives
of these last two expressions with respect to $u$ are respectively
$1-y^2\eta(x)$ and $y^2-\eta(x)$ with $x=dR_0<y$. Both are positive.
The smallest allowed $u$ and the smallest allowed $y$ therefore give
the stated infimum and supremum. Continuity and the strict inequalities
give every intermediate value. For zero screening take $G=1$ and
allow $R$ to increase without bound. $\square$

The product bound on p. 2 of the 2006 paper is thus sharp for mixed-clock
Coulomb circles. Every strength just above the bound works. The strict
endpoint is excluded. The short tick and the two geometrical floors are
independent premises.

### What changes when the angular action is specified

Put $j=L/(2mc\ell)$, $q=\mu L/(mc)$. At fixed $L$ an exact
construction is to choose $\beta$ in

$$
 \max(1/\sqrt2,q)<\beta<
 \begin{cases}
  \sqrt{1-j^{-2}} &\text{mixed, with } j>1,\\
  1 &\text{proper, with } j>1 .
 \end{cases}
 \tag{8}
$$

Take $r=L/(mcu)$ and $\kappa/(Lc)=\beta/G(q/u)$.
Indeed the area condition becomes $j>g$ or $j>1$. The energy
condition is $q<\beta$. The logarithmic derivative of the strength
with respect to $u$ is $y^2-\eta(q/u)>0$ on this interval. Thus
each strength between the two limiting strengths determines one
such circle. In particular $K/(Lc)>1/\sqrt2$ in both conventions.

To track the seesaw argument, supply an action $a>0$, a mass
$M_\ell=a/(c\ell)$ and the **additional** ansatz
$\kappa=ac\,A(m/M_w)^2$ for a constant $A>0$ and mass $M_w$.
Then $C=A m M_\ell/M_w^2$. Formula (6) really does put the
scale $M_w^2/M_\ell$ at the lower end of an interval, up to the
specified coefficient and range correction. But with a mediator mass
$M$ defined by $\mu=Mc/a$ and $L=na$ for a positive integer $n$,
(8) also requires

$$
 nM<m,\qquad \frac{\kappa}{ac}>\frac{n}{\sqrt2}.
 \tag{9}
$$

A heavy mediator and light orbiting particle fail the first test
regardless of strength. An interaction weak in these units fails
the second. If lighter exchanges are added, (3) bounds the heavy
share at a stable circle. A very small long-range correction is
insufficient when $Q\gg1$ and the boosted rule still holds.

Here $a=\hbar$ would be an identification made at the outset and
$h_P=2\pi\hbar$ the ordinary Planck constant. No static weak potential
has been derived from a Fermi amplitude, and a neutrino mass bound or
a gauge group does not follow. The test isolates the role of each
extra premise in the proposed classical argument.

## The whole interval of angular actions, including recoil

We can dispense with the clock altogether and ask what the force
itself selects. Section VII of the 2005 revision considers two moving
bodies. Use their centre-of-momentum frame with relative coordinate $r$
and conjugate radial momentum $p_r$. Take either one kinetic term for
a fixed source or two for a moving pair,

$$
 H_N=\sum_{i=1}^{N}\sqrt{m_i^2c^4+c^2(p_r^2+L^2/r^2)}
             -\frac{\kappa e^{-\mu r}}{r},\qquad N=1,2 .
$$

This is an instantaneous potential model in a specified frame. The
two-body formula includes kinetic recoil and makes no assumption of
a fully covariant interaction. All $m_i,\kappa,L$ are positive. Write
$\overline m=N^{-1}\sum m_i$, $b=\mu L/c$, $z=rc/L$ and
$\alpha=\kappa/(Lc)$. Here $b$ has mass units and $z$ inverse mass
units. Define

$$
 \Phi_b(z)=\sum_i \exp\{bz-\operatorname{arsinh}(m_i z)\},\qquad
 A(b)=\inf_{z>0}\Phi_b(z).
$$

**Theorem 3.** A compact radial well below $\sum m_ic^2$ exists
exactly when

$$
 b<\overline m,\qquad A(b)<\alpha<N .
 \tag{10}
$$

For fixed strengths and masses, some angular action works exactly
when $\mu\kappa<c^2\sum m_i$. For $\mu>0$ the full allowed set then
is one open interval

$$
 \frac{\kappa}{Nc}<L<L_*,\qquad
 \frac{\kappa}{L_*c}=A(\mu L_*/c),\qquad
 L_*<\frac{c\overline m}{\mu}.
 \tag{11}
$$

For $\mu=0$ the upper end is infinite.

*Proof.* Rationalize each kinetic increment above rest. At $p_r=0$,

$$
 \frac{U_L-\sum m_i c^2}{c^2}
   =\frac{e^{-bz}}{z}\,[\Phi_b(z)-\alpha].
 \tag{12}
$$

Each exponent has strictly positive second derivative
$m_i^3 z/(1+m_i^2z^2)^{3/2}$ at positive $z$, so $\Phi_b$ is strictly
convex. Its value at zero is $N$ and its right derivative there is
$N(b-\overline m)$. At infinity it diverges for $b>0$. For $b=0$ it
decreases to zero. Consequently $A(b)=N$ for $b\ge\overline m$.
For $0<b<\overline m$ there is exactly one positive minimizer.

If $\alpha\ge N$, convexity makes
$(\Phi_b(z)-\alpha)/z$ strictly increasing. Wherever it is negative,
multiplication by $e^{-bz}$ preserves strict increase. Thus a plunge
region below escape cannot have an interior minimum there. If
$\alpha<N$, the energy tends to positive infinity at the origin and
to the escape energy at infinity. It takes some lower value precisely
when $\alpha>A(b)$. In that case a minimum is attained at positive
finite $r$, and the nonconstant analytic potential gives an isolated
minimum with nearby oscillations. This proves (10).

The function $A$ is continuous and strictly increasing from $0$ to
$N$ on $[0,\overline m]$. Indeed for an interior $b$ the positive
minimizer depends continuously on $b$ by strict positive curvature,
and comparison at the larger parameter's minimizer gives strict
increase. At zero use a fixed large $z$ before taking $b$ down to
zero. At $\overline m$ the minimizer tends to zero since the derivative
is then positive at every fixed $z>0$. As $L$ increases,
$\kappa/(Lc)$ decreases. At $L=\kappa/(Nc)$ it equals $N$. The range
parameter there is $\mu\kappa/(Nc^2)$, which must be less than
$\overline m$. This condition also suffices by continuity and gives
the unique upper crossing in (11). $\square$

For equal masses $m$ and $0<p=b/m<1$ the minimum is explicit,

$$
 A(b)=N\exp\{\sqrt{1-p^2}-\operatorname{arcosh}(1/p)\}.
$$

With one particle the $\mu=0$ limit reproduces $L>\kappa/c$.
With two unequal masses the bound involves their arithmetic mean.
The infinite-source-mass limit is not uniform at $r=0$. At each fixed
positive $z$ the second kinetic increment disappears as $m_2$ tends
to infinity, while it contributes one to $\Phi_b(0)$ at every finite
mass. In particular a pair can use angular actions below the
fixed-source threshold only with $\kappa/(Lc)\ge1$. This escape from
the one-body bound is unavailable at small coupling in angular units.

### A necessary mean condition with several ranges

For a positive mixture replace $\alpha e^{-bz}$ in (12), after
distributing the exponential, by $P(z)=\int e^{-bz}\,d\sigma(b)$,
where $d\sigma$ is the pushforward of $d\rho/(Lc)$ by $b=\mu L/c$.
Let $T(z)=\Phi_0(z)$. At any stationary circle below escape,
$P>T$ and $T'-P'=(T-P)/z<0$. Hence

$$
 \frac{\int b e^{-bz}\,d\sigma}{P}
   <\frac{-T'}{T}
   =\frac{\sum_i e^{-\operatorname{arsinh}(m_i z)}
                m_i/\sqrt{1+m_i^2z^2}}{\sum_i e^{-\operatorname{arsinh}(m_i z)}}
   <\overline m.
$$

The last step uses $m_i/\sqrt{1+m_i^2z^2}<m_i$ and weights decreasing
with $m_i$. Pairing the two terms proves the weighted mean bound.
Thus the support cutoff $b_0<\overline m$ survives recoil, arbitrary
positive exchange spectra and eccentric motion. The complete interval
(11) used a single line. Signed forces, a resolved source core, retardation
and a changing dispersion law each require a new calculation.

## Consequence for STATE

The actual missing premise is a positive common phase action on regular
motions that admit classical refinement. A singular attractive field
with a known strength can constrain the allowed **orbital** actions from
both sides. This is support for that question. The long-term goal stands
where it was. Rescaling every mass, $L$ and the potential strengths
together leaves the clock tests and trajectories invariant. Even for
one fixed allowed $L$, the angular phase condition alone permits
$a=L/n\to0$, as in the
[central-force phase calculation](rivero-1998-conjecture-central-forces.md).
A stronger test would impose stability and binding on the actual
positive-energy wave generator at one trial action across angular
sectors. It would have to survive the
[regular-core countermodel](action-unit-dimensional-selection.md#singular-and-softened-relativistic-coulomb-cores)
and state which boundary or core law the dynamics admits.
