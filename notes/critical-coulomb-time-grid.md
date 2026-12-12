# Which time grids preserve a tuned Coulomb state?

For the critical Coulomb boundary with a surviving pole, the
real-time step that treats the free kinetic operator implicitly
and the attraction explicitly has a second scale. Write
$L=\log(R/\epsilon)$ for the logarithmic range outside a core of
radius $\epsilon$. On equal grids the unmodified method converges
to the intended evolution for all finite-energy preparations exactly
when the step in inverse-energy units times $L^3$ tends to zero.
At comparable scales a rank-one term changes the dynamics.
At still larger relative steps one boundary component freezes.

A correction using two explicit radial functions restores the intended
evolution on arbitrary unequal grids. It needs one free resolvent
and a two by two solve per cell. It uses no computed eigenvector.
The Hamiltonian itself is unchanged. The effect of the uncorrected
step is a discretization effect. The physical result that precedes
it is a static susceptibility with universal coefficient $6/\pi^4$
in the specified normalization.

## Setting and preparation

Use the [shrinking core](critical-coulomb-boundary.md) with a
nonzero limiting pole. In three dimensions let

$$
 \begin{aligned}
 K_n&=\gamma_n\kappa|D|-V_n,\quad
 \gamma_n=h(1-\delta_n),\quad h=\pi/2,\quad
 0<\delta_n\le1/16,\quad D=-i\nabla,\\
 0&\le V_n(r)\le\kappa\min(r^{-1},A/\epsilon_n),\qquad
 V_n(r)=\kappa/r\quad (r\ge B\epsilon_n).
 \end{aligned}
$$

