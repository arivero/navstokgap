# How fast may the action approach criticality as a source shrinks?

A shrinking attractive Coulomb core can remain uniformly stable even
when the reduced action approaches its critical value **from below**.
For core radius $\epsilon$, a fixed length $R$ and
$L=\log(R/\epsilon)$, the separating relative deficit is

$$
 \frac{\pi^4}{12 L^2}+O(L^{-3}).
$$

We give a necessary and sufficient boundedness test that resolves
the borderline, with two-sided energy estimates uniform in the level
number. The result holds for the spinless relativistic generator with
one or two kinetic terms and positive screened exchange. A further
consequence is strong time subdivision on arbitrary grids from part
of the formerly excluded side. The action is a parameter of the
assumed wave dynamics.

## Fixed physical data and a variable action

Use the [point-source problem](screened-wave-action.md) in three
spatial dimensions. Here $D=-i\nabla$, $r=|x|$, the light speed $c$
and strength $\kappa$ are fixed and positive, and $N=1$ or $2$.
Allow $m_i\ge0$, $M=\sum_i m_i$ and a probability law $P$ of inverse
ranges $\mu\ge0$ with finite mean $\bar\mu$. The interaction and
energy zero are held fixed outside the core,

$$
 \begin{aligned}
 V(r)&=\frac{\kappa}{r}\int e^{-\mu r}dP(\mu),\\
 H_\epsilon&=\sum_i\left(\sqrt{a^2 c^2 |D|^2+m_i^2c^4}
                         -m_i c^2\right)-V_\epsilon(r),\\
 0&\le V_\epsilon\le \min(V,A\kappa/\epsilon),\qquad
 V_\epsilon=V\quad(r\ge B\epsilon).
 \end{aligned} \tag{1}
$$

The dimensionless constants $A,B\ge1$ are independent of $\epsilon$.
For example $V_\epsilon=\min(V,\kappa/\epsilon)$ has $A=B=1$.
Measurable radial cores suffice. Each cutoff Hamiltonian is self-adjoint
on $H^1$ with form domain $H^{1/2}$. Its essential spectrum is
$[0,\infty)$ by local compactness of the free resolvent and decay of
the bounded potential. Let $E_j$ be the $j$th min–max energy from
below, counting multiplicity and using zero beyond the discrete levels.

Write

$$
 a_0=\frac{\pi\kappa}{2Nc},\qquad
 a=a_0(1-\delta),\qquad 0<\delta\le1/16 .
$$

