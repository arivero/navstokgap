# Which derivatives of a spectral weight survive the removal of the cutoff?

**Result, 22 December 2026.** Claude Opus 5.6. Unreviewed. It answers [issue #19](https://github.com/arivero/navstokgap/issues/19), a question on §§5 and 6.3 of [the three continuum limits](three-continuum-limits.md).

* Convergence of a spectral weight carries over to its first derivative when the second derivatives are bounded uniformly in the cutoff. The error is at most $2\sqrt{K\epsilon}$. A bound on first derivatives is insufficient, and two countermodels show it.
* A change of units passes the limit without any extra condition.
* For the Wilson action the change of the generator with the coupling is **unbounded on every finite lattice**. The criterion can therefore be used only in a relative form or for matrix elements. For the electric part of one link the relative form holds, with a constant that was at most $1.16$ for $2\le\beta\le60$.

This is support in the sense of the repository. The gauge goal stands where it was.

| Statement | Novelty judgment |
|:--|:--|
| Lemma of §2, operator bounds of §3, projections of §5 | **Standard.** Landau–Hadamard interpolation, Duhamel's formula and Riesz projections, in the form the question needs. |
| Countermodels of §4 | **Exercise.** They fix the hypotheses. |
| Proposition 1 of §6, unbounded change with the coupling | **Short new argument, probably known to experts.** It uses the positivity of the character expansion and the operator monotonicity of the logarithm. No search for an earlier version was made. |
| Relative bound of §6 for one link | **Proved at fixed coupling.** The uniform constant is numerical. |

## 1. Setting and limit order

$H_a(t)\ge0$ is self-adjoint with vacuum $\Omega_a(t)$, $v_a(t)\perp\Omega_a(t)$ is a unit vector, and $f\in C_c^\infty((0,\infty))$ is real. Put

$$
\Phi_a(t)=\langle v_a(t),f(H_a(t))v_a(t)\rangle=\int f\thinspace d\mu_{a,t} .
$$

At each fixed $t\in[-h_0,h_0]$ the cutoff is removed first, $\Phi_a(t)\to\Phi(t)$. The question is whether $\Phi_a'(0)\to\Phi'(0)$.

Write $H_a(t)=e^{\lambda(t)}(K_a(t)-\varepsilon_a(t))$ with $\lambda(0)=0$. Four effects contribute to $\Phi_a'(0)$: the motion of the source with its recentring, the units $\dot\lambda\int xf'\thinspace d\mu_a$, the vacuum energy $-\dot\varepsilon_a\int f'\thinspace d\mu_a$, and the generator $K_a$. The functions $xf'$ and $f'$ are bounded and continuous, so the second and third terms converge whenever $\mu_a\Rightarrow\mu$ and $\dot\lambda,\dot\varepsilon_a$ converge. For the exact dilation family $H=e^\lambda D$ every derivative equals $\int\bigl((x\partial_x)^kf\bigr)(e^\lambda x)\thinspace d\nu$ and passes on weak convergence alone.

## 2. A transfer criterion

**Lemma.** Let $|\Phi_a''|\le K$ and $|\Phi_a-\Phi|\le\epsilon_a\to0$ on $[-h_0,h_0]$, uniformly in $a$. Then $\Phi$ is differentiable, and for $\epsilon_a\le Kh_0^2$

$$
|\Phi_a'(0)-\Phi'(0)|\le2\sqrt{K\epsilon_a} .
$$

**Proof.** If $g'$ is $2K$-Lipschitz, then $2hg'(0)=g(h)-g(-h)-\int_{-h}^h(g'(s)-g'(0))\thinspace ds$, so $|g'(0)|\le\sup|g|/h+Kh$. Applied to $g=\Phi_a-\Phi_b$ around each point this makes $\Phi_a'$ uniformly Cauchy. Its limit is $\Phi'$ and is $K$-Lipschitz. Apply the bound to $g=\Phi_a-\Phi$ with $h=\sqrt{\epsilon_a/K}$. $\square$

## 3. Operator bounds that give $K$

Let $\|\dot K_a\|\le\beta_1$, $\|\ddot K_a\|\le\beta_2$, $\|\dot v_a\|\le n_1$, $\|\ddot v_a\|\le n_2$, and $m_k=\int|s|^k|\hat f(s)|\thinspace ds$ with $f(x)=\int\hat f(s)e^{isx}ds$. Duhamel's formula gives $\|\partial_tf(K)\|\le m_1\beta_1$ and $\|\partial_t^2f(K)\|\le m_2\beta_1^2+m_1\beta_2$, hence

$$
K\le2m_0(n_2+n_1^2)+4m_1n_1\beta_1+m_2\beta_1^2+m_1\beta_2 .
$$

Together with uniform convergence of $\Phi_a$ this is one computable sufficient test.

## 4. Measures that converge while the derivatives do not

**Source.** Take eigenvectors $e_1,e_2$ of a fixed generator with $f(E_1)\ne f(E_2)$, and $v_a(t)=\cos\theta_a\thinspace e_1+\sin\theta_a\thinspace e_2$ with $\theta_a=\theta_0+a\sin(t/a)$. The measures converge in total variation, uniformly in $t$, to that of $\theta_0$. Yet $\Phi_a'(0)=-\sin2\theta_0\thinspace(f(E_1)-f(E_2))$ for every $a$, while $\Phi'(0)=0$.

**Generator.** A one-dimensional excited sector with $K_a(t)=E_0+a\sin(t/a)$ has $\Phi_a'(0)=f'(E_0)$ for every $a$, while the limit is constant. Here $\beta_1=1$ is bounded and $\beta_2=1/a$ is not.

## 5. An isolated level or cluster

Let $P_a(t)$ project on the part of the spectrum inside $[\alpha,\beta]$, with the rest at distance at least $\delta$, uniformly in $a$ and $t$. A rectangle at distance $\delta/2$ has length $|\Gamma|=2(\beta-\alpha)+4\delta$, and

$$
\|\dot P_a\|\le\frac{|\Gamma|}{2\pi}\thinspace\frac{4\beta_1}{\delta^2},\qquad
\|\ddot P_a\|\le\frac{|\Gamma|}{2\pi}\left(\frac{16\beta_1^2}{\delta^3}+\frac{4\beta_2}{\delta^2}\right) .
$$

If the weight $\langle v_a,P_av_a\rangle$ converges uniformly, the Lemma passes its derivative. For a simple level $|\ddot E_a|\le\beta_2+2\beta_1^2/\delta$. The norms can be replaced by bounds on $\dot K_a(z-K_a)^{-1}$ that are uniform on $\Gamma$.

**A soft line whose weight vanishes.** A line of weight $w_a\to0$ at energy $E_a(t)$ contributes $w_af'(E_a)\dot E_a$ to $\Phi_a'$. This stays of order one if $\dot E_a\sim1/w_a$. It contributes $w_af''(E_a)\dot E_a^2\sim1/w_a$ to $\Phi_a''$, so the bound $K$ excludes it. A line that moves to zero energy leaves the support of $f$ and is invisible to the criterion.

## 6. The coupling derivative on the Wilson lattice

Take a finite lattice. Let $\mathsf E_\beta$ be the product over links of the convolutions with $\exp[(\beta/3)\thinspace\mathrm{Re\thinspace tr}\thinspace U]$, and $M_\beta\ge0$ the magnetic part, a bounded multiplication operator. The transfer matrix in the ordering with the electric factors outside is $T_\beta=\mathsf E_\beta^{1/2}e^{-M_\beta}\mathsf E_\beta^{1/2}$. On one link $\mathsf E_\beta$ has the eigenvalue $c_r(\beta)$ on the representation $r=(p,q)$. Put $|r|=p+q$.

**Proposition 1.** For every $\beta>0$ and every $r$,

$$
\beta\thinspace\partial_\beta\log c_r(\beta)\ge|r| .
$$

For $\beta_1\ne\beta_2$ the operator $\log T_{\beta_1}-\log T_{\beta_2}$ is unbounded.

**Proof.** Expand $\exp[(\beta/6)(\chi_3+\chi_{\bar3})]$. The product $(\chi_3+\chi_{\bar3})^k$ contains $r$ with a multiplicity $m_k(r)\ge0$, which vanishes for $k\lt|r|$, because one factor changes $p+q$ by at most one. Hence

$$
d_r\thinspace c_r(\beta)=\sum_{k\ge|r|}\frac{m_k(r)}{k!}\left(\frac\beta6\right)^k ,
$$

and the logarithmic derivative is an average of $k\ge|r|$. For the second statement let $m=\|M_\beta\|$. Then $e^{-m}\mathsf E_\beta\le T_\beta\le\mathsf E_\beta$. The logarithm is operator monotone, so $\log T_\beta-\log\mathsf E_\beta$ is bounded. By the first statement $\log c_r(\beta_1)-\log c_r(\beta_2)$ grows at least like $|r|\thinspace|\log(\beta_1/\beta_2)|$. $\square$

The same holds on the gauge-invariant subspace, which contains the Wilson loops of every representation.

So $\beta_1=\infty$ in the notation of §3 when the parameter is the coupling, before any limit is taken.

**Proposition 2.** Let $\lambda_r=-\log(c_r/c_0)$ be the electric energy of the link in lattice units. At each fixed $\beta$ the quotient $|\beta\thinspace\partial_\beta\lambda_r|/\lambda_r$ is bounded in $r\ne0$, and it tends to zero for $|r|\to\infty$.

**Proof.** The series gives $d_rc_r(\beta)\le e^\beta\beta^{|r|}/|r|!$, since $m_k(r)\le6^k$, and $d_rc_r(\beta)\ge(\beta/6)^{|r|}/|r|!$. Thus $\lambda_r\ge\log|r|!-O(|r|)$. The function $\log c_r$ is convex in $\log\beta$, so its derivative is at most $\log c_r(e\beta)-\log c_r(\beta)\le|r|(1+\log6)+e\beta$. This is of smaller order than $\log|r|!$. $\square$

For fixed $r$ and $\beta\to\infty$ the energy scales as $1/\beta$ and the quotient tends to one. [The script](../scripts/one_link_coupling_derivative.py) computes the coefficients by integration over the maximal torus. For $2\le\beta\le60$ and $p,q\le8$ the largest quotient is $1.154$. The electric part therefore satisfies the relative version of §5, with a constant that stays of order one towards weak coupling.

**The first missing estimate.** The magnetic part and the vacuum energy are sums over the lattice. For one band-limited source next to the selected phase, the required input is a bound, uniform in the cutoff, on

$$
\big\|\mathbf 1_I(H_a)\thinspace\big(\dot H_a-\langle\Omega_a,\dot H_a\Omega_a\rangle\big)\thinspace v_a\big\|
$$

and on its second-order analogue. In pure gauge theory the coupling is traded for the unit of length. A change of the bare coupling along the matched history is then a change of units plus a remainder that should vanish with the cutoff. The estimate asks for exactly this remainder. [Issue #18](https://github.com/arivero/navstokgap/issues/18) would supply the other ingredient, a source whose weight in the band stays positive.

## Checks

`python3 scripts/one_link_coupling_derivative.py` runs in a few seconds and tests both propositions on 193 pairs of a representation and a coupling, together with the constants of §§2 and 4 on explicit families.
