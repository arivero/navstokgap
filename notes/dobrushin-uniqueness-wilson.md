# Dobrushin's Wilson criterion: an explicit strong-coupling gap at $g^2>444$ and an open block test

At every finite Wilson coupling, even outside the Dobrushin region,
a signed sum of elementary spatial plaquettes in $SU(2)$ or $SU(3)$
retains conditional variance after another time slice is fixed.
Section 5 proves a lower bound uniform in volume and slice separation
in the squared coefficient norm, and gives the sharp single-link
constant for one $SU(2)$ plaquette. On the released periodic rows a
matching upper bound gives uniform relative loss for every fixed number
of plaquettes. For the entire span the upper bound reduces to the
homogeneous susceptibility of one spatial orientation. On the scheduled
$SU(3)$ history, the normalized sharp slice loses all bounded thermal
energy-difference weight in the fixed-volume cutoff limit.

The finite-volume criteria of
[the finite-certificate treatment](mass-gap-conditional-theorem.md#what-a-finite-certificate-would-have-to-prove)
have a single-site ancestor, Dobrushin's uniqueness condition (Theory
Probab. Appl. 13 (1968) 197), and for the Wilson action it can be
checked by hand. The comparison below uses four-dimensional lattices
and spatial tori with sides at least four, as in the polymer note.
The conditional distribution of one link given all the
others is
$$d\mu_\ell(U\,|\,\omega)\ \propto\ \exp\Big[\frac{\beta_W}{N}\operatorname{Re}\operatorname{tr}\big(U\,M_\ell(\omega)\big)\Big]d\mu(U),
\qquad M_\ell=\sum_{p\ni\ell}S_p ,$$
the sum of the six staples of $\ell$ in four dimensions. Changing one
neighbouring link changes one staple, and the resulting total-variation
distance between the two conditional distributions is at most
$e^{4\beta_W}-1$, independently of $N$. Each link has $18$ neighbours
that share a plaquette with it, so Dobrushin's coefficient is
$$\alpha=\sup_\ell\sum_{\ell'}\rho_{\ell\ell'}\ \le\ 18\big(e^{4\beta_W}-1\big),$$
and the condition $\alpha<1$ holds for $\beta_W<\tfrac14\log\tfrac{19}{18}\simeq0.01352$,
that is
$$g^2>\frac{8N}{\log(19/18)};\qquad
g^2>148N=444\quad(SU(3))\ \text{is a sufficient rounded bound}.$$
Dobrushin's theorem gives a unique Gibbs state, Künsch's theorem
(Commun. Math. Phys. 84 (1982) 207) gives exponential decay of all
truncated correlations at rate $\log(1/\alpha)$ per lattice unit, and
link reflection positivity turns the rate into a gap:
$$\Delta_W\ \ge\ \frac{\hbar c}{a}\log\frac{1}{18(e^{24/g^2}-1)}\ \simeq\ \frac{\hbar c}{a}\log\frac{g^2}{432}\qquad(g^2>444),$$
uniformly in the volume. This is a better threshold than the polymer
expansion's sufficient integer bound $1059$ ($1056$ is linearized).
Its rate grows like $\log(g^2/432)$, whereas the polymer rate grows
like $4\log(g^2/1056)$ at large $g^2$. The
block version of the same condition, the Dobrushin--Shlosman
constructive criterion (in *Statistical Physics and Dynamical Systems*,
Birkhäuser 1985, 347), replaces the single link by a box $V$ of links
and is expected to hold deeper into the intermediate region as $V$
grows; it is the quantity a finite verification would compute, and
Section 4 states it as a specification. The sources for this earlier
criterion were consulted at metadata level. Section 5 identifies the
specific Wilson and one-link passages it uses.

**Correction, 2026-10-02 (comparison rates).** The earlier table
printed the leading logarithms as rigorous lower bounds. The exact
exponential-activity rates are given in the corrected table in §3;
the logarithms are asymptotic estimates. This also distinguishes the
exact single-link condition from its rounded sufficient threshold.

## 1. The one-link conditional distribution

Fix all links except $\ell$. The plaquettes containing $\ell$ are six in
four dimensions, and each contributes $\operatorname{Re}\operatorname{tr}(U_\ell S_p)$
with $S_p\in SU(N)$ the product of the other three links of $p$ in the
appropriate order. Hence the conditional density is
$e^{f_\omega(U)}$ with $f_\omega(U)=(\beta_W/N)\operatorname{Re}\operatorname{tr}(UM_\ell)$,
$M_\ell=\sum_{p\ni\ell}S_p$, normalized by
$Z(\omega)=\int e^{f_\omega}d\mu$. Gauge invariance of the interaction
is visible in the fact that a gauge transformation at an endpoint of
$\ell$ rotates $M_\ell$ and the Haar measure absorbs it; nothing more
is needed.

## 2. The Dobrushin coefficient

