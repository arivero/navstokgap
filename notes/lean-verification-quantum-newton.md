# Quantum-to-Newton results: literature and Lean verification targets

**Result, 12 December 2026.** A final momentum test compares the
two trial actions for every nonconstant globally Lipschitz spring
on a sufficiently short interval, uniformly in the grid, under the
translated-packet premise in §10.4. One-body ordered responses admit
a finite-separation error bound. At a force corner their pointwise
limit can differ from either one-sided classical slope (§10.3).
NewtonLean now constructs the four free centre-of-mass records on a
supplied fibre and checks the rational stability, covariance and
impulse-order estimates (§10). The operator arguments are written
proofs.

The earlier 0+1 construction supplies further verification targets.
The strongest distinctive candidates are the
specified $C^{1,1}$ product/packet package and its sharp-rate example,
the explicitly rescaled wall stresses, and the Gaussian preparation
test at a bounded $C^1$ cusp. Each has substantial close prior art.
The universal constructive-lifting conjecture and an independent
positive-action necessity theorem remain **open**.

Targets A–G below remain mathematical specifications. Their written proofs are in
the linked notes and are unrefereed; the $C^{1,1}$ lift received the
internal Sol check recorded there. The targets state real quantifiers
and boundary/domain conventions so a later Lean development can
translate them without strengthening conclusions silently. A
conditional theorem whose hypotheses include the conclusion, a
placeholder quantum theory, or an unchecked imported axiom does not
verify the corresponding concrete target.

## 1. What is already in the literature