At or above $a_0$, the [sharp Hardy bound](../docs/BogdanMerz2023Hardy.md)
(passage, (1.8)–(1.10)) gives stability above $-Mc^2$.
At a fixed lower action the core-removal infimum tends to minus
infinity. We ask how the two limits meet. This is a regularized
order-one kinetic operator in three dimensions. The
[inverse-square Schrödinger extension](low-dimensional-mass-gap.md#6-singular-quantum-mechanics-a-scale-is-not-a-completion-theorem)
involves a different kinetic order and domain. We use no tower or
boundary formula from that problem.

## The scale of each level

Put $h=\pi/2$ for the width of a strip, **not an action**, and
$\gamma=Na c/\kappa=h(1-\delta)$. Let $k>0$ and $\ell$ be defined by

$$
 \gamma k\coth(hk)=1,\qquad \ell=\pi/k .
 \tag{2}
$$

The left side increases strictly from $1-\delta$ to infinity.
Also $k<1/2$. For instance the partial fraction identity
$x\coth x=1+2\sum_{n\ge1}x^2/(x^2+\pi^2 n^2)$
already gives a strict excess at $k=1/2$ using its first summand.
Taylor expansion gives

$$
 k^2=\frac{12}{\pi^2}\delta+O(\delta^2),\qquad
 \ell=\frac{\pi^2}{\sqrt{12\delta}}+O(\sqrt\delta).
 \tag{3}
$$

**Theorem 1.** With the exact $\ell$ in (2), for all $j\ge1$,

$$
 -Mc^2-\frac{A e^4\kappa}{\epsilon}e^{-j\ell}
 \ \le E_j\le\
 \kappa\bar\mu-\frac{\kappa}{32 B e^2\epsilon}e^{-j\ell}.
 \tag{4}
$$

The constants multiplying the exponentials are bounds. No exact
prefactor or ratio of successive eigenvalues is asserted.

**Consequences.** For any fixed $j$ and an arbitrary joint sequence of
cutoffs and actions in the stated range,

- $E_j$ stays bounded below exactly when $L-j\ell$ is bounded above.
- $E_j\to-\infty$ exactly when $L-j\ell\to+\infty$.
- If $\delta L^2\to d$ finite and positive, level $j$ collapses
  for $d>j^2\pi^4/12$ and remains bounded for $d<j^2\pi^4/12$.
  At equality use $L-j\ell$ itself.

For example, $\delta=\pi^4/(12L^2)$ keeps the bottom bounded, as does
any bounded $O(L^{-3})$ correction. Adding $L^{-5/2}$ instead drives
the bottom to minus infinity although the scaled deficit has exactly
the same limit. Changing $R$ shifts $L$ by a constant and cannot
change either boundedness criterion.

## The radial problem is a local strip problem

We give the reduction because it fixes the constant in (3).
Replacing the kinetic energy by $Nac|D|$ changes the operator by
a bounded multiplier between $-Mc^2$ and zero. Write $K_\epsilon$
for the resulting massless operator. In the orthogonal complement of
the radial subspace, angular energy at least two and the radial
Hardy inequality give $|D|^2\ge9/(4r^2)$ as forms. Operator
monotonicity of the square root on this reducing subspace gives
$|D|\ge3/(2r)$, so $K_\epsilon\ge0$ there. Only the radial channel
can lower (4) past $-Mc^2$.

For radial $\psi$, $\langle\psi,|D|\psi\rangle$ is the minimum
Dirichlet energy of an extension $U(x,t)$ to $t>0$ with trace
$\psi$ at $t=0$. Fourier transforming in $x$ gives the minimizer
$e^{-t|p|}\widehat\psi(p)$ and energy $|p||\widehat\psi(p)|^2$
in each mode. It is radial in $x$. Put $w=rU$. Integration by
parts in $r$ changes the radial energy divided by $4\pi$ to
$\int_{r,t>0}(|w_r|^2+|w_t|^2)\,dr\,dt$, with zero trace on $r=0$.
Explicitly $r^2|U_r|^2=|w_r|^2-\partial_r(|w|^2/r)$.
Work first with smooth data and pass by energy density. Conversely
a finite-energy test extension with that side trace is admissible
by the one-dimensional Hardy inequality in $r$.

Use polar coordinates in this quadrant,

$$
 r=R e^s\cos y,\qquad t=R e^s\sin y,\qquad
 -\infty<s<\infty,\quad 0<y<h .
$$

The two-dimensional Dirichlet integral stays unchanged. Use $w$
also for the transformed function, $w(s,h)=0$, and put
$g(s)=w(s,0)=r\psi(r)$ with $r=Re^s$ on the bottom edge.
Then

$$
 \begin{aligned}
 \|\psi\|^2&=4\pi\int r|g|^2\,ds,\\
 \frac{\langle\psi,(K_\epsilon+b)\psi\rangle}{4\pi\kappa}
 &=\inf_{w(\cdot,0)=g}
   \left\{\gamma\int_{\rm strip}|\nabla w|^2\,ds\,dy
      -\int\left(D_\epsilon(s)-\frac{b r}{\kappa}\right)|g|^2\,ds\right\},\\
 D_\epsilon(s)&=rV_\epsilon(r)/\kappa\le\min(1,A r/\epsilon).
 \end{aligned} \tag{5}
$$

Here $b\ge0$ has energy units. The minimizing extension is linear
in $\psi$. Its strip $L^2$ norm is bounded by the vertical derivative
norm because the upper edge is Dirichlet and $(\pi/(2h))^2=1$.
All the lower estimates apply to that minimizer. An arbitrary
extension supplies an upper trial.

### The transverse direction

The form $\int_0^h|u'|^2-|u(0)|^2/\gamma$, with $u(h)=0$,
has precisely one negative eigenvalue $-k^2$ and corresponding
unnormalized eigenfunction

$$
 p_k(y)=\frac{\sinh(k(h-y))}{\sinh(kh)},\qquad p_k(0)=1.
$$

Integration by parts gives (2) as the boundary equation. The
kernel of the endpoint evaluation has codimension one and carries
a nonnegative form. Hence there is no second negative direction.
In particular, on an interior interval of $s$ the lower comparison
$D_\epsilon-br/\kappa\le1$ leaves only the projection on
$e_k=p_k/\|p_k\|_2$ potentially negative. We retain the full
longitudinal derivative on all channels.

### A lower bound with bounded end corrections

Fix $j$ and let $b=A e^4\kappa e^{-j\ell}/\epsilon$. Between
$r=\epsilon/(2A)$ and $r=\kappa/(2b)$ the interval $I$ in $s$
has length $j\ell-4>0$. On either exterior half-line,
$D_\epsilon-br/\kappa\le1/2$. Since
$|u(0)|^2\le h\int_0^h|u'|^2$ and $\gamma\ge15h/16$,
each exterior part of (5) controls

$$
 \gamma\int_{\rm exterior}
 \left(\|w_s\|_2^2+\tfrac14\|w\|_2^2\right)\,ds
 \ \ge\ \frac\gamma2\|w(s_{\rm end},\cdot)\|_2^2 .
$$

Complete the square in the longitudinal derivative for the last
inequality. Put $z(s)=\langle e_k,w(s,\cdot)\rangle$. Project on
$I$ and use the two endpoint bounds. The energy divided by
$4\pi\kappa$ is bounded below by

$$
 \gamma\left\{\int_I(|z'|^2-k^2|z|^2)\,ds+
 \tfrac12\sum_{\partial I}|z|^2\right\}.
$$

Extend $z$ linearly to zero over length two at each end. This
uses exactly the two derivative allowances. The extended Dirichlet
interval has length $j\ell$. Orthogonality to its first $j-1$ sine
modes makes the derivative norm squared at least $k^2$ times the
extended norm squared. These are at most $j-1$ linear conditions on
the original state, applied to its radial part. Min–max gives
$K_\epsilon$'s $j$th energy at least $-b$. The bounded kinetic
correction proves the lower side of (4).

### A trial space that keeps the prefactor uniform in j

Start at $r=B\epsilon$. In the log coordinate put $j$ consecutive
intervals of lengths $L_i=\ell+\eta_i$ with
$\eta_i=2^{i-j}$ for $1\le i\le j$. Denote their right radii by
$R_i$. The total padding is less than two. In particular

$$
 R_j\le B\epsilon e^{j\ell+2},\qquad
 R_i/R_j\le e^{-(j-i)\ell}\le\eta_i .
$$

On interval $i$ let $f$ be its first sine with amplitude one, zero
outside, and use $w(s,y)=f(s)p_k(y)$. The extensions have disjoint
interiors. Their traces are orthogonal and each is supported where
$V_\epsilon=V$. Since $1-\int e^{-\mu r}dP\le\bar\mu r$, the
screening correction to the Rayleigh quotient is at most
$\kappa\bar\mu$.

With the unscreened potential the trial contribution to (5) at
$b=0$ is

$$
 -\gamma\|p_k\|_2^2
       (k^2-\pi^2/L_i^2)L_i/2
 \le -\gamma\|p_k\|_2^2\,\frac{\pi^2\eta_i}{L_i^2}.
$$

Here $\gamma\|p_k\|_2^2\ge1/16$ because $kh<1$ and
$p_k(y)\ge(h-y)/(2h)$. Measuring distance $v$ from the right
endpoint gives $\int r|f|^2\,ds\le R_i\pi^2 L_i^{-2}
\int_0^\infty e^{-v}v^2\,dv=2\pi^2 R_i/L_i^2$.
Thus every quotient is bounded above by
$\kappa\bar\mu-\kappa\eta_i/(32R_i)$. The same bound with
$\eta_i/R_i$ replaced by $1/R_j$ holds on the span, by using
the same linear combination of the disjoint trial extensions.
The true kinetic energy need not be local on traces. It is the
extension bound that permits this step. This proves (4).

## Time evolution from the lower-action side

**Theorem 2.** Suppose $\epsilon\downarrow0$, $\delta>0$ and

$$
 \limsup \delta L^2<\pi^4/12 .
 \tag{6}
$$

Choose a sufficiently large fixed energy shift $C$ and write $q_\epsilon$
for the form of $H_\epsilon+C$, $q_*$ for the shifted point-source
Friedrichs form at $a_0$. Then the
[unequal-grid convergence theorem](screened-time-slices.md#simultaneous-removal-of-the-time-and-source-cutoffs)
continues to hold in $q_*$ norm under the same initial energy
preparation condition, now approaching $a_0$ from below. The time
mesh and $\epsilon$ need no relative rate.

*Proof.* Take a fixed $\alpha\in(0,1)$ close enough to one that
(6) holds with $\delta/\alpha$ in place of $\delta$. Split the
massless kinetic coefficient exactly. For
$K_*=Na_0 c |D|-V$ the following inequality holds on the kinetic
form domain,

$$
 H_\epsilon\ \ge\
 (1-\alpha)K_*+
 \alpha\left[Na_0(1-\delta/\alpha)c|D|-V_\epsilon\right]-Mc^2 .
$$

Indeed $V_\epsilon\le V$. The square bracket is bounded below
uniformly by (4). Since $K_*$ dominates the unshifted massive
point form, for large fixed $C$ this gives
$q_\epsilon\ge(1-\alpha)q_*$ and $q_*\ge bI$ with $b>0$.
Every physical finite-step input now has a common limiting energy
space. The strict relative margin of the potential against the
free kinetic term is not needed.

For $v\in\mathcal D=C_c^\infty(\mathbb R^3\setminus\{0\})$,
$(H_\epsilon+C)v\to(H_*+C)v$ in $L^2$: the potential is eventually
unchanged there, and Fourier domination treats the kinetic
multiplier. Thus all the weak equations and time compactness
estimates in the time-slice proof still apply. The inputs have
$u_{0,\epsilon}\to u_0$ in $L^2$ with
$q_\epsilon[u_{0,\epsilon}]\to q_*[u_0]$. Every $u_0$ of finite
$q_*$ energy has such a sequence by approximation on $\mathcal D$.

For clarity, the step that changes in the proof is recovery of the
strong norm. Along any sequence of vertices tending to a given
time, let $u_\epsilon$ converge weakly in the common energy space
to the identified solution $u$. The real-time energy identity or
the Euclidean derivative estimate gives
$\limsup q_\epsilon[u_\epsilon]\le q_*[u]$ as before. For fixed
$v\in\mathcal D$, expand the square to obtain

$$
 (1-\alpha)\limsup q_*[u_\epsilon-v]
 \le\limsup q_\epsilon[u_\epsilon-v]\le q_*[u-v].
$$

Now approximate $u$ by $v$ in $q_*$ and use the triangle inequality.
This gives strong convergence at every sequence of vertices and hence
the uniform result. $\square$

## A tunable survivor at the borderline

Fix any energy $b>Mc^2$. For all sufficiently small $\epsilon$
there is a unique $a_\epsilon<a_0$ in the range of Theorem 1
with $E_1=-b$. The bottom is continuous as a function of $a>0$
at fixed core, by the variational principle and local continuity
of the positive kinetic multiplier relative to itself plus a
constant. It increases strictly wherever negative. For two
actions ordered increasingly, the higher-action negative
eigenstate is a strict trial at the lower action because the
multiplier difference is strictly positive off zero momentum.
At $a=a_0$ the lower bound is $-Mc^2$ and at fixed positive
deficit the bottom diverges downwards. This proves the assertion.

Solving the two inequalities of (4) at $j=1$ gives

$$
 \frac{b-Mc^2}{A e^4}
 \le \frac{\kappa}{\epsilon}e^{-\ell}
 \le 32B e^2(b+\kappa\bar\mu).
 \tag{7}
$$

In particular $\ell=L+O(1)$ and
$\delta=\pi^4/(12L^2)+O(L^{-3})$. At $j=2$ the lower bound in
(4) now gives $\liminf E_2\ge-Mc^2$. The tuning therefore retains
one and only one energy below a fixed threshold strictly between
$-b$ and $-Mc^2$. Equation (7) alone does not ensure a surviving
state. Concentration at the disappearing core could remove its
weight from every fixed vector.

## Consequence for STATE

The class of admissible approaches to the lower action boundary is
now narrower. A uniform lower energy bound fixes a logarithmic
condition on the source radius and trial action, and (6) suffices for
the same time evolution as the critical Friedrichs model. This is
support for the standing action question. The point-source wave law
and the strength are inputs. The law for the core and the possible
finite boundary datum in (7) remain separate from the issue of
why a classical mechanics would select one positive phase unit.
