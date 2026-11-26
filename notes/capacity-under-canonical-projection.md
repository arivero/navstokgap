# Symplectic capacity under canonical projection

Deleting one canonical pair from a coupled oscillator's energy ellipsoid
strictly increases its Gromov width. The Gibbs marginal on the same pair
has full planar support. Its ellipse at a prescribed probability has an
area set by the temperature and that probability. A supplied linear
symplectic ball gives a width bound that survives every finite sequence
of compatible linear canonical projections. A single oscillator admits
arbitrarily close energies above any supplied capacity threshold.

Rivero's 2003 referee report asks what happens to symplectic capacities
when a Kadanoff transformation eliminates degrees of freedom. Here the
reduction is a specified finite-dimensional map on phase-space sets.
[Rivero, closing paragraphs, passage](https://a.rivero.nom.es/research/referral.txt) ·
[Issue #11, worked oscillator](https://github.com/arivero/navstokgap/issues/11#issuecomment-7143244514).

## Coupled oscillators and the projected energy set

Use the symplectic form $\sum_{i=1}^2 dq_i\wedge dp_i$ and the Hamiltonian

$$
H=\frac{p_1^2+p_2^2}{2m}
 +\frac{m}{2}\big[\omega_0^2(q_1^2+q_2^2)+2cq_1q_2\big],
\qquad m,\omega_0>0,\quad 0<|c|<\omega_0^2 .
$$

For $E>0$ let $\mathcal E_E=\{H<E\}$. The retained observable is the
original pair $\Pi(q_1,p_1,q_2,p_2)=(q_1,p_1)$. To define round balls
in canonical units, one can use $(x,y)=(a q,p/a)$ in each pair with
$a>0$ of units $\sqrt{[p]/[q]}$. Both $x$ and $y$ have units of square
root of action, and $dx\wedge dy=dq\wedge dp$. Projection drops whole pairs
and commutes with such pairwise changes of coordinates.

Write $c_{\mathrm G}(U)$ for the supremum of $\pi R^2$ over symplectic
embeddings of the open ball $B^{2n}(R)$ into the open domain $U$ of
dimension $2n$. This width is invariant under symplectic isomorphisms
and monotone under inclusion. If a domain contains a ball of radius $R$
and lies in the radius-$R$ cylinder over a canonical pair, its width is
$\pi R^2$. The ball gives the lower bound, and Gromov's non-squeezing
theorem excludes embeddings of larger balls into that cylinder.
[Gromov, Corollary to §0.3.A, passage](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/945.pdf#page=4).

Set $q_\pm=(q_1\pm q_2)/\sqrt{2}$ and $p_\pm=(p_1\pm p_2)/\sqrt{2}$.
In $dq_+\wedge dp_++dq_-\wedge dp_-$ the cross terms cancel and each
diagonal term recovers its original coefficient. Also
$p_1^2+p_2^2=p_+^2+p_-^2$, $q_1^2+q_2^2=q_+^2+q_-^2$, and
$2q_1q_2=q_+^2-q_-^2$. Thus with $\omega_\pm=\sqrt{\omega_0^2\pm c}>0$,

$$
H=\sum_{\alpha\in\{+,-\}}
 \left(\frac{p_\alpha^2}{2m}+\frac{m\omega_\alpha^2q_\alpha^2}{2}\right)
 =\frac12\sum_{\alpha\in\{+,-\}}\omega_\alpha(x_\alpha^2+y_\alpha^2),
\qquad (x_\alpha,y_\alpha)
 =\left(\sqrt{m\omega_\alpha}\,q_\alpha,\frac{p_\alpha}{\sqrt{m\omega_\alpha}}\right).
$$

Let $\omega_{\max}=\max(\omega_+,\omega_-)$ and $R_E^2=2E/\omega_{\max}$.
The radius-$R_E$ ball lies in the scaled normal ellipsoid since
$H\le \omega_{\max}\sum_\alpha(x_\alpha^2+y_\alpha^2)/2$. The ellipsoid
lies in the radius-$R_E$ cylinder over the fastest pair, since that
pair's energy is a nonnegative summand of $H$. The canonical changes
and the two inclusions give

$$
c_{\mathrm G}(\mathcal E_E)=\pi R_E^2=\frac{2\pi E}{\omega_{\max}} .
$$

To project onto the original pair, complete the square in the eliminated
variables:

$$
\begin{aligned}
H&=H_{\mathrm{eff}}(q_1,p_1)+\frac{p_2^2}{2m}
  +\frac{m\omega_0^2}{2}\left(q_2+\frac{c}{\omega_0^2}q_1\right)^2,\\
H_{\mathrm{eff}}(q_1,p_1)&=\frac{p_1^2}{2m}+\frac{m\omega_{\mathrm{eff}}^2q_1^2}{2},
\qquad \omega_{\mathrm{eff}}^2=\omega_0^2-\frac{c^2}{\omega_0^2}.
\end{aligned}
$$

The two squares attain zero at $p_2=0$, $q_2=-cq_1/\omega_0^2$. Hence
$\Pi\mathcal E_E=\{H_{\mathrm{eff}}<E\}$ exactly. Scaling the retained
pair by $a=\sqrt{m\omega_{\mathrm{eff}}}$ sends this ellipse to a disk of
squared radius $2E/\omega_{\mathrm{eff}}$. Its canonical area equals
its Gromov width, by the disk embedding and planar area preservation.
The stability assumption gives
$0<\omega_{\mathrm{eff}}^2<\omega_0^2<\omega_{\max}^2=\omega_0^2+|c|$.
Consequently

$$
c_{\mathrm G}(\Pi\mathcal E_E)
 =\frac{2\pi E}{\omega_{\mathrm{eff}}}
 >\frac{2\pi E}{\omega_{\max}}=c_{\mathrm G}(\mathcal E_E).
$$

At $c=0$ the same formulas give equality. For the coupled example
$\omega_0=5\nu$ and $|c|=24\nu^2$ with $\nu>0$, the fast and effective
frequencies are $7\nu$ and $7\nu/5$. Projection multiplies the width
by $5$.

## Unequal disks

In canonical coordinates let $D(s)=B^2(s)$ and
$U=D(R)\times D(r)$ with $0<r<R$. The narrow pair is the second one.
The inclusions $B^4(r)\subset U\subset\mathbb R^2\times D(r)$ give
$c_{\mathrm G}(U)=\pi r^2$ by the same ball and cylinder bounds. Keeping
the first pair gives exactly $D(R)$, of width $\pi R^2$. Keeping the
second pair gives exactly $D(r)$, of width $\pi r^2$. In particular, at
$R=2r$ discarding the narrow pair increases the width by a factor of $4$.

## Gibbs marginal and a fixed probability ellipse

Let $T>0$ and $\theta=k_BT$ in energy units. The normalized Gibbs law
has density $Z^{-1}e^{-H/\theta}$ relative to
$dq_1\,dp_1\,dq_2\,dp_2$, with $Z$ the integral of $e^{-H/\theta}$.
Integrate both eliminated variables at fixed $(q_1,p_1)$. The translation
$q_2\mapsto q_2+cq_1/\omega_0^2$ has unit Jacobian. The two Gaussian
integrals therefore give

$$
\int_{\mathbb R^2} e^{-H/\theta}\,dq_2\,dp_2
 =e^{-H_{\mathrm{eff}}/\theta}
   \sqrt{\frac{2\pi\theta}{m\omega_0^2}}\sqrt{2\pi m\theta}
 =\frac{2\pi\theta}{\omega_0}e^{-H_{\mathrm{eff}}/\theta}.
$$

The integral of $e^{-H_{\mathrm{eff}}/\theta}$ in the retained
canonical plane follows from
$H_{\mathrm{eff}}=\omega_{\mathrm{eff}}(x^2+y^2)/2$ in the scaled
coordinates. The two Gaussian integrals each give
$\sqrt{2\pi\theta/\omega_{\mathrm{eff}}}$. Thus the marginal density is

$$
\rho_1(q_1,p_1)=\frac{\omega_{\mathrm{eff}}}{2\pi\theta}e^{-H_{\mathrm{eff}}/\theta}.
$$

Its support is $\mathbb R^2$, which has infinite Gromov width. For a
finite width, fix the retained probability $0<f<1$ and take the
centered sublevel ellipse $F_f=\{H_{\mathrm{eff}}<E_f\}$. With $s$
the polar radius in $(x,y)$, its probability is

$$
\frac{\omega_{\mathrm{eff}}}{\theta}
\int_0^{\sqrt{2E_f/\omega_{\mathrm{eff}}}}
 s\exp\left(-\frac{\omega_{\mathrm{eff}}s^2}{2\theta}\right)\,ds
 =1-e^{-E_f/\theta}.
$$

The probability increases strictly from zero to one as the threshold
runs from zero to infinity. The unique energy sublevel at probability
$f$ and its capacity are

$$
E_f=-\theta\log(1-f),\qquad
c_{\mathrm G}(F_f)=\frac{-2\pi k_BT\log(1-f)}{\omega_{\mathrm{eff}}}.
$$

The set projection at a fixed $E$ agrees with this ellipse when $f$ is
chosen as $1-e^{-E/\theta}$. When $f$ and $T$ are fixed, the Gibbs law
determines the energy.

## Iterating the contained ball

Let $U_0\subset\mathbb R^{2n_0}$ be open and contain
$b_0+L_0B^{2n_0}(R)$, where $R>0$ is supplied and $L_0$ is linear
symplectic. At step $j$ choose a linear symplectic $S_j$ on the current
space and a coordinate projection $P_j$ onto $n_j$ whole canonical
pairs, $1\le n_j\le n_{j-1}$. Use the restricted symplectic form and
the Euclidean metric in the scaled canonical coordinates. The set rule is
$U_j=P_j S_j U_{j-1}$. The projection inclusion used below is Theorem 3(i)
of Dias, de Gosson and Prata, also Theorem 3 in de Gosson's v3 preprint.
[Dias, de Gosson and Prata, Theorem 3(i), passage](https://www.numdam.org/item/10.5802/crmath.542.pdf#page=6) ·
[de Gosson, Theorem 3, equations (10)–(11), passage](https://arxiv.org/pdf/2002.06641v3#page=7).

Suppose $U_{j-1}$ contains the ball with current center $b_{j-1}$
and linear symplectic matrix $L_{j-1}$. Set
$M=S_jL_{j-1}$, $A=P_jM$, $C=AA^{\mathsf T}$, and
$b_j=P_jS_jb_{j-1}$. The projection of the contained ball is the
ellipse or ellipsoid $b_j+\{u:u^{\mathsf T}C^{-1}u<R^2\}$.
Indeed $A$ has full row rank, and $A^{\mathsf T}C^{-1}u$ is a
preimage of $u$ orthogonal to $\ker A$. All preimages differ from it
by vectors in $\ker A$. Its squared norm is $u^{\mathsf T}C^{-1}u$,
so a preimage of norm less than $R$ exists exactly on the stated ellipsoid.

For an explicit next witness let $J_n$ be the block diagonal matrix
of the standard form on $n$ pairs, with pair block
$\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$.
The Hermitian matrix $I+iJ_n$ has eigenvalues zero and two. Using
$MJ_{n_{j-1}}M^{\mathsf T}=J_{n_{j-1}}$ and
$P_j J_{n_{j-1}}P_j^{\mathsf T}=J_{n_j}$ gives

$$
C+iJ_{n_j}
 = A(I+iJ_{n_{j-1}})A^{\mathsf T}\succeq0 .
$$

By Williamson diagonalization write $C=L_j D L_j^{\mathsf T}$ with
$L_j$ symplectic and $D=\operatorname{diag}(d_1,d_1,\ldots,d_{n_j},d_{n_j})$
positive. Symplectic congruence by $L_j^{-1}$ gives
$D+iJ_{n_j}\succeq0$. Its pair blocks have eigenvalues $d_i\pm1$,
so $d_i\ge1$. For $\|v\|<R$ one then has
$(L_jv)^{\mathsf T}C^{-1}(L_jv)=v^{\mathsf T}D^{-1}v\le\|v\|^2<R^2$.
This proves that $b_j+L_jB^{2n_j}(R)$ lies in $U_j$ and supplies the
witness for the next step.

Induction gives $c_{\mathrm G}(U_j)\ge \pi R^2$ at every retained stage.
Each $S_j$ preserves the current symplectic form. At each projection
the target form is its restriction to the retained pairs. The common
radius $R$ is in square-root action units and $\pi R^2$ is in the same
action units at every stage, independent of dimension.
The propagated quantity is the bound certified by the contained
linear symplectic ball. A Gromov-width estimate from an arbitrary
symplectic embedding alone supplies no such linear witness for this
argument.

## An area threshold permits arbitrarily close energies

For one oscillator with $m,\omega>0$, let
$H_\omega=p^2/(2m)+m\omega^2q^2/2$. The sublevel at energy $E>0$
has semiaxes $\sqrt{2E/(m\omega^2)}$ and $\sqrt{2mE}$. Their product
times $\pi$ is the area $A(E)=2\pi E/\omega$, for either the open or
closed sublevel. The Hamiltonian motion runs clockwise in the
$(q,p)$ plane. Since $d(p\,dq)=-dq\wedge dp$, Stokes' theorem gives
the same area for the oriented orbit action $\oint p\,dq$.

Fix any supplied $c_*>0$ and require $A(E)\ge c_*$. This is exactly
$E\ge E_*=\omega c_*/(2\pi)$. For any $\delta>0$, choose
$E_1=E_*+\delta$ and $E_2=E_*+2\delta$. Both pass even a strict capacity
threshold, and $E_2-E_1=\delta$. The classical oscillator attains each
on the orbit starting at $q=0$, $p=\sqrt{2mE_i}$. The threshold restricts
the lowest allowed energy in this comparison while leaving a continuum
of allowed energies.

A spacing follows if the dynamics also select discrete actions.
For example, the Schrödinger harmonic oscillator on $L^2(\mathbb R,dq)$
uses the quadratic Hamiltonian with $\hat p=-i\hbar\partial_q$ and
$[\hat q,\hat p]=i\hbar I$, where $\hbar>0$. Its action rule is
$A(E_n)=(n+\tfrac12)h_P$ with $h_P=2\pi\hbar$ and
$n=0,1,\ldots$. Inverting the area formula gives
$E_n=\hbar\omega(n+\tfrac12)$ and $E_{n+1}-E_n=\hbar\omega$.
The quantum premise supplies both the allowed action values and the
physical normalization $\hbar$. The classical area test takes $c_*$
as input.
[Related classical and quantized transverse oscillator comparison](low-dimensional-mass-gap.md#conditional-orbit-area-bounds-and-state-counting).

## Consequence for STATE

The finite-dimensional projection rule applies to stable quadratic
energy sublevels and the iteration applies to any domain with the
specified linear ball inclusion. The Gibbs rule uses positive
temperature and a fixed probability in $(0,1)$. Width equality fails
for the coupled oscillator and the unequal disks. The physically
selected action scale remains open.

An interacting field-theory blocking with this bound also remains open.
It would need specified fine and coarse canonical phase spaces, an
admitted domain and a retained observable. It would have to realize
the stated symplectic change and whole-pair projection on the actual
domains, or prove the same retained-ball inclusion for its own map.
A continuum bound would further need a positive radius uniform in
physical action units and a proof that the inclusion or its capacity
bound survives the cutoff limit.