Hold $A,B\ge1$, $\kappa>0$ and $R>0$ fixed. The $V_n$ are radial.
Let $\epsilon_n\downarrow0$, $L_n=\log(R/\epsilon_n)$ and
$\inf\sigma(K_n)=-b_n\to-b<0$. Put
$\gamma_n k_n\coth(h k_n)=1$, $\ell_n=\pi/k_n$.
Then $\ell_n=L_n+O(1)$ and $K_n\to K_b$ in norm resolvent
by the [strip estimate](screened-core-scaling.md) and the
[boundary theorem](critical-coulomb-boundary.md#the-family-and-its-limit).

Choose an energy shift $C>\sup b_n$. Define

$$
 \begin{gathered}
 G_n=\gamma_n\kappa|D|+C,\qquad
 H_n=K_n+C,\qquad H=K_b+C,\\
 M_n=H_n^{-1},\quad M=H^{-1},\quad P_n=M_n^{1/2},\quad P=M^{1/2}.
 \end{gathered}
$$

Increase $C$ if necessary so $C>b$. Both $M_n\to M$ and $P_n\to P$
in norm. Let $t_n,q_n$ be the forms of $G_n,H_n$. Use common
energy coordinates $u_n=P_n w_n$, so $q_n[u_n]=\|w_n\|^2$.
A prepared sequence means $w_n\to w$ in $L^2$. The limiting state
is $u=Pw$. This is equivalent to convergence in physical $L^2$ and
convergence of the shifted energies to the energy of the limit.
Indeed bounded energy gives weakly convergent subsequences of $w_n$.
Injectivity of $P$ identifies their limits. Convergence of norms
then gives strong convergence.

Take $z=i$ or $z=1$. The intended evolution is $e^{-z S H}$ at
elapsed inverse energy $S$. A physical duration $\tau$ has
$s=\tau/a_n$ with $Na_n c=\kappa\gamma_n$. The reduced action has
a positive limit. At the end undo the fixed shift by $e^{zCS}$.
The shift is included in the scheme throughout.

## A rank-one limit before time discretization

Let $\varphi_C$ have the normalization in
[(2) of the boundary theorem](critical-coulomb-boundary.md#the-family-and-its-limit).
Every $u\in D(H^{1/2})$ has a unique decomposition

$$
 u=v+\eta(u)\varphi_C,\quad v\in D((K_F+C)^{1/2}),\qquad
 \|H^{1/2}u\|^2=\|(K_F+C)^{1/2}v\|^2+\log(C/b)|\eta(u)|^2.
 \tag{1}
$$

Here $K_F$ denotes the Friedrichs realization. The formula follows
by factoring $M=R_F(C)+|\varphi_C\rangle\langle\varphi_C|/\log(C/b)$.
The map $(x,t)\mapsto R_F(C)^{1/2}x+t\varphi_C/\sqrt{\log(C/b)}$
times its adjoint is $M$. Its kernel is zero since $\varphi_C$
has nonzero logarithmic slope and the Friedrichs domain has zero
slope as detailed below. Polar decomposition now gives (1).
Write $\langle\xi,w\rangle=\eta(Pw)$, with the inner product linear
in its second slot. Thus $\|\xi\|^2=1/\log(C/b)$.

**Theorem 1.** With bounded sandwiches understood as forms,

$$
 \frac{P_n V_n P_n}{L_n^3}\ \longrightarrow\
 \alpha\,|\xi\rangle\langle\xi|
 \quad\text{in operator norm},\qquad \alpha=\frac6{\pi^4}.
 \tag{2}
$$

The same limit holds with $V_n$ replaced by $G_n$ because their
sandwiches differ by the identity. In particular a normalized
ground state $\psi_n$ satisfies
$\langle\psi_n,V_n\psi_n\rangle/L_n^3\to \alpha b$.

### A strip calculation on form-bounded sequences

We give details of the leading term. Take any $w_n\rightharpoonup w$
and $u_n=P_n w_n\rightharpoonup Pw=u$. The nonradial part contributes
only $O(1)$ to the potential energy by angular Hardy control. For
the radial part use the strip and the bounds (3)–(7) of the
[compactness proof](critical-coulomb-boundary.md#why-the-eigenvector-cannot-disappear).
Use $x=\log(r/R)$ along the bottom edge,
$g_n(x)=r u_n(r)$, and denote the minimizing strip extension by
$W_n(x,y)=p_n(x)e_n(y)+Y_n(x,y)$, where $e_n$ is the positive
normalized transverse mode and $Y_n\perp e_n$. The limit of $e_n$
is $e(y)=\sqrt{3/h}(1-y/h)$.

Fix the right end $x_0<0$ as in that proof. Extend $p_n$ linearly
over length four at the left of the interior interval
$[l_n,x_0]$, $l_n=-L_n-\log(2A)$. Its extended interval has length
$J_n=x_0-l_n+4$ with $4<\ell_n-J_n=O(1)$. The exterior $H^1$
norms of $W_n$ and the interior $H^1$ norm of $Y_n$ are uniformly
bounded. The longitudinal integral
$\int (|p_n'|^2-k_n^2|p_n|^2)$ on the extended interval is bounded
above, $|p_n(x_0)|$ is bounded, and $|p_n(x_0-t)|\le C_1(1+t)$.

Subtract the line from zero to $p_n(x_0)$. The Dirichlet integral
with the same negative term remains bounded above. Indeed the
derivative cross term is bounded by the endpoint data, and the
potential cross term by $O(k_n^2 J_n^2)=O(1)$. Expand the result
in Dirichlet sines. Modes two and above retain at least three
quarters of their derivative energy. Mode one has positive cost
since $J_n<\ell_n$. Consequently in the coordinate $t=x_0-x$,

$$
 p_n(x_0-t)=c_n J_n\sin(\pi t/J_n)+r_n(t),\qquad
 \|r_n'\|_2+|r_n(0)|+|c_n|\le C_2 .
 \tag{3}
$$

The last coefficient bound follows also by projection using the
linear growth estimate. Thus $\int |r_n|^2=O(J_n^2)$.

On any subsequence with $c_n\to c_*$, local compactness and (3)
give a limiting transverse coefficient
$p(x_0-t)=\pi c_* t+O(1+\sqrt t)$ for $t\ge0$. This limit
also has $p'(x)+\pi c_*\in L^2(-\infty,x_0)$ by lower
semicontinuity on compact intervals and exhaustion. The part
perpendicular to $e$ has an $H^1$ bound on the whole left
half-strip. On the right the limiting extension has finite $H^1$
norm. The scale of the slope is fixed by the trace. To see the
Friedrichs distinction directly, for a critical Friedrichs vector
approximate in form norm by punctured smooth functions. Their
critical strip energy controls the derivative of the longitudinal
coefficient and the perpendicular $H^1$ norm by the transverse gap.
The physical norm fixes the remaining constant on a fixed annulus.
Taking weak limits, that coefficient grows at most as $O(1+\sqrt t)$
and the perpendicular bottom trace is square integrable in $dx$.
A nonzero linear term cannot be canceled by either. Conversely,
subtracting the matching multiple of $\varphi_C$ in (3) leaves
finite critical strip energy. Its trace is in the Friedrichs form
domain by logarithmic cutoff: a derivative in $L^2$ gives growth
$o(\sqrt t)$ by estimating first beyond a fixed large $t$, and then
sending that fixed point to infinity. This is enough for the
cutoff cost to vanish.

The slope of the unit transverse coefficient of $\varphi_C$ in the
$x$ coordinate is $-1/\sqrt{4\pi\kappa h}$. Therefore

$$
 \pi c_*=\frac{\eta(u)}{\sqrt{4\pi\kappa h}} .
$$

This proves uniqueness of the subsequential coefficient. Finally
the potential energy in strip variables is
$4\pi\kappa\int D_n(x)|g_n(x)|^2\,dx$ with
$D_n=rV_n/\kappa$. Except on a bounded length at the left, the
interior has $D_n=1$. The omitted portion of the leading sine has
bounded amplitude there, and the remainder is already negligible
in squared norm divided by $L_n^3$. The perpendicular trace and
exterior pieces are bounded in $L^2$. Thus the limit is

$$
 4\pi\kappa\,\frac3h\frac{|c_*|^2}{2}
   =\frac{3}{2\pi^2h^2}|\eta(u)|^2
   =\frac6{\pi^4}|\eta(u)|^2 .
$$

The quadratic-form limit holds for **every** bounded weakly
convergent sequence of energy vectors. If (2) failed in norm,
unit vectors violating convergence would have a weakly convergent
subsequence, contradicting this limit and compactness of the
rank-one operator. For ground states use convergence of the projections
and $\psi_b^{\rm norm}=\sqrt b\,\varphi_b$.
Equation (12) of the boundary theorem gives
$\eta(\sqrt b\,\varphi_b)=\sqrt b$. This proves Theorem 1.

### How to move the pole without knowing the core phase

For each $n$ keep the same core while varying $\delta$. Let
$\delta_n(b)$ be the deficit giving bottom $-b$. For fixed $b,d>0$,

$$
 L_n^3[\delta_n(d)-\delta_n(b)]
       \ \longrightarrow\ \frac{\pi^4}{6}\log(d/b).
 \tag{4}
$$

For all large $n$, on any compact positive interval of pole energies
the level is isolated and simple, uniformly separated from the second
level by the [energy bounds](screened-core-scaling.md#the-scale-of-each-level).
The family is analytic at fixed core with common operator domain
$H^1$ and the derivative of the eigenvalue follows by
Hellmann–Feynman. For the positive binding magnitude $b$,

$$
 \frac{db}{d\delta}=h\kappa\langle |D|\rangle
    =\frac{\langle V_n\rangle-b}{1-\delta}.
$$

Equation (2) gives $(db/d\delta)/(bL_n^3)\to\alpha$ uniformly on
that interval. A violating sequence would have a subsequence of pole
values converging to a positive limit, already covered by Theorem 1.
Integrating the reciprocal derivative proves (4). In particular
a further shift $\sigma/L_n^3+o(L_n^{-3})$ from the calibration
at $b$ gives limiting pole magnitude $b e^{\alpha\sigma}$ by
monotone bracketing between two fixed targets. The leading
$L_n^{-2}$ deficit determines neither this ratio nor the original
calibration $b$.

## Equal grids and the extra boundary term

For the unmodified scheme let $s_n>0$ tend to zero in fixed
inverse-energy units, and fix $1/2\le\theta\le1$. With increment
$d$ at a state $u$, the
[time-slice equation](screened-time-slices.md#one-static-insertion) is

$$
 \langle v,d\rangle+zs_n\theta\,t_n(v,d)
       =-zs_n q_n(v,u).
 \tag{5}
$$

Use the real-time or heat energy identity there. In energy coordinates
put $\mathcal T_n=P_nG_n P_n$ and

$$
 D_n^{\rm step}=z^{-1}M_n+s_n\theta\mathcal T_n,\qquad
 A_n=(D_n^{\rm step})^{-1}.
$$

Because $\mathcal T_n\ge I$ and the real part of $z^{-1}$ is
nonnegative, the bounded operator being inverted and its adjoint
are bounded below at each fixed $n$. Testing (5) with $P_n y$
gives precisely the contraction $F_n=I-s_n A_n$ on energy vectors.
We describe its strong limit after iteration.

**Theorem 2.** Suppose $s_n\theta L_n^3\to\rho\in[0,\infty]$.
For any prepared vector the powers at elapsed times $j s_n$ converge
in common energy coordinates uniformly on compact time intervals to
the contraction semigroup with generator $-A_\rho$ specified below.

- For $\rho<\infty$,

$$
 A_\rho=\left(z^{-1}M+\rho\alpha|\xi\rangle\langle\xi|\right)^{-1}
 \quad\text{on the range of the operator in parentheses}.
 \tag{6}
$$

- For $\rho=\infty$, let $\Pi$ project onto $\xi^\perp$.
  The operator $A_\infty$ is zero on $\mathbb C\xi$ and equals
  $z(\Pi M\Pi)^{-1}$ on the range of the compression in $\xi^\perp$.

Only $\rho=0$ gives the intended evolution for all preparations
and elapsed times. If $\rho$ is positive and finite the real-time
limit has a dissipative component. In the infinite case the boundary
component in (1) is constant in the shifted frame. The limits at
positive $\rho$ describe the algorithm used with the specified energy
shift. They are not additional Hamiltonian extensions.

*Proof for finite $\rho$.* Equation (2) gives norm convergence of
$D_n^{\rm step}$ to the parenthesis in (6). The limit $D$ and its
adjoint are injective by strict positivity of $M$ and the value of
$z$. They are accretive. The inverse $D^{-1}$ is densely defined
and accretive, and $I+D^{-1}$ is onto since $I+D$ is invertible.
Thus $-D^{-1}$ generates a contraction semigroup by the
Lumer–Phillips theorem. Also
$(I+A_n)^{-1}=I-(I+D_n^{\rm step})^{-1}$ converges in norm to
$(I+A_\rho)^{-1}$. In real time

$$
 \operatorname{Re}\langle D y,y\rangle
       =\rho\alpha|\langle\xi,y\rangle|^2 .
$$

This is strictly positive on some data for $\rho>0$.
In heat time the positive rank-one term changes the inverse
generator as well.

*Proof for infinite $\rho$.* For fixed $f$ solve
$(I+D_n^{\rm step})x_n=f$. The vectors are bounded and
$s_n\theta\langle x_n,\mathcal T_n x_n\rangle$ is bounded.
Every weak limit lies in $\xi^\perp$ by (2). For $y\in\xi^\perp$
there are $y_n\to y$ with
$s_n\langle y_n,\mathcal T_n y_n\rangle\to0$. Indeed
$Py$ belongs to the Friedrichs form domain by (1).
First approximate it there by $v\in\mathcal D$. For fixed $v$
take $y_n=H_n^{1/2}v=P_n H_n v$. This tends to $H^{1/2}v$ since
$H_n v\to H v$ and $P_n\to P$, and $t_n[v]$ is bounded.
A diagonal choice proves the assertion.

Testing on these vectors and using Cauchy–Schwarz for the positive
term gives $(I+z^{-1}\Pi M\Pi)x=\Pi f$ on $\xi^\perp$.
The real part of the original equation paired with $x_n$ gives
strong convergence. The norm and the nonnegative term involving
$\operatorname{Re}(z^{-1}) M_n$ have the matching lower bounds,
since $M_n\to M$ in norm. Thus
$I-(I+D_n^{\rm step})^{-1}$ has strong limit
$(I+A_\infty)^{-1}$ as specified. The compression is positive
and injective on its subspace. The resulting semigroup fixes
$\xi$, whereas the intended generator $zH$ has no kernel.

*From resolvents to the actual steps.* Here is a direct argument
that works in both cases. Write $A=A_\rho$. For
$w_0\in D(A^2)$ put $w(t)=e^{-tA}w_0$ and

$$
 w_n(t)=(I+A_n)^{-1}(I+A)w(t).
$$

On a compact time interval, $w_n\to w$, $w_n'\to w'$ and
$A_n w_n\to Aw$ uniformly by strong convergence on compact sets.
Thus the one-step error of $w_n$ against $I-s_n A_n$ is
$o(s_n)$ uniformly. Telescope using contraction and then approximate
arbitrary initial data by $D(A^2)$, dense by the resolvent approximation.
This proves Theorem 2. If the scale parameter fails to tend to zero,
there is a subsequence with a strictly positive or infinite limit,
so the stated condition is necessary for convergence on all data.
$\square$

## A correction using two radial functions

On $B\epsilon_n<r<R$ form the two explicit functions

$$
 \frac{\cos(k_n\log(r/R))}{r},\qquad
 \frac{\sin(k_n\log(r/R))}{r}
 \tag{7}
$$

and set them to zero outside. Let $\Pi_n$ be the orthogonal projection
in physical $L^2$ onto their span **after multiplication by**
$\sqrt{V_n}$. For large $n$ these vectors are independent. Put

$$
 W_n=\sqrt{V_n}\,\Pi_n\sqrt{V_n},\qquad
 G_n'=G_n-W_n,\qquad V_n'=V_n-W_n .
 \tag{8}
$$

We reuse $W_n$ here for the finite-rank operator only. Both corrected
forms are nonnegative, $G_n'\ge H_n$ and $G_n'-V_n'=H_n$.
In (5) replace only the free form $t_n$ by $t_n'$ associated with
$G_n'$. The full energy $q_n$ stays unchanged. Equivalently use (4)
of the [slice calculation](screened-time-slices.md#one-static-insertion)
with $G_n',V_n'$.

To implement the inverse, choose $U$ with two columns formed by
multiplying an orthonormal basis of the projected span by $\sqrt{V_n}$.
Then $W_n=UU^*$. Put $d=zs\theta$, $R_0=(I+dG_n)^{-1}$. The solve is

$$
 (I+dG_n')^{-1}=R_0+d R_0 U
             (I_2-d U^*R_0 U)^{-1}U^* R_0 .
 \tag{9}
$$

The small inverse exists since $G_n'$ is strictly positive and the
free inverse exists. Indeed a null vector of the small matrix would
give a nonzero null vector of $I+dG_n'$ after applying $R_0U$.
This uses free solves on the given vector and the two columns, and
a two by two matrix. No unknown eigenfunction enters (7)–(9).
The corrected $V_n'$ is positive as an operator. Its real-space
kernel need not preserve pointwise order.

### The graph estimate

**Lemma.** Uniformly for large $n$,

$$
 \langle M_n f,V_n'M_n f\rangle\le C_3\|f\|^2 .
 \tag{10}
$$

*Proof.* Take $\|f\|\le1$ and $u_n=M_n f$. All estimates used in
(3) hold with uniform constants. They bound the perpendicular
strip remainder, its trace and the nonradial part. To control the
long region without losing powers of $L_n$, use the actual source
equation. Write $a_n'=\log(B\epsilon_n/R)$ and restrict the radial
projection to $a_n'<x<0$. There $rV_n/\kappa=1$. Testing with the
transverse mode gives

$$
 -p_n''-k_n^2 p_n
   =\frac{e_n(0)}{\gamma_n\kappa}\,r(F-Cg_n)=:f_n^0(x),
 \qquad F(x)=r f_{\rm rad}(r).
$$

The notation $a_n'$ here denotes a log radius only. The physical
norm controls $\int r(|F|^2+|g_n|^2)\,dx$ uniformly.
There is an exact particular solution with absolute value bounded by

$$
 \int_{a_n'}^x (x-y)|f_n^0(y)|\,dy\le C_4 e^{x/2}.
$$

Use the convolution with $-\sin(k_n(x-y))/k_n$ and Cauchy–Schwarz
with $\int_{-\infty}^x(x-y)^2Re^y\,dy=2Re^x$. This solution has
bounded $L^2(dx)$ norm. The remaining solution is an exact linear
combination of $\sin(k_n x)$ and $\cos(k_n x)$. Thus on this interval
the trace $g_n$ lies within uniformly bounded $L^2(dx)$ distance of
that two-dimensional span.

The left exterior $x<l_n$ is bounded as before. Between $l_n$ and
$a_n'$ only a fixed length remains. Near this left endpoint the
sine term of (3) is bounded by the distance to the extended left
endpoint times a fixed constant. The remainder vanishes at that
extended endpoint and has a bounded derivative norm. This bounds
the trace on the remaining segment. On $x>0$ the physical norm
suffices. Finally
$\langle u_n,V_n'u_n\rangle=\|(I-\Pi_n)\sqrt{V_n}u_n\|^2$.
The potential measure is $4\pi\kappa\,dx$ for $g_n$ on the selected
interval and at most that outside. Orthogonal projection does at
least as well as the constructed linear combination. $\square$

## Arbitrary time grids

**Theorem 3.** Use any positive grids of a bounded elapsed inverse
energy interval with maximum step $m_n\to0$, and any
$1/2\le\theta_j\le1$. For prepared data the corrected products
converge strongly in common energy coordinates to $e^{-z S H}$
uniformly on all prefixes, with no relative rate between the core
and time mesh. The uncorrected products also have this conclusion
under the sufficient condition $L_n^3\sum_j s_j^2\to0$.
This is a fixed interval statement with the given energy units.

*Proof.* Suppress the row label on increments. For either scheme
write $V^\circ$ for its remaining attraction and
$t^\circ=q_n+V^\circ$ for the form used on increments.
The [two energy identities](screened-time-slices.md#real-time)
give for initial energy at most $E_0$,

$$
 \sum_j V^\circ[d_j]\le E_0,\qquad
 \max_j\|d_j\|^2\le m_n E_0,\qquad
 q_n[u_j]\le E_0 .
$$

Test (5) on $v_n=M_n f$, so $q_n(v_n,u)=\langle f,u\rangle$.
On a prefix of total duration $S$, the absolute residual in the
integrated equation is bounded by

$$
 \begin{aligned}
 \left|\sum_j z s_j\theta_j t^\circ(v_n,d_j)\right|
 &\le S\|f\|\sqrt{m_n E_0}
 +\left(E_0 V^\circ[v_n]\sum_j s_j^2\right)^{1/2}.
 \end{aligned} \tag{11}
$$

The first term uses the norm of the jumps. The second uses
Cauchy–Schwarz in the remaining interaction. Equation (10) bounds
its coefficient in the corrected case. For the uncorrected case
(2) bounds $V_n[v_n]$ by $O(L_n^3)\|f\|^2$.
Both errors tend to zero in the specified regimes.

For completeness let $u_j=P_n w_j$. The $w_j$ are uniformly bounded.
The left endpoint pairing in the integrated equation is
$\langle M_n f,P_n w_j\rangle$. These tests converge in norm to
$P^3 f$ in the common coordinates, a dense set.
The summed right side has a uniform Lipschitz bound in elapsed
time apart from the vanishing errors (11). Diagonal weak compactness
on a countable dense set gives uniform weak convergence along a
subsequence, with the same limit for both endpoint conventions.
For $u=Pw$ the limiting equation is

$$
 \langle M f,u(S)-u(0)\rangle
       =-z\int_0^S\langle f,u(t)\rangle\,dt .
$$

Bounded spectral projections of $H$ identify
$u(S)=e^{-z S H}u(0)$ and hence $w(S)=e^{-z S H}w(0)$.
Every subsequence has the same limit. For real time equality of
the limiting energy norms and contraction imply strong convergence.
For heat time the summed energy identity retains
$2\sum_j\|d_j\|^2/s_j$, the integrated squared derivative of the
physical linear interpolants times two. Lower semicontinuity up
to any converging sequence of endpoints and
$\|w(S)\|^2+2\int_0^S\|\dot u(t)\|^2dt=\|w(0)\|^2$
give matching upper and lower bounds on the energy norms.
Compactness of the time interval gives uniformity. $\square$

### Mass and screening in the corrected scheme

The same correction applies to (15) of the
[boundary note](critical-coulomb-boundary.md#returning-to-masses-and-screening).
Let the auxiliary massless Coulomb sequence have $b_n\to b>0$.
Choose $C$ large enough for uniform strict positivity of both
shifted Hamiltonians. Use the actual kinetic energy plus $C$ for
the free operator and the actual attraction for $V_n$ in (8).
Keep the same two functions (7), with the actual weight
$\sqrt{V_n}$. In (10) a state obtained by the physical resolvent
solves the auxiliary resolvent equation with right side
$f-Z_n u_n$, uniformly bounded since $Z_n$ is bounded.
On the exterior the actual potential is no greater than the
Coulomb potential. The best two-function approximation in its
weight therefore has the same bound. The nonradial estimate and
the inner core are unchanged. Norm-resolvent convergence of the
physical family and (11) prove the corrected conclusion.
This extension does not require the massive pole overlaps to
have the massless formula.

## Consequence for STATE

The moving-domain time limit at a retained Coulomb pole is reached
for the corrected rule. The uncorrected equal-grid law has a sharp
scale test and a calculable extra boundary term. The same cubic
logarithm controls static tuning of the pole. These are results
inside the supplied wave law. They support the standing action
question without selecting a binding energy or deriving the
positive-energy generator from Newtonian trajectories.
The explicit correction treats the time approximation only. It
provides no physical argument for adding dissipation to the
continuum theory.