**Lemma 1.** For probability densities $p\propto e^f$, $q\propto e^{f'}$
with respect to the same measure, $\|p-q\|_{\rm TV}\le e^{\operatorname{osc}(f-f')}-1$.

*Proof.* $p/q=e^{f-f'}Z_{f'}/Z_f\le e^{\sup(f-f')}e^{\sup(f'-f)}=e^{\operatorname{osc}(f-f')}$,
so $p-q\le(e^{\operatorname{osc}}-1)q$ and
$\|p-q\|_{\rm TV}=\int(p-q)_+\le e^{\operatorname{osc}}-1$. $\square$

**Lemma 2.** If $\omega,\omega'$ differ only at a link $\ell'$ sharing a
plaquette with $\ell$, then
$\operatorname{osc}_U(f_\omega-f_{\omega'})\le4\beta_W$.

*Proof.* One staple changes, $M_\ell-M_\ell'=S_p-S_p'$ with
$S_p,S_p'\in SU(N)$, so
$|f_\omega(U)-f_{\omega'}(U)|=(\beta_W/N)|\operatorname{Re}\operatorname{tr}(U(S_p-S_p'))|\le(\beta_W/N)\|S_p-S_p'\|_1\le(\beta_W/N)\cdot2N$,
the trace norm of a difference of two unitaries being at most $2N$;
the oscillation is at most twice the supremum. $\square$

If $\ell'$ shares no plaquette with $\ell$, the conditional distribution
at $\ell$ does not depend on it. Each link lies in six plaquettes with
three further links each, and the six plaquettes share no link besides
$\ell$, so there are exactly $18$ links $\ell'$ with
$\rho_{\ell\ell'}\ne0$. Hence
$$\alpha=\sup_\ell\sum_{\ell'}\rho_{\ell\ell'}\le18\big(e^{4\beta_W}-1\big),$$
and the upper bound on $\alpha$ is strictly below one precisely when
$\beta_W<\tfrac14\log(19/18)$. The reported $0.01352$ and $148N$ are
rounded figures; $g^2>148N$ is sufficient since
$\log(19/18)>2/37$.

## 3. From the condition to the gap

Dobrushin's theorem: $\alpha<1$ implies a unique Gibbs state on
$\mathbb Z^4$ and on every torus. The covariance estimate of Föllmer
(J. Funct. Anal. 46 (1982) 387; Künsch, loc. cit., for the decay
statements): under $\alpha<1$, for local observables $F,G$,
$$|\langle F;G\rangle|\ \le\ \sum_{\ell\in\operatorname{supp}F,\ \ell'\in\operatorname{supp}G}\delta_\ell F\,\big[(1-\rho)^{-1}\big]_{\ell\ell'}\,\delta_{\ell'}G ,$$
with $\delta_\ell F$ the oscillation of $F$ in the link $\ell$, and
since $\rho^n_{\ell\ell'}$ vanishes unless the link distance is at most
$n$ lattice units, $[(1-\rho)^{-1}]_{\ell\ell'}\le\alpha^{d(\ell,\ell')}/(1-\alpha)$.
Truncated correlations at time separation $T$ therefore decay at least
like $\alpha^{T/a}$, rate $m=\log(1/\alpha)/a$. The Wilson transfer
matrix is positive by link reflection positivity, and for a local $A$
orthogonal to the vacuum $\langle A,\mathcal T^nA\rangle\le C_A\alpha^n$
forces its spectral measure to vanish above $\alpha$, so on the cyclic
subspace of local observables
$$\Delta_W=-\frac{\hbar c}{a}\log\|\mathcal T|_{\Omega^\perp}\|\ \ge\ \frac{\hbar c}{a}\log\frac1\alpha
\ \ge\ \frac{\hbar c}{a}\log\frac{1}{18(e^{24/g^2}-1)}\qquad(SU(3)).$$

| route | rigorous threshold ($SU(3)$) | gap bound |
| --- | --- | --- |
| polymer expansion, all representations | $g^2\ge1059$ (sufficient integer bound) | $(\hbar c/a)\,4\log[1/(176(e^{6/g^2}-1))]$ |
| Dobrushin single-site condition | $g^2>24/\log(19/18)$; $g^2>444$ suffices | $(\hbar c/a)\,\log[1/(18(e^{24/g^2}-1))]$ |

The two are complementary: the Dobrushin route enters earlier, the
polymer route's rate is larger at sufficiently large coupling, rather
than throughout their overlap. For $U(1)$ the same
computation gives $g^2>148$ with $N=1$.

## 4. The block criterion, as a specification

A tempting block analogue uses the single-link marginal influence
$$\rho_V(x,y)=\sup_{\omega,\omega'\ \mathrm{differ\ only\ at}\ y}
\|\mu_V(\cdot\mid\omega)|_x-
\mu_V(\cdot\mid\omega')|_x\|_{\rm TV}$$
and tests $\sum_{x\in V,y\notin V}\rho_V(x,y)<|V|$.
For a link with an interior endpoint, gauge invariance makes its
marginal Haar for every exterior boundary, so this influence is zero.
A condition that only sees these marginals cannot certify the joint
mixing needed by the Wilson-transfer argument. This does not empty the
single-site criterion proved above: there all other links are conditioned
on and that interior gauge transformation is unavailable.

A usable block certificate must control the whole relevant invariant
joint marginal, including boundary-attached paths, not just selected
small Wilson loops. Applicability of a finite-size theorem, quantitative
slack, robustness in the generated-interaction norm and all-volume
uniformity are stated in the [canonical certificate treatment](mass-gap-conditional-theorem.md#what-a-finite-certificate-would-have-to-prove).
The often suggested sides $3$–$5$ or $10$–$30$ are trial estimates,
not certified necessary or sufficient sizes. Dobrushin–Shlosman's
finite-size results are source leads at metadata level here, not a
checked theorem for this proposed gauge-block test.

## 5. Variance retained inside a Wilson slab

For an elementary spatial plaquette of four-dimensional $SU(2)$, the
sharp lower bound on its variance with one link left free is
$r'(6\beta_W)\sim1/(24\beta_W^2)$. For both $SU(2)$ and $SU(3)$,
arbitrary signed sums of overlapping elementary plaquettes retain a
variance of order at least $(1+\beta_W)^{-2}$ times the squared
coefficient norm, even after fixing another time slice. These are
estimates on the original fine Wilson law at every finite coupling.

Write $w_p=\operatorname{Re}\operatorname{tr}(U_p)/N$,
$\beta=\beta_W$, and let $A,B$ be distinct time slices separated by
$\ell\ge a$. Require every spatial period to have at least four
lattice units. Use the stationary Wilson measure in infinite time, or a
periodic Wilson row with a time period of at least four lattice units
and distinct slices. We use only the six-plaquette
conditional law in §1. The public Wilson definition uses exactly this
real trace and product Haar density.
[PublicWilson, definitions of plaquette, energy and law](https://github.com/yang-mills-group/YM/blob/main/submissions/openai-20261028/submission/PublicWilson.lean)
(reading: definitions). In the stationary transfer setting, if
$f=f(A)$ is centered and $C_f(t)=\langle f,P_t f\rangle_\pi$, reversibility
and slab gluing give
$$
 C_f(0)-C_f(2\ell)=\mathbb E\operatorname{Var}(f(A)\mid B).
$$
The November 2026 manuscript *Vacuum-Immune Spectral Gap Criteria,
Two-Slab Wilson Gluing, and Low-Energy Hadronic Exhaustion in Constructive
Four-Dimensional Yang–Mills Theory*, §3.3, Proposition 3.3 (reading:
passage), compares the one-link conditional density to Haar to give
$e^{-12\beta}/4$ for a single $SU(2)$ plaquette.

### The sharp one-link constant for $SU(2)$

Write the free link as a unit quaternion $x$. Each plaquette containing
it has $w_p=x\cdot v_p$ with $v_p\in S^3$ fixed. The conditional density
is proportional to $\exp(h\cdot x)$ with $h=\beta\sum_{p\ni e}v_p$
and $t=|h|\le6\beta$. Its Haar partition function is
$Z(t)=2I_1(t)/t$ with $Z(0)=1$. Set $r=(\log Z)'=I_2/I_1$.
This Bessel ratio is the usual exact one-link mean.
[Link integral, Eq. (8), fundamental representation](https://arxiv.org/pdf/hep-lat/9303008#page=5)
(reading: passage). The Hessian of $\log Z(|h|)$ is the conditional
covariance of $x$. Its parallel and transverse eigenvalues are $r'(t)$
and $r(t)/t$, with common value $1/4$ at zero.

For $t>0$, $r'(t)>0$ is the variance of the coordinate along $h$.
The Bessel equation gives $Z''+3Z'/t=Z$, hence
$r'=1-r^2-3r/t$. The power series at zero gives
$r=t/4-t^3/96+O(t^5)$, so $r''<0$ near zero. At a first positive
zero of $r''$, differentiation of the Riccati equation twice gives
$$
 r'''=-2(r')^2+\frac{6}{t^2}\left(r'-\frac{r}{t}\right)<0 .
$$
Indeed $r'$ was strictly decreasing up to that point, so its endpoint
value lies below its average $r/t$. A first zero reached by $r''$ from
below requires $r'''\ge0$. This proves $r''<0$ throughout. Both
covariance eigenvalues are therefore at least $r'(6\beta)$.

The all-identity environment has $t=6\beta$ with $v_p$ along $h$,
and attains the stated one-link bound. At finite coupling every open
neighbourhood of this local environment has positive Wilson measure,
so the essential infimum is the same. Conditioning first outside the
one link and then on $B$ gives
$\operatorname{Var}(w_p\mid B)\ge r'(6\beta)$ almost surely.
Sharpness here concerns the more strongly conditioned variance.
The longitudinal Haar coordinate $X$ has density proportional to
$(1-X^2)^{1/2}$ on $[-1,1]$. After tilting, $s=t(1-X)$ has density
proportional to $e^{-s}s^{1/2}(2-s/t)^{1/2}$ on $[0,2t]$.
Dominated convergence through the second moment yields the variance
$3/2$ of the limiting gamma law. Thus $t^2r'(t)\to3/2$.

There is an immediate additive case. Suppose each selected plaquette
has a chosen link belonging to no other selected plaquette, and no
Wilson plaquette contains two chosen links. Conditional on the
remaining links the chosen variables are independent, and each summand
depends on just its own chosen link. For any real coefficients $c_p$ this
gives $\operatorname{Var}(\sum_p c_p w_p\mid B)\ge r'(6\beta)\sum_p c_p^2$.
The argument below allows all overlaps.

### Signed sums on $SU(2)$ and $SU(3)$

Let $F=\sum_p c_p w_p(A)$, counting each geometric elementary spatial
plaquette once. Opposite orientations have the same real trace, so
combine their coefficients first. Define
$$
 D_\beta=1+2\sqrt{6\beta}+(1+6\sqrt3)\beta,
 \qquad (d_2,m_2)=(3,2),\quad(d_3,m_3)=(8,1/6).
$$
Then, almost surely in $B$,
$$
 \operatorname{Var}(F\mid B)\ \ge \frac{m_N^2}{104\,d_N^4 D_\beta^2}\sum_p c_p^2 .
$$
Here $104$ is a volume-independent overlap bound. The constants for
this signed-sum estimate are conservative.

For each $p$ choose two opposite links $e,k$. Only $p$ contains both.
Use fixed invariant derivatives $X_i,Y_j$ on these links. For $SU(2)$
use left multiplication by the three imaginary quaternion units. For
$SU(3)$ use generators $iH_j$ for a Hilbert–Schmidt orthonormal basis
of traceless Hermitian matrices. All generator operator norms are at
most one. Put $h_{ij}=X_iY_j w_p$. We first show
$\sum_{ij} h_{ij}^2\ge m_N$ pointwise.

For $SU(2)$ the plaquette is $x\cdot Ry$ for the two link quaternions
and a fixed orthogonal $R$ determined by the remaining links. The
mixed derivatives are the scalar products of orthonormal tangent
frames at $x$ and $Ry$. The squared Frobenius norm is the trace of the
product of the two tangent projections, $2+(x\cdot Ry)^2$.

For $SU(3)$, cyclicity and transport of the two generators around the
plaquette identify the entries, up to independent orthogonal changes
of the two tangent bases and an overall sign, with
$\operatorname{Re}\operatorname{tr}(U_p H_i H_j)/3$.
Diagonalize $U_p$ with eigenvalues $z_j=e^{i\theta_j}$,
$z_1z_2z_3=1$. For each $j<k$, take the two basis generators with
Hermitian parts $(E_{jk}+E_{kj})/\sqrt2$ and
$-i(E_{jk}-E_{kj})/\sqrt2$, where $E_{jk}$ are the matrix units.
The four ordered pairs from these two generators contribute
$|z_j+\overline z_k|^2/18$ to the sum of squares. Adding the three
pairs gives $(3+\operatorname{Re}\operatorname{tr} U_p)/9$.
Writing $u=(\theta_1+\theta_2)/2$ and $v=(\theta_1-\theta_2)/2$,
the real trace is $2\cos u\cos v+2\cos^2u-1\ge-3/2$.
This proves the claimed $1/6$ lower bound using the off-diagonal
generators alone.

Let $S$ denote the Wilson log density terms involving either $e$ or
$k$, each incident plaquette counted once. With the other links fixed,
the pair has conditional density proportional to $e^S$ against Haar.
Use the local random variable
$$
 H_p=e^{-S}\sum_{i,j}X_iY_j(e^S h_{ij}).
$$
Haar integration by parts twice gives
$\mathbb E[H_p\mid\text{outside }e,k]=0$ and, conditionally on $B$,
$$
 \mathbb E[F H_p\mid B]
 =\mathbb E\!\left[\sum_{ij}h_{ij}X_iY_j F\mid B\right]
 =c_p\,\mathbb E\!\left[\sum_{ij}h_{ij}^2\mid B\right].
$$
This identity isolates the coefficient including its sign, even when
the other plaquettes use one of the chosen links.

For any one of these derivatives $X$, $|X^2S|\le6\beta$ since each
of six plaquettes contributes at most $\beta$. For $Z_X=XS$,
integration by parts with $Z_X$ and $Z_X^3$, with that link free,
bounds the conditional second and fourth moments by $6\beta$ and
$3(6\beta)^2$. Explicitly,
$\mathbb E Z_X^2=-\mathbb E X^2S$ and
$\mathbb E Z_X^4=-3\mathbb E[Z_X^2 X^2S]$ in this conditional law.
Averaging preserves both bounds given $B$. Each
$h_{ij},X_i h_{ij},Y_j h_{ij},X_iY_j h_{ij}$ is bounded by one,
by the generator norms and normalized trace. Only $p$ contributes to
$X_iY_j S$, so $|X_iY_j S|\le\beta$. The product rule and conditional
Cauchy–Schwarz now give
$$
 \big(\mathbb E[H_p^2\mid B]\big)^{1/2}\le d_N^2 D_\beta .
$$
The term with $Z_{X_i} Z_{Y_j}$ costs at most $6\sqrt3\,\beta$ in
conditional $L^2$ by the fourth moments.

If no chosen link of $q$ equals or shares a Wilson plaquette with
either chosen link of $p$, then $H_q$ is measurable outside $e,k$,
and $\mathbb E[H_pH_q\mid B]=0$. Each link of $p$ in its chosen pair
has at most twelve other links on the same slice sharing a plaquette
with it. Counting itself gives thirteen, and each such link lies in
four spatial plaquettes. Hence at most $2\cdot13\cdot4=104$ plaquettes
$q$, including $p$, can contribute in that row. Applying
$2|c_p c_q|\le c_p^2+c_q^2$ on the symmetric overlap relation gives
$$
 \mathbb E\!\left[\left(\sum_p c_p H_p\right)^2\mid B\right]
 \le104\,d_N^4D_\beta^2\sum_p c_p^2 .
$$
The conditional pairing of $F-\mathbb E[F\mid B]$ with this sum is at
least $m_N\sum_p c_p^2$. Conditional Cauchy–Schwarz proves the variance
bound.

### A matched upper bound for a local plaquette

Consider the actual periodic four-cubes of side $L=R/a$ in lattice
units, $4\mid L$, and set $V=L^4$, $d=\dim SU(N)$ and
$u_p=1-w_p$. Write $Z_L(b)=\int\exp(-b\sum_p u_p)\,dU$ with
normalized product Haar measure. For $b=\beta\ge1$ assume only
$H=\sup (\log\beta)/L<\infty$. This holds uniformly on the released
rows since $R\ge4$ and the bare Wilson coefficient is bounded above
by a fixed multiple of $1+\log(1/a)$. We use the coupling band and the
reflection inequalities of the November pure-gauge manuscript.
[Coupling band, §§6 and 16, and Wilson reflection forms, §23.2](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf)
(reading: passages). Factorized partition bounds and multireflection
for Wilson plaquette sources are established methods. Here the source
couples to the real plaquette action on these finite periodic rows.
[Faria da Veiga and O'Carroll, Theorems 1–4](https://arxiv.org/pdf/2205.07376)
(reading: theorem and proof passages).

Take constants $0<h\le1\le b_0$ depending only on the group such that
for every $\beta\ge1$,
$$
 \mu\{\|1-U\|_{\rm op}\le\beta^{-1/2}\}\ge h\beta^{-d/2},
 \qquad \int e^{-(\beta/2)(1-\operatorname{Re}\operatorname{tr} U/N)}
 \,dU\le b_0\beta^{-d/2}.
$$
The first follows from a Haar chart at the identity. For the second,
the identity is the unique zero and the action there has positive
quadratic part $\operatorname{tr}(X^*X)/(2N)$ in exponential coordinates.
The complement of a fixed chart costs exponentially in $\beta$.

Fix a maximal tree to the identity by successive vertex gauge changes.
Haar invariance leaves $4V-(V-1)=3V+1$ independent Haar integration
variables before the action is imposed. Restrict each to the ball above.
The plaquette products obey $\|1-U_p\|_{\rm op}\le4/\sqrt\beta$, hence
$u_p=\|1-U_p\|_{\rm HS}^2/(2N)\le8/\beta$. The six plaquettes per site
give $Z_L(\beta)\ge e^{-48V}(h\beta^{-d/2})^{3V+1}$.
For an upper bound on $Z_L(\beta/2)$ keep only the temporal plaquettes
between time slices $t$ and $t+1$ for $0\le t<L-1$. Fix the temporal
links. Integrate the spatial links successively from slice $L-1$ down
to slice 1. Each link at the currently last slice occurs in just one
remaining plaquette and contributes the one-link integral above. Thus
$Z_L(\beta/2)\le (b_0\beta^{-d/2})^{3(L-1)L^3}$. In particular
$$
 V^{-1}\log[Z_L(\beta/2)/Z_L(\beta)]\le
 48+3\log b_0-4\log h+2dH=:J.
$$
The unmatched power of $\beta$ in the ratio is $d(3L^3+1)/2$.
Keeping this boundary term is important when both limits vary.

Tile by side-two cells with site seams. In the initial cell $[0,2]^4$
take the plaquette with both in-plane coordinates running from 0 to 1
and the two other coordinates equal to 1. Reflections put one distinct
plaquette center in each of the $V/16$ cells. Some links lie in a cell
face. For site seams the positive-half observable may include these
transverse seam links: conditional on the links in both antipodal seams,
the two half densities are reflected copies and the remaining seam
weight is positive. Thus the usual repeated reflection Cauchy–Schwarz
inequality, (23.10), applies to these closed-cell observables as well.
Using $e^{\beta u_p/2}$ in one cell and 1 elsewhere gives
$$
 \mathbb E e^{\beta u_p/2}
 \le \left(\mathbb E e^{(\beta/2)\sum_{\rm copies}u_q}\right)^{16/V}
 \le [Z_L(\beta/2)/Z_L(\beta)]^{16/V}\le e^{16J}.
$$
Since $x^2\le2e^x$ for $x\ge0$, each plaquette obeys
$\operatorname{Var}(w_p)\le8e^{16J}\beta^{-2}$. With
$K_0=32e^{16J}$ the upper bound is $K_0/(1+\beta)^2$,
also for $0\le\beta<1$ by boundedness. For $m$ nonzero coefficients,
Cauchy–Schwarz gives
$\operatorname{Var}(F)\le mK_0(1+\beta)^{-2}\sum_p c_p^2$.
Combined with the conditional lower bound, every sum with at most a
fixed $m$ retains a common positive fraction of its full variance
after conditioning on the other slice. This holds at every admitted
slice separation and keeps the physical units of either variance under
any common multiplicative normalization of $F$.

### All spatial momenta reduce to one homogeneous susceptibility

On a time slice let $C$ be the covariance matrix in the coefficients of
the three elementary spatial plaquette orientations, with each based
at its lower lattice corner. For $v=L^3$, define the single-orientation
susceptibility
$$
 \chi_L(\beta)=v^{-1}\operatorname{Var}\!\left(\sum_x w_{12}(x)\right).
$$
On every such cubic Wilson torus,
$$
 \chi_L(\beta)\ \le\ \|C\|_{2\to2}\ \le\ 3\chi_L(\beta).
$$
Indeed translation diagonalizes $C$ into positive semidefinite
three-by-three matrices $S(k)$. With the unitary Fourier transform,
$S_{\sigma\sigma}(k)$ is the variance of
$v^{-1/2}\sum_x e^{ik\cdot x}w_\sigma(x)$, using squared modulus
for complex variables. Fix one orientation $\sigma$, one axis $j$
and the two transverse momenta. On each plane of base sites
$x_j=s$, form the transverse Fourier sum $A_s$ of the **centered**
plaquettes, with factor $1/L$. For separation $1\le r\le L/2$
the midpoint between the two plaquette centers along $j$ is a site
or a link seam. Reflection sends the whole plane sum at $s$ to the
conjugate plane sum at $s+r$; reversing an in-plane orientation
preserves the real trace. The supports fit in the two closed halves.
At $r=1$ an in-plane plaquette can touch the shared site seam, where
the preceding conditioning argument applies. Link seams separate the
two supports strictly. Reflection positivity therefore gives
$\mathbb E[\overline{A_s}A_{s+r}]\ge0$. At zero separation this
is a squared norm and periodic reflection covers the other separations.
Consequently replacing $k_j$ by zero can only increase the diagonal
structure factor, since its Fourier series in $k_j$ has these
nonnegative coefficients. Applying this comparison in all three
directions gives $S_{\sigma\sigma}(k)\le S_{\sigma\sigma}(0)=\chi_L$,
where cubic symmetry gives the last equality. The largest eigenvalue
is bounded by the trace. The normalized constant coefficient vector
of orientation 12 attains the lower comparison.

Thus the matched covariance estimate on **all** signed coefficients
is equivalent, within a factor three, to bounding
$(1+\beta)^2\chi_L(\beta)$ uniformly. For a finite-row source $z$
coupled to $\sum_x w_{12}(x)$ on this single time slice,
$\chi_L=v^{-1}\partial_z^2\log Z_L(\beta,z)|_{z=0}$.
This source derivative keeps fixed the other slices and orientations
in the action. A derivative with respect to the common bare
coupling sums insertions over all six orientations and all times.

There is an exact distinction between the isotropic response and a
coupling average. Write $U=\sum_x(1-w_{12}(x,0))$ and tilt the Wilson
density by $e^{-zU}$. Since $-\partial_z\mathbb E_z U=\operatorname{Var}_z U$,
translation invariance within the slice and the local moment bound give
$$
 \int_0^b L^{-3}\operatorname{Var}_z U\,dz
 =L^{-3}(\mathbb E_0 U-\mathbb E_b U)
 \le \mathbb E_0(1-w_p)\le C/(1+\beta),\qquad b>0.
$$
This controls an integral over surface couplings. A pointwise bound
at the isotropic $z=0$ still requires control there.

One can also specify a large subspace already controlled without this
susceptibility. Since $\operatorname{tr} C\le3vK_0/(1+\beta)^2$,
the spectral subspace of $C$ up to $K_0/[\delta(1+\beta)^2]$ has
dimension at least $(1-\delta)3v$ for each fixed $0<\delta<1$.
On it the conditional lower estimate gives a uniform relative loss.
The projection is defined by the actual equal-time covariance. It
provides no lower bound for the overlap with a fixed physical word.
For a sharp test of the remaining distinction consider abstract
centered variables $(Y+Y_x)/(1+\beta)$ with independent unit-variance
$Y,Y_x$. They meet a matched local variance bound and retain independent
variance even conditional on $Y$, while their homogeneous susceptibility
grows as $(1+v)/(1+\beta)^2$. This tests the inference from local
bounds alone; the Wilson homogeneous response is a dynamical question.

Even a uniform homogeneous bound would concern one observation on one
slice. Elementary plaquettes need not span the physical word space or
remain in their span under the transfer. Exponential contraction at
fixed physical lag on the matched words and surviving excited weight
remain distinct requirements.
[Two-seam time increments for matched words](mass-gap-obligations-lattice.md#time-increments-conditioned-on-the-two-site-seams).

### Spectral weight of a sharp slice after cutoff removal

Fix a periodic $SU(3)$ Wilson history scheduled for the source estimates
of §§21–23 of the November construction, including the strengthened
norms, support exponents and pre-block delays for the finite stencil
family below. Use its admitted periods, divisible tilings, blocking
offsets and fitting placements throughout. Write $a=a_N$, $s_N=\log a_N^{-1}$ and $L=R/a$, where
$R$ is the physical period in the reference units $a_0=1$. At fixed
$R$ and fixed positive temporal separation, every centered linear
combination of elementary spatial plaquettes loses its normalized
correlation in the cutoff limit, uniformly over its coefficients. In
particular its normalized finite-period thermal weight in any bounded
range of energy differences vanishes. The statement includes the
homogeneous plaquette sum.

**The bare cylinder at fixed separation.** For every $d_0>0$ and
$\epsilon>0$, any two elementary plaquettes whose anchors have periodic
distance at least $d_0$ in the maximum norm satisfy
$$
 |\operatorname{Cov}_{N,R}(w_p,w_q)|\le C_{d_0,\epsilon}\,a^{8-\epsilon}
 \tag{1}
$$
on the fine tail, uniformly in admitted $R$. We derive this estimate on
the finite Wilson laws from the source estimates of the November
manuscript. In particular the unscaled bare trace does not need to be one
of its reference-normalized fields.

Use the engineering horizon $D=4$ and insert the literal stencil
$O_N=a^{-4}(w_p-1)$. In the source encoding of (21.9) its top
coefficient is $a^4O_N=w_p-1$. Its supremum on the full group and its
fixed-order derivative norms on its four links are bounded. The smooth
radial jet is the one defined by (21.1). Write $F_0$ for the regular top coefficient on its literal stencil
$Y$, $Y_s$ for the canonical stencil at the same origin and
$P=\operatorname{Jet}F_0$. On the good union the **whole** regular
remainder is $F_0-\operatorname{rep}(P)$. The projected Taylor
estimate and representative bounds (21.2)–(21.3), with the fixed
support enlargement, bound its weighted norm. Formula (21.21) gives
three further terms. With $G=1_{G_Y}$ and $G_s=1_{G_{Y_s}}$ these
are $G(1-G_s)F_0$, $-G_s(1-G)\operatorname{rep}(P)$ and
$-(1-G_s)[P]_0$ from extracting the global unit. The original
bad-stencil complement $(1-G)F_0$ must also be retained. Each such
attachment requires an actual old flag. Merge with the old forced
components with exact coverage and their original disjointness
constraints. The initial old hit costs at most $w_N$ in the strengthened
exponent, and the forced norm divides once by $\kappa_N=\sqrt{w_N}$.
The remaining fixed chart, derivative, support and cover factors
are bounded by $\exp(o(s_N))$ by the source schedule. Together with
the jet coordinates this proves a complete top singleton budget
$B_N=\exp(o(s_N))$ uniformly in admitted $R$ for the finite orientation
orbit. The joint packing (22.14) **assumes** the singleton bound.
Here its full-group and good-set cylinder bounds follow from the
bounded fixed stencil derivatives, with the scheduled fixed source
power and delays. Packing can now initialize the replicated arrays.
Exact singleton
units are kept separately. [November construction, §§3.2 and 21.1,
(21.9), (21.21), (22.5) and (22.14), pp. 15–17, 223–229, 239–240,
248 and 253–254](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf)
(reading: definitions and source-estimate passages).

Every nonconstant color-invariant jet through weight four has weight
four. A single curvature or covariant derivative of curvature has no
invariant linear functional on $\mathfrak{su}(3)$, while two curvature
factors have total weight at least four. Thus the diagonal entries
$L_m^{D-n_\alpha}$ in (21.8) equal one on the nonunit quotient. The
unit transfers exactly. For $Y_m=|c_{m,\ne0}|+r_m$, the quotient and
remainder inequalities (21.10) give, with the constants of (22.1),
$$
    Y_{m-1}\le (2C_{J_m}+3)Y_m.
$$
The logarithms of these successive factors are $o(\log L_m)$ on the
fine tail by (22.1) and $J_m\to\infty$. Hence at the fixed reference
$m_4$ the nonunit coordinates $v_\perp$ of this insertion are
$\exp(o(s_N))$. The full unit coordinate is allowed to be larger.
Match all these coordinates, including the unit, with the canonical
primary from Lemma 22.2. It equals a constant plus the finite linear
combination of the fixed basis primaries with coefficients $v_\perp$.
The signed difference from $O_N$ is a fixed-stencil discrepancy.
Lemma 22.3 uses the complete budget of the original insertion. At the initial scale (22.6) bounds the coordinate difference and the
full discrepancy norm by $4(1+K_{J_N})B_N$. In particular the
comparator's initial coordinates are controlled by the original ones
and this difference even if its terminal unit is large. The
discrepancy envelope controls the unit difference as well as the nonunit part and the
remainder. The fixed-stencil example following (23.15) supplies, for
the actual signed cylinder, its cell-seminorm bound
$C_B B_N\exp[-\gamma s_N+o(s_N)]$, for any fixed $0<\gamma<2/5$
and a fixed fitting reflection-cell side $B$. Each basis primary has
bounded seminorm there by Lemma 23.2. Subtracting the matched constant,
the resulting $O_N-b_{N,R}$ has cell seminorm $\exp(o(s_N))$.
Use one origin offset and one resulting subtraction for the whole
translate family on that row, transforming the entire stencil and
hierarchy only by the prescribed symmetries.
[November construction, (21.8)–(21.10), (22.1)–(22.6) and (23.12)–(23.15),
pp. 227–229, 246–250 and 262–265](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf)
(reading: theorem and placement proofs).

Choose a fixed admitted hierarchy side $B<d_0/8$. Translate the tiling so both
stencils lie in distinct cells with fixed interior margins. The
whole-stencil bracketing in §23.2 keeps the calibration and coefficients
unchanged at translated positions. In the proof each endpoint array
contains all $(R/B)^4$ reflected copies. Its stop $u$ is fixed, with
$B/a_u$ large enough for the $M_u^2$ separation and the bracketing
margin. The replication root reduces its exponential volume cost to
the fixed number $(B/a_u)^4$ of stop sites per cell. All orientation
and conjugation images on the finite list obey this bound. Applying
(23.10) to the two cells, and separately to each one-point function,
bounds their connected correlation by twice the product of the two
seminorms. Multiplying back $a^4$ on each leg proves (1).

**The sharp-time spectral test.** Let $F=\sum_p c_p(w_p-\omega w_p)$ on
one slice, with real coefficients and $F\ne0$. Let $C_F(r)$ be its
periodic two-time expectation at $r$ lattice steps, $C_F(0)=\omega F^2$.
There are $3L^3$ coefficient positions. For
$d_0\le ar\le R-d_0$, (1), Cauchy–Schwarz on the coefficient list and
the signed-sum lower bound above give
$$
 0\le {C_F(r)\over C_F(0)}
  \le C_{d_0,\epsilon}(1+\beta)^2 R^3 a^{5-\epsilon}.
 \tag{2}
$$
The coupling band gives $\beta=O(1+s_N)$. At every fixed admitted
$R$, (2) tends to zero uniformly in $F$ and in the indicated times.
Taking the allowed volume subsequence after this limit preserves zero.
The same estimate holds in a joint limit whenever its right side tends
to zero. On two antipodal site seams with $F$ a fixed physical distance
inside one half, the conditional prediction from both seams has squared
norm $C_F(r)$ at the reflected separation. Thus its variance relative
to the sharp-slice variance tends to zero.

For the spectral interpretation let $t_i>0$ be the nonzero
eigenvalues of the physical Wilson transfer on this finite torus. For $0<r<L$ the
positive trace formula gives
$$
 C_F(r)={1\over Z}\sum_{i,j}t_i^{L-r} t_j^r |F_{ij}|^2,
 \qquad Z=\sum_i t_i^L .
$$
Zero eigenvalues at the outgoing slot contribute only to $C_F(0)$.
For $t_i t_j>0$ put
$D_{ij}=-(\hbar c/a)\log(t_j/t_i)$. Normalizing the weights
$t_i^L |F_{ij}|^2$ by $Z C_F(0)$, their fraction with $|D_{ij}|\le E$
is at most $e^{arE/(\hbar c)} C_F(r)/C_F(0)$. Take $ar$ tending to
any fixed interior separation. The fraction tends to zero. This uses
finite-period thermal energy differences; no identification of these
with the spectrum in a selected infinite-volume vacuum is required.
[November construction, §23.3, pp. 265–267](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf)
(reading: Wilson kernel and positive trace).

The same calculation tests the projection on matched words directly.
Let $A_N$ be a product of finitely many fixed-reference primaries at
mutually separated positions a fixed physical distance from the slice.
Compact smearing of these positions with fixed separation and bounded
total absolute test weight is allowed. Choose one cell side below all
the required separations. Bound the centered bare insertion as in (1)
and the other filled cells by Lemma 23.2. The two terms in the
covariance give $|\operatorname{Cov}(w_p,A_N)|\le
C_{A,\epsilon}a^{4-\epsilon}$ uniformly over $p$ on the slice. If
$\mathcal P_N$ is the span of its centered elementary spatial traces
in $L^2(\omega_{N,R})$, then
$$
 \|\operatorname{proj}_{\mathcal P_N}(A_N-\omega A_N)\|_2
 \le C_{A,\epsilon}(1+\beta)R^{3/2}a^{5/2-\epsilon}.
$$
Indeed test against every $F/\sqrt{C_F(0)}$ and use
$\sum_p|c_p|\le (3L^3)^{1/2}(\sum_p|c_p|^2)^{1/2}$. The projection
vanishes at each fixed $R$. For the literal surface source $z\sum_x
w_{12}(x,0)$, the response of the same word at $z=0$ is bounded by
$C_{A,\epsilon}R^3 a^{1-\epsilon}$, since each of its $L^3$
covariances obeys the single-insertion estimate. This derivative is on
the original isotropic row. Controlling a finite surface tilt would
require estimates away from $z=0$ as well.

For example, smear translates of this same sharp-slice normalized $F$
in time with $a\sum_r h(ar)F(r)/\sqrt{C_F(0)}$ and a fixed bounded
continuous $h$ on the physical time circle. Its variance tends to
zero. The part of the double time sum at periodic distance less than
$d_0$ is bounded by $O_h(Rd_0+Ra)$ using $|C_F(r)|\le C_F(0)$. The
complement tends to zero by (2), after which $d_0\downarrow0$.
Smearing a separately field-strength-normalized operator or padding a
vector in positive time and renormalizing its remaining norm defines
a different test. Such tests can retain physical weight and remain
available for the matched-word criterion.

### Fixed microscopic Wilson words on a slice

The compact-energy weight estimate extends to translated finite
microscopic Wilson words, including overlapping words and signed sums.
Fix a spatial diameter $D_0$ in **lattice units** and a finite set of
$SU(3)$ link representations, closed under conjugation. Take all
nonconstant gauge-invariant product-Haar orthonormal spin networks
whose link support has that diameter or smaller and uses those
representations. In this basis a spin network is a product of the
edge representation matrices contracted by gauge-invariant tensors at
the vertices. Schur orthogonality on the links and orthonormal vertex
tensors give the product-Haar orthonormality. Count each basis member
once, including multiplicities. There are at most $c_0 L^3$ of them
on a slice; only finitely many local patterns occur before translation.
Fixed trace polynomials of bounded support are included after their
finite matrix-coefficient decompositions. Assume $L$ large enough to
fit the fixed neighborhoods below.

For $F=\sum_p c_p\Psi_p$, adding or removing constants at will, there
are constants $b>0$, $m<\infty$ depending only on the chosen local
patterns such that on the finite Wilson law
$$
  \operatorname{Var}(F\mid Y)\ge b(1+\beta)^{-m}\sum_p |c_p|^2
  \quad\hbox{almost surely}.
  \tag{3}
$$
Here $Y$ can be any information on other slices that leaves the
chosen spatial links free. The constants for elementary plaquettes
proved earlier have the sharper exponent two.

For the local estimate take a fixed box $B$ of spatial links. Conditional
on its complement the Wilson log density has Lipschitz bound $b_B\beta$ in
product group coordinates: only a fixed number of plaquettes meet $B$.
On a ball of radius $h=h_0/(1+\beta)$ about any maximizer, the density
against probability Haar is at least $e^{-b_B h_0}$. Indeed, the unnormalized density on the ball is at least this fraction of its maximum, and its normalizing integral against probability Haar is at most that maximum. All restrictions of our
chosen words to this box, with the other variables fixed, lie in a
finite-dimensional, left-translation-invariant space $E_B$ of analytic
matrix coefficients, including the constants. The following local norm
bound holds for this whole space:
$$
 \int_{B_h(g)} |f|^2\,dU\ge c_B h^{d_B+2k}\|f\|_{L^2(dU)}^2,
 \qquad f\in E_B,\quad 0<h\le h_0,
$$
where $d_B=8|B|$. Indeed the degree-$k$ jet at the identity is
injective for some finite $k$: the descending kernels have zero
intersection by analyticity and connectedness. On the fixed unit ball
in exponential coordinates the $L^2$ norm of a degree-$k$ polynomial
controls its coefficient norm. After scaling the coordinates by $h$,
the Taylor polynomial therefore has norm at least $c h^k\|f\|_2$.
The Taylor remainder is at most $C h^{k+1}\|f\|_2$ by finite
dimensionality. Shrink $h_0$, use the positive bounded Haar chart
density and translate the ball. Applying the inequality to $f-z$ and
minimizing over constants $z$ bounds its conditional Wilson variance
below by $c(1+\beta)^{-d_B-2k}$ times its product-Haar variance.

For every chosen basis member $p$, take a box $B_p$ containing its
support and every allowed word support that shares one or more of
its links. Its size depends only on $D_0$. Color the indices with a
bounded number of colors so that boxes of one color are disjoint and
neither an action plaquette nor any allowed word meets two of them.
The conflict graph has bounded degree by finite range and the finite
number of patterns per site. Choose one color carrying at least the
reciprocal color count of $\sum|c_p|^2$. Given the links outside its
boxes, the Wilson laws on the boxes factor. Every term of $F$ touches
at most one, so the conditional variance is a sum. In the $B_p$ Haar
law the inner product of the box-dependent part with $\Psi_p$ is
exactly $c_p$. A different word sharing a link of $p$ lies wholly in
$B_p$ and is orthogonal there. A word disjoint from those links is
independent of the entire nonconstant $\Psi_p$ in Haar measure.
Bessel's inequality and the box comparison give (3), first conditional
on the full exterior and then given $Y$.

For the spectral application, fix the source schedule for the chosen
finite list and its symmetry images, including the derivative orders,
support exponents, common origin matching and cell margins in the
preceding fixed-stencil argument. Each basis label is a fixed finite
matrix-coefficient contraction; on its fixed compact stencil its
supremum is finite. For any one group derivative of order $j$, the
norm grows at most as $C^j$ for these finite representations in
invariant coordinates. Use the complete regular and flagged source
initialization of (21.21) and (22.14) with this list. The conclusion
below applies when the complete top budgets are $\exp(o(s_N))$ and
the copied stencils fit as in (23.15). Those are conditions on the
chosen hierarchy; the box-variance inequality (3) needs none of them.
Under these hypotheses the weight-four argument gives the same
fixed-physical-separation bound for each of the finitely many
pattern pairs, with a common constant from their finite maximum.
The coefficient count and (3) replace the sharp-plaquette estimates in
(2) by
$$
  0\le C_F(r)/C_F(0)\le C_{D_0,\epsilon}(1+\beta)^m R^3 a^{5-\epsilon}
  \quad (d_0\le ar\le R-d_0).
$$
The fixed power of the logarithmically growing $\beta$ disappears
in every fixed-period cutoff limit. The corresponding matched-word
projection bound has the factor $(1+\beta)^{m/2}$ and also tends to
zero. The radius and the link representations are fixed before cutoff
removal. Words on a fixed **physical** spatial grid or functions on a
finite time slab can have increasing microscopic support and fall
outside this result.

### Which separations could dominate the homogeneous response?

One useful reduction from a second calculation is conditional. At fixed
physical period $R$, let $r$ be spatial separation in fine lattice steps.
Suppose that, for every fixed $0<\delta<1$ and some fixed $q>3$, one has
$|\operatorname{Cov}(w_0,w_x)|\le C_{\delta,q} r^{-q}$ throughout
$a^{-\delta}\le r\le a^{-1}$, with a constant uniform along the cutoff
tail. The number of lattice sites per shell is $O(r^2)$, so that range
contributes $O_{\delta,q}(a^{\delta(q-3)})$ to the homogeneous
susceptibility. Larger separations cost $O_\epsilon(R^3 a^{5-\epsilon})$
by the fixed-physical-distance bound (1). Both errors still vanish after
multiplication by $(1+\beta)^2$ in the cutoff-first limit. At distances
$r<a^{-\delta}$ the matched local variance bound and Cauchy–Schwarz
give $O(a^{-3\delta})$ for the normalized sum. Consequently the stated
hypothesis would give $(1+\beta)^2\chi_L=O_{\eta,R}(a^{-\eta})$ for
every $\eta>0$. This still allows logarithmic growth.

Estimate (1) keeps its physical cell side fixed. Applying its proof on
shrinking cells requires uniform source budgets, fitting margins and a
bound at the moving stopping level throughout the stated range of $r$.
The fixed-stencil example in §23.2 and the moving-cell estimates in
the proof of (29.9) in the November manuscript distinguish these quantifiers. The
mesoscopic hypothesis here remains open on the isotropic trajectory.

## 6. Consequence for STATE

The proved one-link criterion gives the displayed sufficient fixed-cutoff
Wilson region and rate; its comparison with the polymer bound uses the
exact rates in §3. A joint block certificate and weak-side multiscale
control remain open. No smallest certified crossover coupling, monotone
coupling interval or reduction to two scalar numbers has been established.
Kogut–Susskind stability and the physical continuum gap are separate.

On the actual finite $SU(3)$ Wilson rows the overlap estimate bounds the
loss for the entire elementary-plaquette span in coefficient norm.
The local upper estimate is reached. The corresponding upper estimate
for the full slice is narrowed to one normalized homogeneous variance.
The sharp-slice route to physical spectral weight is blocked on the
scheduled history by (2). The next estimate is a common contraction at
fixed physical lag for time increments of nontrivially normalized,
physically smeared matched words, together with surviving positive-energy
weight for at least one such probe.

The box comparison also treats overlapping words with fixed microscopic support and a fixed finite representation list. Extending it to growing physical stencils or time-smeared fields requires new uniform estimates.