| Repository proposition | Closest checked precedent | Proper status |
| --- | --- | --- |
| Coherent packets follow classical flow; smooth-observable semiclassics | [Hepp (1974)](https://doi.org/10.1007/BF01646348), abstract and theorem statements in the maintained note | Established mechanism, not a new proof of classical mechanics as such. |
| Uniform observable time-splitting estimates | [Borns--Weil--Fang, Theorem 2 and §3.2](https://arxiv.org/pdf/2208.07957) (passages read); [Fang--Qu, Theorem 1](https://arxiv.org/html/2507.02783v1) (statement read) | Prior uniform-in-$\hbar$ observable estimates. The former uses smooth bounded symbol classes; the latter treats periodic, spatially discretized polynomial observables and higher-order splittings. Neither passage alone establishes the exact $C^{1,1}$, arbitrary-partition, coherent-packet package below. |
| Reflected Gaussian and wall impulse | [Belloni--Doncheski--Robinett (2004), equations (8)--(11), (16)--(19)](https://arxiv.org/pdf/quant-ph/0408182) (passages read); [De Vincenzo (2013), equations (38)--(39)](https://www.scielo.org.mx/scielo.php?pid=S1870-35422013000200001&script=sci_arttext) (passage read) | The odd-image Gaussian and collision-force analysis already exist. The particular measure limit, scaled profile and Neumann comparison in Target D are precise specializations whose exact priority remains unverified. |

**Singular limits and representations**

| Repository proposition | Closest checked precedent | Proper status |
| --- | --- | --- |
| Preparation-dependent singular-flow selection | [Athanassoulis--Paul, Theorem 2.1 and Lemma 5.3](https://arxiv.org/pdf/1011.1651) (statements and relevant passages read) include cutoff $-|x|^{1+\theta}$, including $\theta=1/2$; [Chabu, Theorem 1.12 and §3](https://arxiv.org/pdf/1608.03716) (statements and passages read) gives identical incoming and different outgoing limits for $-|x|$. | Neither selection failure nor this power-law cusp is new as such. Target E specifies pure Gaussian preparations, a common incoming trajectory and their explicit mixtures for the bounded $C^1$ cusp. In Chabu's theorem the two profiles may also be chosen equal, so equality of initial position densities is not by itself a new general phenomenon. Exact coverage of Target E by prior results has not been settled. |
| Tangent groupoid, its continuous field and strict quantization | [Cariñena et al. (1998/99)](https://arxiv.org/abs/math/9802102), including Rivero, and [Landsman--Ramazan (2000)](https://arxiv.org/abs/math-ph/0001005) (abstracts and groupoid passages read) | Established background; Target B is a particular state-level estimate on that field, not the invention of the groupoid or of strict quantization. |
| Normalized Euclidean tower | Brownian-bridge/Feynman--Kac and martingale constructions; [Dimock I](https://arxiv.org/abs/1108.1335) and [II](https://arxiv.org/abs/1212.5562) (selected sections in the guide) | Target G packages standard ingredients in a 0+1 illustration. Dimock's papers treat three-dimensional scalar $\phi^4$, not this quantum-mechanical theorem or a four-dimensional gauge construction. |
| Relativistic one-particle limit | [Carmona--Masters--Simon](https://doi.org/10.1016/0022-1236(90)90049-Q) and [Hiroshima--Ichinose--Lőrinczi](https://arxiv.org/abs/1109.5829) (abstracts read) | Known relativistic Schrödinger and subordinate-process framework. Target F is a particular joint estimate; no literature priority has been established. |

These comparisons cover selected sources. Literature priority remains open.
The primary proofs and their retained limitations remain in the
[Lipschitz lift](lipschitz-certificate-quantum-lift.md),
[smooth construction](quantum-blocks-construct-newton.md),
[groupoid note](groupoid-quantum-newton-states.md),
[wall note](dirichlet-wall-impulse.md),
[cusp note](cusp-quantum-preparation-selection.md), and
[relativistic note](relativistic-dispersion-blocks.md).

## 2. Common definitions for Targets A--C

Use $\hbar>0$, $m,\omega>0$, $\mathcal H=L^2(\mathbb R,dq)$,
$Qf(q)=qf(q)$, $P_\hbar=-i\hbar\partial_q$, and
$N_\hbar=1+Q^2+P_\hbar^2$ as the closure of the oscillator operator
on Schwartz space, with $D(N_\hbar)=H^2(\mathbb R)\cap D(Q^2)$. Put
$$
 \|(q,p)\|_\omega=|q|+|p|/(m\omega),\quad
 K_s=e^{-isV(Q)/\hbar},\quad
 D_s=e^{-isP_\hbar^2/(2m\hbar)},\quad S_s=D_sK_s.
$$
For a finite positive partition $\pi=(0=t_0<\cdots<t_n=T)$, write
$s_j=t_{j+1}-t_j$, $|\pi|=\max_j s_j$, and
$S_{\hbar,\pi}(t_j)=S_{s_{j-1}}\cdots S_{s_0}$, with the empty
product at $j=0$. The initial normalized Gaussian is
$$
 g_\hbar(q)=\left(\frac{m\omega}{\pi\hbar}\right)^{1/4}
 \exp\!\left[-\frac{m\omega(q-q_0)^2}{2\hbar}
             +\frac{ip_0(q-q_0)}{\hbar}\right]. \tag{1}
$$
The classical kick--drift vertices, starting at
$z_0=(q_0,p_0)$, obey
$$p^{\rm cl}_{j+1}=p^{\rm cl}_j-s_jV'(q^{\rm cl}_j),\qquad
q^{\rm cl}_{j+1}=q^{\rm cl}_j+s_jp^{\rm cl}_{j+1}/m. \tag{2}$$
When used below, $z_{\hbar,\pi}(t)$ is the piecewise-linear
interpolation of the **quantum means at the vertices**; it is not
asserted to be the expectation of a physical intermediate state.

For the Weyl targets, use the Fourier convention
$$
 \widehat b(\xi,\eta)=\int_{\mathbb R^2}
       e^{-i(\xi q+\eta p)}b(q,p)\,dq\,dp,\quad
 \operatorname{Op}^W_\hbar(b)=\frac1{(2\pi)^2}
       \int\widehat b(\xi,\eta)e^{i(\xi Q+\eta P_\hbar)}d\xi d\eta.
 \tag{3}
$$
This fixes the signs and factors needed by a formalization.

## 3. Target A: Lipschitz certificate, quantum product, and packet

**Quantifiers and assumptions.** Let $V\in C^1(\mathbb R;\mathbb R)$
and $L\ge0$ satisfy $|V'(x)-V'(y)|\le L|x-y|$ for every $x,y$.
There is no lower bound assumption on $V$. For every $m,\omega,\hbar>0$,
$T>0$ and $z_0\in\mathbb R^2$, the following are to be proved.

1. The operator
   $H_\hbar=P_\hbar^2/(2m)+V(Q)$ with initial domain
   $\mathcal S(\mathbb R)$ is essentially self-adjoint. Its closure
   generates $U_\hbar(t)=e^{-it\overline H_\hbar/\hbar}$, and this
   group preserves $D(N_\hbar)$ and is strongly continuous there in
   the $N_\hbar$ graph norm. On Schwartz space
   $[Q,P_\hbar]=i\hbar I$; for all $u,v\in\mathbb R$ the bounded
   Weyl operators satisfy
   $e^{iuQ}e^{ivP_\hbar}=e^{-i\hbar uv}e^{ivP_\hbar}e^{iuQ}$.
2. There exists $0<C_{\hbar,T}<\infty$, depending on the supplied model
   and fixed $\hbar,T$, such that **every** positive partition satisfies
   $$
    \|S_{\hbar,\pi}(T)f-U_\hbar(T)f\|_2
      \le C_{\hbar,T}|\pi|\,\|N_\hbar f\|_2
      \quad(f\in D(N_\hbar)). \tag{A1}
   $$
   Consequently the product converges strongly on all of $\mathcal H$
   as $|\pi|\downarrow0$ at each fixed $\hbar$. For a general
   $\psi\in\mathcal H$ one precise modulus is the infimum over
   $f\in D(N_\hbar)$ of
   $2\|\psi-f\|_2+C_{\hbar,T}\delta\|N_\hbar f\|_2$.
   The constant in (A1) is **not** asserted uniform in $\hbar$.
3. Let $z_j^\hbar=(\langle Q\rangle_j,\langle P_\hbar\rangle_j)$
   in the state $S_{\hbar,\pi}(t_j)g_\hbar$, and let
   $W_j=\operatorname{sd}_jQ+\operatorname{sd}_jP_\hbar/(m\omega)$.
   Set $C=\sqrt{2/(m\omega)}$ and
   $\beta=\omega+L/(m\omega)$. Then for every vertex,
   $$
    W_j\le C\sqrt\hbar\,e^{\beta t_j},\qquad
    \|z_j^\hbar-z_j^{\rm cl}\|_\omega
      \le \frac{LC}{m\omega}\,t_j e^{\beta t_j}\sqrt\hbar. \tag{A2}
   $$
   The classical Lipschitz flow $\Phi_t(z_0)$ exists uniquely, and
   there is a finite classical constant $R_T^{\rm cl}$ such that
   $\sup_{0\le t\le T}\|z_\pi^{\rm cl}(t)-\Phi_t(z_0)\|_\omega
   \le R_T^{\rm cl}|\pi|$. Hence the vertices converge to the flow for
   **every** joint limit $\hbar,|\pi|\downarrow0$.

For the conjecture's bounded instance, the input is the *global*
action/force and the classical polygon certificate. (A1) is proved from
that model data plus the operator toolkit; it is not a consequence of
the numerical error constant of a single orbit. Formalizing (A1) while
assuming its self-adjointness or graph bounds should be reported as a
conditional sublemma, not as the whole lift.

## 4. Target B: the smooth $O(\hbar+|\pi|)$ state estimate

Assume in addition that $V\ge0$, $V\in C^\infty$ and all its
derivatives of order at least two are bounded. Fix $h_0,T>0$.
Let $0<\hbar\le h_0$ and let $\pi$ be any positive partition of
$[0,T]$. In the notation above, write
$$
 \begin{gathered}
 a=\max\!\left(\omega,\frac L{m\omega}\right),\qquad
 G_T=(e^{aT}-1)/a,\\
 b_0=\frac{|V'(0)|+LC\sqrt{h_0}e^{\beta T}}{m\omega},\quad
 R_T=e^{\beta T}(\|z_0\|_\omega+Tb_0),\\
 F_T=|V'(0)|+L(R_T+C\sqrt{h_0}e^{\beta T}),\quad
 C_\delta=(F_T+LR_T)/m,\quad
 C_h=\frac{\|V'''\|_\infty C^2e^{2\beta T}}{2m\omega}.
 \end{gathered} \tag{B0}
$$
The specification is
$$
 \sup_{0\le t\le T}\|z_{\hbar,\pi}(t)-\Phi_t(z_0)\|_\omega
 \le G_T(C_\delta|\pi|+C_h\hbar). \tag{B1}
$$
The centering step responsible for the better rate is the separate
lemma
$$
 |\langle V'(Q)\rangle-V'(\langle Q\rangle)|
 \le \tfrac12\|V'''\|_\infty\operatorname{Var}(Q). \tag{B2}
$$
It requires a normalized state in the needed second-moment domain.
The first derivative term cancels; the width itself remains
$O(\sqrt\hbar)$.

For every $b\in C_c^\infty(\mathbb R^2)$ set
$$
 I_b=(2\pi)^{-2}\!\int|\widehat b|(|\xi|+m\omega|\eta|),\quad
 J_b=\frac1{2(2\pi)^2}\!\int|\widehat b|
                         (|\xi|+m\omega|\eta|)^2. \tag{B3}
$$
At every partition vertex the desired **concrete** result is
$$
 \left|\langle g_\hbar,S_{\hbar,\pi}(t_j)^*
       \operatorname{Op}^W_\hbar(b)S_{\hbar,\pi}(t_j)g_\hbar\rangle
       -b(\Phi_{t_j}(z_0))\right|
 \le J_b C^2e^{2\beta T}\hbar+
      I_bG_T(C_\delta|\pi|+C_h\hbar). \tag{B4}
$$
It follows for any joint schedule $\hbar,|\pi|\to0$. An additional
continuous-field corollary takes $\hbar=\epsilon S_*$, $S_*>0$, and
extends the limit to continuous sections of the established tangent
groupoid field: for every continuous section $A$, every family of
partitions with $\epsilon,|\pi_\epsilon|\to0$, and vertices
$t_{j(\epsilon)}\to t\in[0,T]$, the corresponding vector-state value
on $A(\epsilon)$ converges to $A(0)(\Phi_t(z_0))$. This corollary
requires the continuous-field theorem and the identification of (3)
with the chosen quantization section; (B4) alone does not construct
that $C^*$-field.

## 5. Target C: sharpness of the square-root rate

Set $m=\omega=1$, $V(q)=q|q|/2$, $q_0=p_0=0$, and let $g_\hbar$
be (1). This potential is $C^{1,1}$ and **unbounded below**.
The classical trajectory is identically $(0,0)$. Define
$$f(t)=\langle U_1(t)g_1,P_1U_1(t)g_1\rangle.$$
Prove, for every $\hbar>0$ and real $t$,
$$
 \langle U_\hbar(t)g_\hbar,P_\hbar U_\hbar(t)g_\hbar\rangle
    =\sqrt\hbar\,f(t),\qquad f'(0)=-1/\sqrt\pi. \tag{C1}
$$
In particular, there exists $t_0>0$ such that for all
$0<t\le t_0$ and every $\hbar>0$, the absolute momentum error is at
least $t\sqrt\hbar/(2\sqrt\pi)$. This refutes a uniform $O(\hbar)$
mean bound over the full class in Target A. It does not by itself
establish sharpness under an additional lower-bound assumption on $V$.

## 6. Target D: Dirichlet and Neumann wall stresses

Let $m,\omega,q_0>0$, $p_0<0$, $v=p_0/m$,
$t_*=-q_0/v$, $A(t)=1+\omega^2t^2$, and
$\Lambda=|v|\sqrt{m\omega/A(t_*)}$. Let $g_{\hbar,t}$ be the
free whole-line evolution of (1), and let $R$ reflect $q\mapsto-q$.
Put
$$
 \gamma_\hbar=e^{-[m\omega q_0^2+p_0^2/(m\omega)]/\hbar},\quad
 \psi_{\hbar,D/N}(q,t)=
 \frac{g_{\hbar,t}(q)\mp g_{\hbar,t}(-q)}
      {\sqrt{1\mp\gamma_\hbar}}\quad(q>0). \tag{D0}
$$
The upper sign is Dirichlet, the lower Neumann. Define the real
half-line current form and full boundary stress
$$
 J_\hbar(t)=\hbar\operatorname{Im}\!\int_0^\infty
                 \overline\psi\,\partial_q\psi\,dq,\quad
 F_\hbar(t)=\frac{\hbar^2}{2m}
  \left(|\psi'(0,t)|^2-
        \operatorname{Re}[\overline{\psi(0,t)}\psi''(0,t)]\right).
 \tag{D1}
$$
For both indicated wave families, prove $J_\hbar'=F_\hbar$ and,
for every bounded continuous $\varphi:\mathbb R\to\mathbb R$,
$$
 \lim_{\hbar\downarrow0}\int_{\mathbb R}\varphi(t)F_{\hbar,D/N}(t)\,dt
    =2|p_0|\varphi(t_*). \tag{D2}
$$
The Neumann measures are finite **signed** measures; their
Dirichlet-only derivative term vanishes. At each fixed $s\in\mathbb R$
also prove
$$
 \lim_{\hbar\downarrow0}\sqrt\hbar\,
 F_{\hbar,D/N}(t_*+\sqrt\hbar\,s)
 =\frac{2p_0^2}{m}\sqrt{\frac{m\omega}{\pi A(t_*)}}
   e^{-\Lambda^2s^2},\quad
 J_{\hbar,D/N}(t_*+\sqrt\hbar\,s)\to
 |p_0|\operatorname{erf}(\Lambda s). \tag{D3}
$$
This is weak convergence of measures, not convergence in total
variation to the delta. $J_\hbar$ is a current form: the half-line
operator $-i\hbar\partial_q$ is not being asserted self-adjoint.
No general Robin packet limit is part of this target.

## 7. Target E: two preparations and mixtures at a $C^1$ cusp

In units $m=1$, fix $R>0$ and a smooth even cutoff $\chi$ equal to
one on $[-R,R]$ and zero outside $[-2R,2R]$. Set
$$V(q)=-\tfrac23|q|^{3/2}\chi(q),\quad F=-V',\quad
 H_\hbar=-\tfrac{\hbar^2}{2}\partial_q^2+V(Q),\quad
 F_*=\|F\|_\infty.$$
Choose $T>0$ such that $F_*T^2/2<R/4$. Choose $C_0>0$ with
$|F(x)|\le C_0\sqrt{|x|}$ for all $x$, and a fixed $K>0$ such that
$K^2>\max\{16\sqrt2C_0,16/3\}$.
For $0<\hbar<e^{-1}$ put $a_\hbar=1/\log(1/\hbar)$ and
$$
 g_{\hbar,k}(q)=(\pi\hbar)^{-1/4}
 \exp\!\left[-\frac{(q-a_\hbar)^2}{2\hbar}
             -\frac{ik a_\hbar^{3/4}(q-a_\hbar)}{\hbar}\right],
 \quad k\in\{0,K\}. \tag{E0}
$$
These two states have exactly the same initial position density.
Let $\psi_{\hbar,k}(t)=e^{-itH_\hbar/\hbar}g_{\hbar,k}$ and set
$$
 z_+(t)=(t^4/144,t^3/36),\qquad
 z_\times(t)=
 \begin{cases}z_+(t),&t\le0,\\-z_+(t),&t\ge0.\end{cases} \tag{E1}
$$
The target is uniform on $[-T,T]$:
$$
 (\langle Q\rangle_{\hbar,0},\langle P_\hbar\rangle_{\hbar,0})\to z_+,
 \quad
 (\langle Q\rangle_{\hbar,K},\langle P_\hbar\rangle_{\hbar,K})\to z_\times,
 \quad
 \operatorname{sd}Q_{\hbar,k}+\operatorname{sd}P_{\hbar,k}\to0.
 \tag{E2}
$$
For every $\lambda\in[0,1]$ and $\theta\in\mathbb R$, normalize
$\sqrt\lambda\,g_{\hbar,0}
 +e^{i\theta}\sqrt{1-\lambda}\,g_{\hbar,K}$.
For every $b\in C_c^\infty(\mathbb R^2)$, its evolved Weyl expectation
must converge uniformly on $[-T,T]$ to
$$\lambda b(z_+(t))+(1-\lambda)b(z_\times(t)). \tag{E3}$$
Thus both limiting incoming histories agree for $t\le0$ and can have
different outgoing measures. The target neither asserts finite-$\hbar$
Wigner positivity nor classifies waiting-time branches.

## 8. Target F: a relativistic joint limit

Let $V\in C^\infty(\mathbb R;\mathbb R)$ be bounded below with all
derivatives of order at least two bounded, $m,c_0,h_0,T>0$, and
$z_0\in\mathbb R^2$. For $c\ge c_0$, define
$$T_c(p)=\sqrt{m^2c^4+c^2p^2}-mc^2,\quad
 S_{\hbar,c,s}=e^{-isT_c(P_\hbar)/\hbar}e^{-isV(Q)/\hbar}. \tag{F0}$$
For the coherent packet (1), its piecewise-linear interpolated means,
and the nonrelativistic Newton flow $\Phi_t(z_0)$, prove that there
exists $C_T<\infty$, independent of $\hbar,c,\pi$, such that
$$
 \sup_{0\le t\le T}
 \|z_{\hbar,\pi,c}(t)-\Phi_t(z_0)\|_\omega
 \le C_T(\hbar+|\pi|+c^{-2}) \tag{F1}
$$
for all $0<\hbar\le h_0$, $c\ge c_0$ and positive partitions of
$[0,T]$. At fixed $\hbar$, the self-adjoint
$T_c(P_\hbar)+V(Q)$ converges in strong resolvent sense to
$P_\hbar^2/(2m)+V(Q)$ as $c\to\infty$, and its unitary groups
converge strongly, uniformly on compact time intervals.

The separate free wall target uses the *spectral* Dirichlet
Hamiltonian $T_c(\sqrt{-\hbar^2\Delta_D})$, not the generally
different killed nonlocal process. For the odd packet (D0), its
position expectation satisfies, for $|t|\le T$,
$$
 \left|\langle Q\rangle^D_{\hbar,c}(t)-
           |q_0+p_0t/m|\right|
 \le\sqrt{\frac2{1-\gamma_\hbar}}
  \left[\sqrt{\frac{\hbar}{2m\omega}}+
        \frac Tm\sqrt{\frac{\hbar m\omega}{2}}\right]
       +\frac{T|p_0|^3}{2m^3c^2}. \tag{F2}
$$
The positive-energy one-particle operator in an external potential is
not a construction of a Lorentz-covariant interacting field theory.

## 9. Target G: an exact normalized Euclidean tower

Let $V:\mathbb R\to[0,\infty)$ be continuous, $m,\hbar,T>0$, and
$x,y\in\mathbb R$. Let $\mathbb P_0$ be the Brownian bridge of
variance parameter $\hbar/m$ from $x$ to $y$ on $[0,T]$. Define
$$
 W=\int_0^TV(B_t)\,dt,\quad
 Z=\mathbb E_0e^{-W/\hbar},\quad
 \rho=Z^{-1}e^{-W/\hbar},\quad
 \rho_n=\mathbb E_0[\rho\mid\mathcal F_n], \tag{G0}
$$
where $\mathcal F_n$ is generated by dyadic evaluations of $B$.
The target is $Z>0$ and, almost surely,
$$
 \mathbb E_0\rho_n=1,\quad 0<\rho_n\le Z^{-1},\quad
 \rho_n=\mathbb E_0[\rho_{n+1}\mid\mathcal F_n],\quad
 \rho_n\to\rho\ \text{a.s. and in }L^1(\mathbb P_0). \tag{G1}
$$
For arbitrary positive partitions with mesh tending to zero, the
normalized densities obtained from the trapezoidal sums of $V(B_t)$
also converge to $\rho$ in $L^1(\mathbb P_0)$; their polygonal
pushforwards converge weakly on $C([0,T])$. The pushforward measures
are not claimed to converge in total variation. The $\rho_n$ are
conditional expectations of the continuum density; they are not
identified with the original bare finite-lattice density.

## 10. The bridge to newtonlean

NewtonLean uses Lean 4.34.1 core/Std. Its
[CentralSchedule.cell](https://github.com/arivero/newtonlean/blob/3101e7f14c21dad0ee2e074efd4efc8c5fd697f3/BarrowLib/Polygon/CentralSchedule.lean#L25-L37)
uses **drift then kick** (reading: definition).
$$\operatorname{DK}_s(q,v)=(q+sv,\ v+sa(q+sv)), \tag{H0}$$
whereas (2), after $v=p/m$ and $a=-V'/m$, is **kick then drift**:
$$\operatorname{KD}_s(q,v)=(q+s[v+sa(q)],\ v+sa(q)). \tag{H1}$$
The two cells differ in general. The following rational estimate
controls their accumulated discrepancy.

**Target H, finite statement proved.** Let $a:\mathbb Q\to\mathbb Q$ be
$\Lambda$-Lipschitz, with $\Lambda\in\mathbb Q_{\ge0}$. Let
$s_0,\ldots,s_{n-1}\in\mathbb Q_{\ge0}$, $\tau\in\mathbb Q_{>0}$,
and put $\|(q,v)\|_\tau=|q|+\tau|v|$.
Iterate KD and DK from the same rational state. Suppose the DK states
$(\bar q_j,\bar v_j)$ satisfy $|a(\bar q_j)|\le A$ and
$|\bar v_j|\le B$ for $j<n$, with $A,B\in\mathbb Q_{\ge0}$. Then
$$
 \|z_n^{KD}-z_n^{DK}\|_\tau
 \le(A+\tau\Lambda B)
 \sum_{j=0}^{n-1}s_j^2
  \prod_{k=j+1}^{n-1}(1+s_k/\tau)(1+\tau\Lambda s_k). \tag{H2}
$$
Indeed one cell differs by at most
$(A+\tau\Lambda B)s_j^2$, and KD amplifies a previous discrepancy by
at most $(1+s_j/\tau)(1+\tau\Lambda s_j)$. The empty product is one.
The analogous statement for real data with $\sum_js_j=T$ implies
$$\|z_n^{KD}-z_n^{DK}\|_\tau
 \le(A+\tau\Lambda B)T|\pi|e^{(1/\tau+\tau\Lambda)T}. \tag{H3}$$
[same_launch and mesh_cost](https://github.com/arivero/newtonlean/blob/3101e7f14c21dad0ee2e074efd4efc8c5fd697f3/ModernLib/Diagnostic/LipschitzResponse.lean#L414-L488)
prove (H2) and the upper bound $T|\pi|$ times the full product for
the sum, with the acceleration and velocity bounds needed on DK alone.
[read_schedule](https://github.com/arivero/newtonlean/blob/3101e7f14c21dad0ee2e074efd4efc8c5fd697f3/ModernLib/Diagnostic/HarmonicResponse.lean#L30-L43)
projects the represented schedule to the scalar recurrence when its
first acceleration depends on the first coordinate alone (reading:
compiled proofs and kernel replay). The real exponential in (H3)
is a separate step.

The existing
[GeneralForcePolygonCurve.polygonMap_uniform_convergence](https://github.com/arivero/newtonlean/blob/3101e7f14c21dad0ee2e074efd4efc8c5fd697f3/ModernLib/Polygon/GeneralForcePolygonCurve.lean#L84-L96)
(reading: statement and proof)
constructs a uniformly convergent position polygon on its own binary
time and Cauchy-quotient representations, under a regional
CentralOracle, force-sampling, confinement and short-window
conditions. It is not already the general one-dimensional global
$C^{1,1}$ result in Target A: arbitrary partitions, external real-time
identification and general noncentral forces remain separate.
To connect the models one must additionally instantiate a compatible
sample oracle, identify completed coordinates and velocities with
real $q,p/m$, prove that (H2)'s bounds hold, and show the two limits
agree. The axis-embedded harmonic oscillator is a suitable special
case; general $V$ need not define an inward central force.

The
[Reverse/Classical/ClassicalTrajectory.lean](https://github.com/arivero/newtonlean/blob/3101e7f14c21dad0ee2e074efd4efc8c5fd697f3/Reverse/Classical/ClassicalTrajectory.lean)
interfaces of the general chain assume trajectories, free dynamics, the
momentum--velocity relation and additive impulses; the
[QuantumTheory](https://github.com/arivero/newtonlean/blob/3101e7f14c21dad0ee2e074efd4efc8c5fd697f3/Reverse/Parent/QuantumKKFamily.lean)
carrier has no Hilbert-space or operator structure (reading: both
sets of declarations). Targets A--F
could provide evidence for restricted, explicitly embedded versions of
some of these interfaces. They do not automatically discharge the
interfaces for arbitrary composite bodies or prove a quantum gravity
parent. Historical Newton propositions keep their given-trajectory
premise; none of these modern targets is a historical premise.

For context only, the mathlib documentation lists
[Picard--Lindelöf](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Analysis/ODE/ExistUnique.html),
[Schwartz Fourier analysis](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Analysis/Distribution/SchwartzSpace/Fourier.html),
and [Brownian-motion definitions](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Probability/BrownianMotion/Basic.html).
Those pages are not a claim that this project has, or may import, the
needed version or all operator-theoretic results. Under the present
core-only rule, a full quantum development must construct its analytic
foundations or remain explicitly conditional; a dependency expansion
requires separate user direction. In either route, check the actual
compiled theorem types and axiom dependencies at the pinned toolchain.

### 10.1 What the free fibre supplies

In §§10.1–10.4 the symbol $a$ changes role from the acceleration in
(H0)–(H3). Here $a>0$ denotes a supplied action, $m>0$ a mass, $J$ a prescribed
momentum impulse and $h$ a time step. On $L^2(\mathbb R)$ use
$Q=x$, $P=-ia\partial_x$ with their maximal multiplication and
Fourier-multiplication domains. The common Schwartz space is invariant
under
$$
 D_h=\exp[-ihP^2/(2ma)],\qquad K_J=\exp[iJQ/a].
$$
In the momentum transform with kernel
$(2\pi a)^{-1/2}e^{-ipx/a}$, $Q=ia\partial_p$ and $D_h$ multiplies
by $e^{-ihp^2/(2ma)}$. Differentiating this multiplier and the position
multiplier of $K_J$ gives
$$
 D_h^*QD_h=Q+hP/m,\qquad D_h^*PD_h=P,\qquad
 K_J^*QK_J=Q,\qquad K_J^*PK_J=P+J .                            \tag{H4}
$$
Schwartz invariance follows since derivatives of each phase have
polynomial growth. The identities also hold on $D(Q)\cap D(P)$ by
the same weak derivatives. Thus the real means move by
$(q,p)\mapsto(q+hp/m,p+J)$ for one drift and a prescribed impulse.
Each axis of the planar model has the same formulas. Free motion is
the case $J=0$.

For a quadratic potential $m\omega^2Q^2/2$, replace $K_J$ by
$K_h^V=e^{-ihm\omega^2 Q^2/(2a)}$. In the product $K_h^V D_h$
the kick adds $-hm\omega^2(Q+hP/m)$ to momentum. Both the observables
and their means therefore follow (H0) exactly. This supplies a
state-dependent central force on the plane for the isotropic quadratic
model. A prescribed translation in (H4) alone would leave the force
schedule free.

**Source convention.** The pinned PaperLib
[Schwartz momentum](https://github.com/google-deepmind/formal-papers/blob/b2c4f738f3933a9eb0929fd7f27a98fd92eaa729/PaperLib/Analysis/UnboundedOperator/HeisenbergAlgebra.lean#L136-L148)
is $-i\partial_x$. Its
[maximal operators](https://github.com/google-deepmind/formal-papers/blob/b2c4f738f3933a9eb0929fd7f27a98fd92eaa729/PaperLib/Analysis/UnboundedOperator/HeisenbergAlgebra.lean#L613-L706)
use angular Fourier conjugation. The
[commutator and linear canonical formulas](https://github.com/google-deepmind/formal-papers/blob/b2c4f738f3933a9eb0929fd7f27a98fd92eaa729/PaperLib/Analysis/UnboundedOperator/HeisenbergAlgebra.lean#L805-L875)
act on Schwartz inputs embedded into $L^2$. For the pair $(Q,P/a)$,
the drift matrix has upper-right entry $ha/m$ and the quadratic
kick matrix has lower-left entry $-hm\omega^2/a$. The other two
off-diagonal entries are zero and the diagonals are one. Multiplying
the second observable by $a$ gives the physical shears.
[Metaplectic covariance](https://github.com/google-deepmind/formal-papers/blob/b2c4f738f3933a9eb0929fd7f27a98fd92eaa729/PaperLib/Analysis/Metaplectic/Operator.lean#L729-L744)
conjugates a time-frequency shift by the implementer and its inverse.
The [polynomial composition theorem](https://github.com/google-deepmind/formal-papers/blob/b2c4f738f3933a9eb0929fd7f27a98fd92eaa729/PaperLib/Analysis/Microlocal/MoyalPolynomial.lean#L1433-L1438)
uses parameter one. Reading for these links: source definitions and
theorem passages. No upstream dependency enters the rational build.
The explicit multipliers here fix the phases and the inhomogeneous
translation directly. No independent build or transitive axiom audit
of PaperLib is claimed.

**From kinetic energy to the four records.** For the supplied
zero-inverse-light-speed fibre use $K(p)=|p|^2/(2m)$. For every vector
$u$ the centred difference is exactly
$$
 \frac{K(p+u)-K(p-u)}2=u\cdot p/m .                              \tag{H5}
$$
Choose fixed units for the rational inputs. The map from each
represented fraction to the reals sends its numerator and positive
denominator to their real quotient. It factors through the normalized
rational value, preserves order, addition, multiplication and division
by a nonzero mass, and is applied coordinatewise. The two unit
directions in (H5) give the velocity in those coordinates. For every
rational centre there is a translated, modulated normalized Gaussian
with exactly those real means. Induction using (H4) shows that the
means at all rational vertices equal the images of the rational
recurrence. This uses rational masses, times, impulses and initial
centres in fixed units, and rational squared frequency when a trap
is used. The wave functions and general quantum expectations need
no rational encoding.

[QuadraticCOM](https://github.com/arivero/newtonlean/blob/3101e7f14c21dad0ee2e074efd4efc8c5fd697f3/Reverse/Classical/QuadraticCOM.lean)
constructs the trajectory record (1) from $q+tv,p$, proves uniform
increments and conserved momentum (2), and obtains the velocity
relation (3) by (H5) from the actual fibre kinetic theorem. It
constructs (4) by choosing momentum translations. The resulting
[free model satisfies all six law predicates](https://github.com/arivero/newtonlean/blob/3101e7f14c21dad0ee2e074efd4efc8c5fd697f3/Reverse/Principia/Laws.lean#L85-L98)
(reading: module and corollary, compiled and kernel replayed).
The interface takes the stable sector and its fibre as inputs. Choosing
Hamiltonian centre transport and the external impulse law specifies
a model. The real calculation (H4) justifies these choices in that
model. The trajectory record itself puts no bound on a packet.
The general many-body reduction still needs its dynamical hypotheses.

### 10.2 Localization on all prefixes of an arbitrary grid

Choose position and momentum units $q_*,p_*>0$ and time unit $t_*$.
In this subsection the variables are dimensionless, with
$S_{\rm CM}=q_*p_*$, $\varepsilon=a/S_{\rm CM}$, dimensionless mass
$m=m_{\rm phys}q_* /(p_*t_*)$ and $[Q,P]=i\varepsilon I$.
The position and velocity scales can be chosen to give $m=1$.
Below $h_j=t_{j+1}-t_j$ and $Q,P$ are in the chosen dimensionless
units until §10.4.
Fix the dimensionless force, launch and time window when comparing
$\varepsilon$. Increasing the action unit in a physical family needs
these uniform mechanical controls. Evaluation at inverse light speed
zero has no implication about convergence from finite light speeds.

Use a Gaussian with symmetrized covariance $\varepsilon\Sigma_0$,
$\Sigma_0+i\mathcal J/2\ge0$, with $\mathcal J$ the canonical
symplectic matrix. For the pure isotropic case $\Sigma_0=I/2$.
For any quadratic cells and prescribed translations, (H4) gives
$R_j=S_jR_0+d_j$ for $R=(Q,P)^t$ and each prefix. Here $S_j$ is in
momentum coordinates, obtained from the velocity matrix by conjugating
by $\operatorname{diag}(1,m)$. Subtract the means and symmetrize to
obtain
$$
 \bar R_j=S_j\bar R_0+d_j,\qquad
 \Sigma_j=\varepsilon S_j\Sigma_0 S_j^t .
$$
Conjugating $e^{i\xi\cdot R}$ gives the translated characteristic
function at $S_j^t\xi$, so the Wigner density remains Gaussian.
For a real symbol $f$ with bounded Hessian, taking its Gaussian Wigner
pairing (ordinary Weyl expectation for Schwartz symbols), Taylor's
formula and the vanishing first centred moment give
$$
 |\langle\operatorname{Op}^W_\varepsilon(f)\rangle_j-f(\bar R_j)|
 \le \tfrac12\varepsilon\|\nabla^2f\|_\infty
                          \operatorname{tr}(S_j\Sigma_0 S_j^t).   \tag{H6}
$$
The inequality also holds for the quadratic-form pairing defined by
this integral for symbols of at most quadratic growth. No joint
probability law for noncommuting measurements is asserted.

For free drift with $\Sigma_0=I/2$ the trace per coordinate is exactly
$\varepsilon(2+(t_j/m)^2)/2$ and the determinant is $\varepsilon^2/4$.
Prescribed impulses affect only the centre. For a mass-one oscillator
write $L=\omega^2$. Each column in position and velocity has sum of
absolute values at most
$$
 G_j(\tau,L)=\prod_{i<j}(1+h_i/\tau)(1+\tau Lh_i)
 \le e^{(1/\tau+\tau L)T}                                      \tag{H7}
$$
when $\tau=1$. Indeed the first factor bounds the drift and the second
bounds the kick in the norm $|q|+\tau|v|$. Thus the trace per pair
is at most $\varepsilon G_j(1,L)^2$. For fixed positive mass the
coordinate conjugation costs at most
$\max(m,1/m)$ in the matrix norm. For general $\Sigma_0$ use
$\operatorname{tr}(S\Sigma_0 S^t)\le\|S\|_2^2\operatorname{tr}\Sigma_0$
with the Euclidean operator norm, bounded by the Frobenius norm using
the same column bounds. This is uniform in every prefix and every
positive subdivision up to fixed $T$. The isotropic planar drift
and force split into two such copies.

**Actual Lipschitz steps.** Let $V$ be real $C^{1,1}$ with globally
$L$-Lipschitz acceleration $F=-V'/m$. Put $U=P/m$. Compare with
the drift-first classical vertices $(q_j,v_j)$, taking initial
means $(q_0,mv_0)$. For any unit state in $D(Q)\cap D(P)$ let
$u_j=\|(Q-q_j)\psi_j\|$ and $v_j^{\rm err}=\|(U-v_j)\psi_j\|$.
The two factors preserve this domain. The kick's weak derivative
adds a multiplier of at most linear growth, and the Fourier drift
has the corresponding momentum estimate. The drift carries the
position deviation to the new vertex and the kick leaves position
unchanged. By spectral calculus,
$\|(F(Q)-F(q))\psi\|\le L\|(Q-q)\psi\|$. Hence
$$
 u_{j+1}\le u_j+h_jv_j^{\rm err},\qquad
 v_{j+1}^{\rm err}\le v_j^{\rm err}+h_j L u_{j+1},\qquad
 u_j+\tau v_j^{\rm err}\le G_j(\tau,L)(u_0+\tau v_0^{\rm err}).
                                                                    \tag{H8}
$$
This compares deviations to the classical polygon itself. It allows
non-Gaussian states and keeps $\tau>0$ independent of the mesh.

For the ODE $\dot q=v,\dot v=F(q)$, global Lipschitz continuity gives
a unique solution. Along it take $A=\sup_{[0,T]}|F(q)|$ and
$B=\sup_{[0,T]}|v|$. A cell starting on that solution has position
error at most $Ah^2/2$ by twice integrating acceleration. The
velocity error is at most $LBh^2/2+LAh^3/2$, by comparing the
force integral with the exact right-endpoint force, then moving the
endpoint by the drift error. Stability (H7) and summation therefore
bound the weighted error of the quantum means from the ODE by
$$
 e^{(1/\tau+\tau L)T}\left[
 u_0+\tau v_0^{\rm err}
 +\tfrac12(A+\tau LB+\tau LAT)T|\pi|\right].                    \tag{H9}
$$
For the isotropic packet the first two terms total
$(1+\tau/m)\sqrt{\varepsilon/2}$. The same norm bounds also control
Weyl tests (3) by the spectral inequality
$\|(e^{iX}-1)\psi\|\le\|X\psi\|$ applied to the centred linear
combination of $Q,P$, then integration against $|\widehat f|$.
For an $L^2$ spread relative to a classical point one needs no
positivity of the Wigner distribution for this argument. For a
quadratic force the means are exact on the polygon, so (H6) and
the classical part of (H9) give $O_T(\varepsilon+|\pi|)$ for smooth
bounded tests with bounded first two derivatives. The
[corner example](lipschitz-certificate-quantum-lift.md#5-why-the-square-root-rate-cannot-generally-be-improved)
(reading: dilation proof) explains the square-root rate under the
weaker hypothesis. These limits allow every joint schedule.
A common rate in the physical action alone would require further
uniformity in the choice of units.

[NewtonLean, LipschitzResponse](https://github.com/arivero/newtonlean/blob/3101e7f14c21dad0ee2e074efd4efc8c5fd697f3/ModernLib/Diagnostic/LipschitzResponse.lean)
(reading: full module, Lean 4.34.1 build and kernel replay) proves
the rational stability recurrence, the last bound in (H8) **given
the first two scalar inequalities**, and the harmonic trace bound
for the prescribed two covariance columns. It also proves
$G_j\le 2^{2^n}$ whenever $2(1/\tau+\tau L)T\le2^n$ and
$t_j\le T$. For the short case, multiplying the product by
$1-(1/\tau+\tau L)t_j$ gives at most one by successive applications
of $(1-x-y)(1+x)\le1-y$ for $x,y\ge0$. Compare each scalar factor
$1+x$ with $(1+x/2)^2$ to iterate. This argument halves numbers
in an estimate. It does not replace a trajectory by its refinement.
The operator domains, Wigner pairing and real analytic limits in
(H4)–(H9) are written derivations.

### 10.3 The ordered coordinate response at a Lipschitz force

Keep the units of §10.2. For a Schwartz launch $\psi$ of centre
$(q_0,mv_0)$ let $\psi_s=e^{imsQ/\varepsilon}\psi$, giving initial
velocity $v_0+s$. Write $Q_\pi$ for the final Heisenberg position
and $J_\pi(s)=\langle[Q,Q_\pi]\rangle_{\psi_s}/i$ as a form, using
$\langle Q\psi_s,Q_\pi\psi_s\rangle-\langle Q_\pi\psi_s,Q\psi_s\rangle$
for the commutator expectation. The path is differentiable in the
common first-moment graph domain and the finite factors act continuously
there. Thus
$$
 \partial_s\langle Q_\pi\rangle_{\psi_s}=mJ_\pi(s)/\varepsilon.
$$
For $d>0$, denote by $b_\pi(d)$ the classical final position difference
for the two launches at $s=d,0$, divided by $d$. Their initial errors
$E_0=u_0+\tau v_0^{\rm err}$ are identical. Integrating the derivative
and using (H8) at the two ends gives
$$
 \left|\frac{m}{\varepsilon d}\int_0^d J_\pi(s)\,ds-b_\pi(d)\right|
 \le \frac{2G_n(\tau,L)E_0}{d}.                                \tag{H9a}
$$
For restoring slopes in $[-L,0]$, use the [arbitrary-grid response
bounds](rotation-composition-universality.md#response-on-an-arbitrary-drift-first-grid)
(reading: (R1)–(R2)). For example when $5LT^2<24$, the average
normalized response has positive lower bound
$T(1-5LT^2/24)-2G_n E_0/d$ whenever this expression is positive.
The approximation error tends to zero uniformly in the grid if
$E_0/d\to0$. Comparison to an ODE secant via (H9) also requires
$|\pi|/d\to0$ for bounded launches by that estimate. These lower
bounds concern the response divided by the trial action.

**Pointwise response with one more derivative.** Suppose in addition
$F'$ is $M$-Lipschitz. Use the isotropic pure packet
$\psi=(\pi\varepsilon)^{-1/4}\exp[-(x-q_0)^2/(2\varepsilon)
+imv_0(x-q_0)/\varepsilon]$. Remove the scalar modulation phase by
using $Q-q_0$ instead of $Q$. At zero shift the initial derivative
is $N\chi$, where
$$
 N=m/\sqrt{2\varepsilon},\qquad
 \chi=i\sqrt{2/\varepsilon}(Q-q_0)\psi .
$$
This first Hermite packet is a unit vector. Its initial position
and momentum second moments about the same centre are three times
those of $\psi$, by direct integration and differentiation of the
Gaussian. Write $E_0(\chi)=\sqrt3 E_0(\psi)$ for the corresponding
weighted error. For the classical derivative $b_\pi(0)$ with respect
to initial velocity,
$$
 \left|mJ_\pi(0)/\varepsilon-b_\pi(0)\right|
 \le \tau M N E_0(\chi) E_0(\psi) T G_n(\tau,L)^2
 =O_T(\sqrt\varepsilon).                                       \tag{H9b}
$$
Indeed the differentiated mean starts at $(0,1)$ in position and
velocity. It follows the classical linearized drift exactly. At a
kick expand $F$ at the drifted classical point $x$. The constant
term has zero derivative by normalization. The linear part gives
$F'(x)$ times the position derivative. The remaining force derivative
is bounded by
$$
 M N\|(Q-x)\chi_{\rm drift}\|\,\|(Q-x)\psi_{\rm drift}\| .
$$
This follows by pairing the two evolved packets against the Taylor
remainder, bounded by $M|Q-x|^2/2$, and using Cauchy–Schwarz with one
position factor on each. Both norms satisfy (H8) through this drift.
Multiplication by $\tau h_j$ and propagation through the remaining
cells cost at most $\tau h_j M N E_0(\chi)E_0(\psi)G_n^2$ since all
amplification factors are at least one. Summation gives (H9b).
For linear $F$ the remainder vanishes identically.
The discrete classical derivative also converges to the ODE derivative
at rate $O_T(|\pi|)$ on bounded launches. Apply the local integration
estimate of (H9) to the enlarged position and variation system
$\ddot q=F(q)$, $\ddot b=F'(q)b$ on a common bounded tube. Both
variations are bounded there by (H7) and the corresponding continuous
Gronwall bound. The acceleration pair is Lipschitz there by the
hypothesis on $F'$, and its drift-first update is exactly the
differentiated cell. This step does not differentiate an error bound.

**A corner test.** Take $F(q)=-k\max(q,0)$ with $k>0$, two steps
$h,s>0$, and the isotropic packet at rest at zero. The terminal
position is
$$
 Q+(h+s)P/m-khs\,(Q+hP/m)_+ .
$$
The positive part uses spectral calculus. The drifted quadrature has
a symmetric continuous Gaussian law, and a velocity shift translates
it by $h$ times that shift. Its mean positive part has derivative
$h/2$ at zero shift by dominated convergence. Thus the normalized
ordered response is $h+s-ks h^2/2$ at every $\varepsilon>0$.
The right and left classical slopes are $h+s-ks h^2$ and $h+s$.
Uniform mean localization alone cannot choose either one-sided
derivative. This is a fixed-grid test of the stronger inference.

### 10.4 A final momentum test for a nonlinear Lipschitz spring

A nonconstant globally Lipschitz spring suffices to compare the two
action constants on a fixed short interval, **using only the final
momentum bracket**. The states needed for the test include translated
localized packets. The result holds on every subdivision of that
interval. It uses no intermediate commutation assumption. It extends
the [harmonic reversed-grid calculation](rotation-composition-universality.md#a-spring-tested-only-at-the-last-vertex)
(reading: (R1)–(R3)). The exact harmonic formula gives a longer
window and a state-independent scalar defect.

**Mechanical prescription and domain.** Take one coordinate per body,
$Q_i=x_i$, $P_i=-ia_i\partial_i$ on $L^2(\mathbb R^2)$, first with
$a_i>0$. Work in physical units. Let $H$ be the constant positive
definite symmetric inverse kinetic matrix, $e=(1,-1)^t$,
$r=e^t Q$, $v=e^t HP$, $\gamma=e^t He$, $P_\Sigma=P_A+P_B$.
Let $f=V'$ be $L$-Lipschitz. The impulse on A is $-h f(r')$.
From $r_0=r,v_0=v$ prescribe
$$
\begin{aligned}
 r_{j+1}&=r_j+h_jv_j,&v_{j+1}&=v_j-\gamma h_j f(r_{j+1}),\\
 P_A^\pi&=P_A-\sum_j h_j f(r_{j+1}),&P_B^\pi&=P_\Sigma-P_A^\pi .
\end{aligned}                                                    \tag{H10}
$$
The final kick belongs to the sum. Each $r_j$ in the functional
calculus is a self-adjoint position. The following construction
specifies the rows even if the full map fails compatibility.

Use the common domain $\mathcal D=H^1\cap D(|x|)$ with the sum graph
norm. Put $\lambda=e^t\operatorname{diag}(a_A,a_B)He$, so
$[r,v]=i\lambda I$ initially on Schwartz space. If $\lambda\ne0$,
use the relative free and kick factors
$$
 \exp[-ihv^2/(2\lambda)],\qquad
 \exp[-ih\gamma V(r)/\lambda].
$$
The first acts by a Fourier phase and the second by a position phase.
The weak derivatives of both phases grow at most linearly, so they
and their inverses preserve $\mathcal D$ continuously. Differentiation
gives (H10) for the conjugated relative pair, including for negative
$\lambda$. This realizes the **relative** recursion. Conjugation of
each individual momentum by these factors need not give (H10)'s
two individual impulses. For $\lambda=0$ the translation generated
by $v$ leaves $r$ fixed, so the pair strongly commutes. Use the
classical recursion in their joint spectral calculus. All its
coordinates grow at most linearly in the initial pair at each finite
grid. In either construction the displayed sums define symmetric
maps $\mathcal D\to L^2$ bounded in the graph norm. This also follows
directly from the growth estimate for $f$ in the recursion.

Define the defect using forms, with inner product linear in the second
slot, by
$$
 \mathcal C_\pi=\sup_{\psi\in\mathcal S,\ \|\psi\|=1}
 |\langle P_A^\pi\psi,P_B^\pi\psi\rangle
       -\langle P_B^\pi\psi,P_A^\pi\psi\rangle|.
$$
Allow an infinite supremum. If the two final momenta are joint unitary
conjugates of the initial ones on these inputs then this form vanishes,
by strong commutation of the initial momenta. The form does not assume
that products of two unbounded final momenta act on every test state.

**Translation test.** Set $b=a_A-a_B$ and
$\psi_s=e^{-isP_\Sigma}\psi$. The translation vector is $(a_A s,a_B s)$,
so the initial relative position moves by $bs$ and the relative velocity
is unchanged. The path is differentiable in $\mathcal D$ for Schwartz
input. Differentiating $\langle P_A^\pi\rangle_{\psi_s}$ gives the
displayed form without absolute values divided by $i$, since
$P_\Sigma=P_A^\pi+P_B^\pi$. Therefore
$$
 |\langle P_A^\pi\rangle_{\psi_s}-\langle P_A^\pi\rangle_\psi|
 \le |s|\mathcal C_\pi .                                        \tag{H11}
$$
The parameter $s$ has inverse momentum units. In fact only relative
translations over a finite **physical** distance need to be tested.
Let $T_d$ translate the first coordinate alone by $d$ and $U_c$
translate both by $c$. Then $\psi_s=U_{a_Bs}T_{bs}\psi$.
Both $P_i$ and $r$ commute with $U_c$. The relative factors or the
joint calculus above preserve this symmetry. Thus the mean and the
defect form have the same values on $\psi_s$ as on $T_{bs}\psi$.
Equivalently the derivative of the mean along $T_d\psi$, multiplied
by $b$, is the defect form divided by $i$ there. This uses a pure
relative potential with constant kinetic matrix. A trap breaking
common translation symmetry would require another argument.

Choose $x\ne y$ with $f(x)\ne f(y)$ and a normalized real Schwartz
packet with initial relative centre $x$, zero mean velocities,
$\|(r-x)\psi\|=u$ and $\|v\psi\|=v_*$. For $b\ne0$ take
$s=(y-x)/b$. The translated packet has the same two errors about $y$.
Let $M=\max(|f(x)|,|f(y)|)$ and put
$$
 U_T=\frac{u+Tv_*+\gamma M T^2/2}{1-\gamma LT^2/2},
 \qquad \gamma LT^2<2.
$$
For either input the maximum over vertices of
$\|(r_j-x)\psi\|$ (with the corresponding centre and state) is at
most $U_T$. Indeed every earlier kick at $t_{j+1}$ contributes
$-\gamma h_j(t-t_{j+1})f(r_{j+1})$ to position at $t$.
The right-endpoint sum of $h_j(t-t_{j+1})$ is at most $t^2/2$.
Spectral calculus bounds each force norm by $M$ plus $L$ times
the maximum error, which can be absorbed. Each mean impulse then
differs from $-T f(x)$ or $-T f(y)$ by at most $TLU_T$. By (H11),
$$
 \frac{\mathcal C_\pi}{T}\ge
 |a_A-a_B|\,\frac{(|f(y)-f(x)|-2LU_T)_+}{|y-x|}.               \tag{H12}
$$
It holds trivially for $b=0$. Choose $u$ with
$2Lu<|f(y)-f(x)|/2$, then fix the packet before taking $T$ small.
The resulting $v_*$ is finite. Thus one fixed positive time works
uniformly in the partition. For varying actions in a bounded range
the same spatial packet gives a uniform upper bound on $v_*$ at fixed
$H$. Even as $b\to0$ the supremum in (H12) can be restricted to
$T_d\psi$ between $d=0$ and $d=y-x$. A restricted state model must
admit these packets or supply another comparison.

Taking $T\downarrow0$ first with a fixed packet, then $u\downarrow0$
and finally the supremum of the force secants, gives
$$
 \liminf_{T\downarrow0}\ \inf_{\pi\text{ on }[0,T]}
             \mathcal C_\pi/T\ \ge |a_A-a_B|\operatorname{Lip}(f).
$$
A constant force just translates the momenta and has zero defect
for arbitrary constants. The sharp coefficient at short times for
a linear force agrees with (R3).

**A longer window under a lower slope bound.** Suppose
$0<l\le(f(y)-f(x))/(y-x)\le L$ globally for $y>x$.
Compare two classical relative launches $d>0$ apart with common
velocity. Divide their position difference by $d$. It starts at one
and remains between $1-\gamma Lt^2/2$ and one at all vertices for
$\gamma LT^2\le2$, by the same impulse sum and induction. The
difference of the impulses on A thus has magnitude at least
$lTd(1-\gamma LT^2/2)$. The rational proof
[impulse_secant](https://github.com/arivero/newtonlean/blob/3101e7f14c21dad0ee2e074efd4efc8c5fd697f3/ModernLib/Diagnostic/LipschitzResponse.lean#L74-L83)
uses acceleration $F=-\gamma f$ and bounds the relative velocity
difference (reading: proof and preceding invariant, kernel replayed).

Now compare each translated quantum packet to its own classical launch
using (H8) on the relative recursion with Lipschitz constant $\gamma L$.
The spectral and triangle estimates work on the initial vector in
the Heisenberg picture as well. Each mean impulse error is at most
$TL e^{(1/\tau+\tau\gamma L)T}(u+\tau v_*)$ for any $\tau>0$.
This bound is independent of the separation $d$. In (H11) take
$|s|=d/|b|$ with the appropriate sign and send $d\to\infty$. This
proves, for the unrestricted translates,
$$
 \mathcal C_\pi\ge |a_A-a_B|\,lT(1-\gamma LT^2/2).
                                                                    \tag{H13}
$$
This step uses global force control and unrestricted separation.
The fixed-pair estimate (H12) is available when the lower slope is
zero. For example $f(r)=kR\tanh(r/R)$ with $k,R>0$ has zero
infimum slope and a positive secant from $0$ to $R$.
Both tests permit the common action to shrink freely. For equal
positive constants the actual two-body phases with the physical
kinetic energy and $V$ implement the joint prescription. For a common
zero the corresponding classical drift and kick remain defined.
Neither the comparison nor its localization premise excludes that
classical branch.

## 11. Ordering at finite mesh and in the joint limit

**Result, written derivation, 2026-10-28; no priority claim.** The
ordering difference has three distinct levels: the two finite maps
are different; either order, even mixed cell by cell, reaches the
same *specified* quantum Hamiltonian when the mesh goes to zero at
fixed $\hbar$; yet their quantum vectors need not approach the same
ray along every joint $\hbar$, mesh limit. The common classical
limit of the two schemes was already established in the
[ODE lesson](balaban-ode-lesson.md), including mixed orders.

### 11.1 Fixed action and finite products

For each $\hbar>0$, use the quantum operators of §2. With
$V\in C^{1,1}$ and $V'$ globally Lipschitz, allow **either**
$D_sK_s$ or $K_sD_s$ in each cell. For every fixed $\hbar,T>0$ there
is a finite $C_{\hbar,T}$ such that every such mixed product obeys
$$
 \|S_{\hbar,\pi}^{\rm mixed}(T)f-U_\hbar(T)f\|_2
 \le C_{\hbar,T}|\pi|\,\|N_\hbar f\|_2,\quad f\in D(N_\hbar). \tag{I1}
$$
The proof swaps the kinetic and potential factors in the
[lift](lipschitz-certificate-quantum-lift.md), equations (11a)--(13).
The commutator changes sign but not norm; the same graph-growth
exponents bound both orders. Apply either local bound on each cell and
telescope along the exact orbit. Density and unitarity extend strong
convergence to all $L^2$ states. Neither (I1) nor its constant asserts
uniformity as $\hbar\to0$.

At finite $s$ the products generally differ. For a smooth subquadratic
$V$ and $f\in\mathcal S$, their second-order strong expansion is
$$
 (D_sK_s-K_sD_s)f
 =-\frac{s^2}{\hbar^2}[T_\hbar,V(Q)]f+o(s^2)
 =\frac{is^2}{2m\hbar}
       \big(P_\hbar V'(Q)+V'(Q)P_\hbar\big)f+o(s^2). \tag{I1a}
$$
The remainder is for a fixed $\hbar$ and vector; no operator-norm
Baker--Campbell--Hausdorff expansion for these unbounded operators is
asserted.

For the coherent Gaussian (1), the spread and comparison estimates
(A2) also hold with the corresponding mixed classical polygon. In a
drift-first cell, apply the kick after the drift: the force deviation
is bounded by $L$ times the position spread *after* that drift, at most
$(1+s\omega)W_j$. This gives the same upper recurrence as in the lift:
$$
 \begin{aligned}
 W_{j+1}&\le(1+s_j\omega)
          \left(1+\frac{s_jL}{m\omega}\right)W_j,\\
 e_{j+1}&\le(1+s_j\omega)
          \left(1+\frac{s_jL}{m\omega}\right)e_j+
          \frac{s_jL}{m\omega}(1+s_j\omega)W_j.
 \end{aligned} \tag{I2}
$$
Here $e_j$ is the weighted distance between quantum means and the
classical vertices using the **same** cell orders. Thus the bounds
(A2) are valid for every mixed order. The ODE lesson gives the
independent $O(|\pi|)$ classical polygon error. Both time-order
schemes therefore recover the same classical means and smooth Weyl
observable values for every joint $\hbar,|\pi|\to0$.

For a uniform step $s$ the finite classical maps are conjugate:
$$\operatorname{DK}_s
 =K_s^{\rm cl}\operatorname{KD}_s(K_s^{\rm cl})^{-1},\qquad
 (\operatorname{DK}_s)^n
 =K_s^{\rm cl}(\operatorname{KD}_s)^n(K_s^{\rm cl})^{-1}. \tag{I3}
$$
Exactly the same algebra holds for the quantum unitaries:
$(K_sD_s)^n=K_s(D_sK_s)^nK_s^{-1}$. This is not equality on the
same initial state: the conjugacy changes the endpoint
identification. It gives no single conjugator for general unequal
steps. The two first-order symplectic Euler choices and their
adjoint relation are established in the
[variational-integrator literature](https://escholarship.org/uc/item/9wm0q93j)
(symplectic Euler example read).

### 11.2 Exact distinguishability under a constant force

Fix $m,\omega,T>0$, $F\ne0$, $q_0,p_0\in\mathbb R$ and
$V(q)=Fq$. On $\mathcal H=L^2(\mathbb R)$, start both products from
the same Gaussian (1). For any positive partition write
$$
 A_\pi=\sum_js_j^2,\quad
 \Delta q_\pi=\frac{F}{m}A_\pi,\quad
 C_\pi=\frac{F^2}{2m}\sum_js_j^2(2T-t_j-t_{j+1}). \tag{I4}
$$
Let $\psi_{KD}$ use kick first in every cell and $\psi_{DK}$ use
drift first in every cell. With the $\hbar$-scaled momentum transform
$\widehat\psi(p)=(2\pi\hbar)^{-1/2}\int e^{-ipq/\hbar}\psi(q)dq$,
the **exact** relation is
$$
 \widehat\psi_{DK}(p)
 =e^{-i(C_\pi+\Delta q_\pi p)/\hbar}
   \widehat\psi_{KD}(p). \tag{I5}
$$
Consequently
$$
 \left|\langle\psi_{KD},\psi_{DK}\rangle\right|
 =\exp\!\left[-\frac{\omega F^2}{4m\hbar}A_\pi^2\right],\quad
 \inf_{\theta\in\mathbb R}
   \|\psi_{KD}-e^{i\theta}\psi_{DK}\|_2^2
 =2\!\left(1-e^{-\omega F^2A_\pi^2/(4m\hbar)}\right). \tag{I6}
$$
Indeed, in momentum space a kick sends $\widehat\psi(p)$ to
$\widehat\psi(p+Fs)$ and a drift multiplies it by
$e^{-isp^2/(2m\hbar)}$. At cell $j$, the drift momentum in the
kick-first product is $p+F(T-t_{j+1})$ and in the drift-first product
it is $p+F(T-t_j)$. Subtracting the accumulated quadratic phases gives
(I5). Both final momentum densities are Gaussian with variance
$\hbar m\omega/2$; their characteristic function gives (I6).

For the uniform partition $s=T/n$, take $\hbar_n=\kappa s^2$
with any fixed $\kappa>0$. Then $A_\pi=Ts$ and
$$
 \inf_\theta\|\psi_{KD}-e^{i\theta}\psi_{DK}\|_2^2
 =2\!\left(1-e^{-\omega F^2T^2/(4m\kappa)}\right)>0
 \quad\text{for every }n. \tag{I7}
$$
Nevertheless, both momentum means are $p_0-FT$; their position means
are $q_{\rm cl}(T)\mp F A_\pi/(2m)$, and their position and momentum
standard deviations are $O(\sqrt\hbar)$ on $[0,T]$. Thus both
families converge to the **same** classical point for every joint
schedule, while their rays can remain separated, or even become
orthogonal when $A_\pi^2/\hbar\to\infty$.

The distinction between semiclassically uniform observable accuracy and
wavefunction accuracy is itself established; see
[Fang--Qu](https://doi.org/10.1137/25M1777098) (abstract read). The
calculation here compares the two specified first-order products
directly and gives their exact overlap.

For $F\ne0$, (I6) says ray distance tends to zero exactly when
$A_\pi/\sqrt\hbar\to0$. A ray test ignores the scalar factor in (I5):
convergence of rays does not by itself control relative phase or
interference. At fixed $\hbar$, $A_\pi\le T|\pi|\to0$, and the phase
in (I5) also vanishes on the relevant state. This is a real
finite-resolution ordering effect, not a different fixed-action
continuum Hamiltonian. It complements the
[polygon phase note](cut-measure-newton.md#weyl-lifting-and-polygon-phases), which treats different
histories with matching classical endpoints and a residual scalar
phase. The present endpoints differ at finite mesh. No literature
priority is claimed for (I5)--(I7).

### 11.3 Operator ordering is a further question

The previous result assumes the **same** operator
$H_\hbar=P_\hbar^2/(2m)+V(Q)$. It does not settle factor-ordering
ambiguities when a classical Hamiltonian contains mixed functions of
position and momentum. For a concrete target, take
$f(q)=2+\cos q$, and on Schwartz space define
$$
 H_\hbar^{(1)}=\frac1{2m}P_\hbar f(Q)P_\hbar,\qquad
 H_\hbar^{(2)}
 =\frac1{4m}\big(f(Q)P_\hbar^2+P_\hbar^2f(Q)\big). \tag{I8}
$$
Both are symmetric and have the same classical symbol
$f(q)p^2/(2m)$, but the exact operator identity on Schwartz space is
$$
 H_\hbar^{(1)}-H_\hbar^{(2)}
 =\frac{\hbar^2}{4m}f''(Q)
 =-\frac{\hbar^2}{4m}\cos Q. \tag{I9}
$$
The first operator has its standard nonnegative uniformly elliptic
self-adjoint realization on $H^2(\mathbb R)$; the second is its
bounded self-adjoint perturbation by $+\hbar^2\cos Q/(4m)$. For any
Schwartz initial state the difference of their initial momentum
derivatives is $-\hbar^2\langle\sin Q\rangle/(4m)$, which need not
vanish. Thus a common classical symbol alone does not determine a
unique finite-$\hbar$ dynamics. In more general path integrals,
time-slicing and factor ordering can interact: see
[Dewey (1990)](https://doi.org/10.1103/PhysRevA.42.32) and
[Bastianelli--Schalm--van Nieuwenhuizen (1998)](https://doi.org/10.1103/PhysRevD.58.044002)
(abstracts read). No general uniqueness of the quantum lift follows.

Targets (I1)--(I9) are written proof/verification targets, not compiled
Lean theorems. Formalizing (I5)--(I7) also requires the scaled Fourier
transform, Gaussian normalization and characteristic function, and
the phase-space/ray norm conventions to be defined rather than
assumed as the conclusion.

## 12. Consequence for STATE

The finite impulse-order comparison is reached. The free model
constructs the four rational records from the supplied fibre and
specified dynamics. The packet and nonlinear spring arguments add
uniform finite-grid tests under explicit assumptions on states,
force and observables. The remaining positive-action question is
why admissible preparations would require a positive unscaled ordered
reading. A verified Hilbert-space construction and the dynamics of
general composites remain open. The constant-force calculation
separates fixed-action slice independence from joint-limit
distinguishability and from operator-ordering ambiguity. The universal
lifting conjecture, positive-action necessity and the four-dimensional
gauge construction remain open.
