# Quantum preparations select continuations at a bounded Newton cusp

**Result, 2026-10-27; written derivation, unrefereed.** For the bounded
$C^1$ cusp potential already used in the
[preparation-floor note](newton-cusp-preparation-floor.md), there are
two explicit coherent-state families with the **same position density**
at $t=0$, the same limiting phase-space point $(0,0)$, and the same
limiting incoming trajectory for $t<0$. Their unique Schrödinger
evolutions have different outgoing semiclassical limits for $t>0$:
one rebounds on the positive side and the other crosses to the negative
side. The preparations differ by a momentum shift tending to zero.
Their normalized superpositions yield any prescribed mixture of the
two outgoing point measures.

The result is local in time and uses the specified logarithmically
shrinking preparation. It neither classifies every possible
preparation nor selects a waiting-time distribution. It shows
explicitly that the limiting incoming phase-space history alone does
not determine the outgoing limit of these quantum families. The
positive value of $\hbar$ is supplied, not derived.

For three finite central forces that agree on a moving circle, the
terminal radii impose a common-preparation inequality. A positive
classical distribution with the stated spread in initial conditions
gives a mean score at most $2/3$. A squeezed state has a three-quadrature
terminal-radius score $1/2+\sqrt7/(8\sqrt\pi)>2/3$. The
continuum transfer in (28) holds uniformly for fixed profiles, bounded
boosts and bounded positive action ratios, including ratios going to
zero. This is a relative action test. The common trajectory still admits
a classical completion if the preparation restriction is dropped.

This phenomenon has substantial prior art. [Athanassoulis--Paul,
Theorem 2.1 and Lemma 5.3](https://arxiv.org/pdf/1011.1651)
(theorem statements and relevant passages read) treat splitting and
one-dimensional cutoff $-|q|^{1+\theta}$ potentials, including
$\theta=1/2$, with detailed assumptions on phase-space preparations.
[Chabu, Theorem 1.12 and Proposition 3.1](https://arxiv.org/pdf/1608.03716)
(statements and surrounding discussion read) exhibit the same
incoming semiclassical history with distinct outgoing histories, and
mixtures, for the conical potential $-|q|$. In Theorem 1.12 the two
initial profiles can be chosen equal, so identical initial position
densities also occur in that conical example. The present calculation
uses the repository's smoother $C^1$ cusp and explicit Gaussian
preparations; exact coverage by the cited rough-potential theorems is
not settled and no literature priority is claimed.

## 1. Potential, initial data and target trajectories

Use dimensionless calibrated units, $m=1$, and choose $R>0$ and a
smooth even cutoff $\chi$ equal to one on $[-R,R]$ and zero outside
$[-2R,2R]$. Put
$$
 V(q)=-\frac23|q|^{3/2}\chi(q),\qquad
 F(q)=-V'(q),\qquad
 H_\hbar=-\frac{\hbar^2}{2}\partial_q^2+V(Q).\tag{1}
$$
$V$ and $F$ are bounded, $V\in C^1$, and on $|q|\le R$,
$F(q)=\operatorname{sgn}(q)\sqrt{|q|}$. The bounded-perturbation
theorem gives a self-adjoint $H_\hbar$ on $H^2(\mathbb R)$ for every
$\hbar>0$. Write $F_*=\|F\|_\infty$, and fix $T>0$ so small that
$F_*T^2/2<R/4$. All mean trajectories considered below remain in
$|q|<R/2$ for small $\hbar$.

There are constants $C_0,C_1>0$, depending on the fixed cutoff, such
that for all $x$ and all $q\ne0$,
$$
 |F(x)|\le C_0\sqrt{|x|},\qquad
 |F(x)-F(q)|
   \le C_1(1+|q|^{-1/2})\,|x-q|.\tag{2}
$$
For $|x-q|\le |q|/2$, the second bound follows from the derivative
of the square-root force and the smooth cutoff. Otherwise use the
first bound and $|x-q|\ge |q|/2$. This is a Lipschitz bound anchored
at $q\ne0$, **not** a global Lipschitz bound at the cusp.

For $0<\hbar<e^{-1}$ set
$$
 a_\hbar=\frac1{\log(1/\hbar)},\qquad
 g_{\hbar,k}(q)=(\pi\hbar)^{-1/4}
 \exp\!\left[-\frac{(q-a_\hbar)^2}{2\hbar}
     -\frac{i k a_\hbar^{3/4}(q-a_\hbar)}{\hbar}\right].\tag{3}
$$
Choose a fixed $K>0$ with
$$K^2>\max\{16\sqrt2\,C_0,\;16/3\}.\tag{4}$$
The two preparations are $g_{\hbar,0}$ and $g_{\hbar,K}$.
Both have exactly the same Gaussian position density and
$\operatorname{sd}Q=\operatorname{sd}P=\sqrt{\hbar/2}$.
Their means are
$$
 (q,p)=(a_\hbar,0),\qquad
 (q,p)=(a_\hbar,-K a_\hbar^{3/4}),\tag{5}
$$
both converging to $(0,0)$. The classical energies of these
**centres** are respectively
$-\frac23a_\hbar^{3/2}$ and
$(K^2/2-2/3)a_\hbar^{3/2}$: both vanish, but their signs differ.

Let $z_+(t)=(t^4/144,t^3/36)$ for $-T\le t\le T$, and let
$$
 z_\times(t)=
 \begin{cases}
  (t^4/144,t^3/36),&t\le0,\\
  (-t^4/144,-t^3/36),&t\ge0.
 \end{cases}\tag{6}
$$
The first trajectory returns to the positive side, while the second
crosses to the negative side. Both follow the same incoming path,
arrive at $(0,0)$ at $t=0$, and satisfy the cusp Newton equation.

**Theorem.** Let $\psi_{\hbar,k}(t)=e^{-itH_\hbar/\hbar}g_{\hbar,k}$.
For $k=0,K$, the packet means and the position and momentum standard
deviations converge uniformly on $[-T,T]$:
$$
 \begin{aligned}
 (\langle Q\rangle_{\hbar,0},\langle P\rangle_{\hbar,0})
       &\longrightarrow z_+(t),\\
 (\langle Q\rangle_{\hbar,K},\langle P\rangle_{\hbar,K})
       &\longrightarrow z_\times(t),\\
 \operatorname{sd}Q_{\hbar,k}(t)+\operatorname{sd}P_{\hbar,k}(t)
       &\longrightarrow0.
 \end{aligned}\tag{7}
$$
In particular, the Weyl expectations of every
$b\in C_c^\infty(\mathbb R^2)$ converge uniformly to $b(z_+(t))$ and
$b(z_\times(t))$, respectively.

## 2. A mean and spread estimate with an anchored force

Suppress the subscripts, let $q(t)=\langle Q\rangle$,
$p(t)=\langle P\rangle$, and write
$W(t)=\operatorname{sd}Q(t)+\operatorname{sd}P(t)$.
The standard Ehrenfest identities and Cauchy--Schwarz give
$$
 \dot q=p,\qquad \dot p=\langle F(Q)\rangle,\qquad
 D^+W\le\operatorname{sd}P+\operatorname{sd}F(Q).\tag{8}
$$
These identities hold as quadratic-form identities for the present
$H_\hbar$: $V\in W^{1,\infty}$, the Gaussian lies in
$D(Q)\cap H^2$, and the required weighted and $H^1$ domains are
preserved by the bounded-force evolution. They can be obtained by
regularizing $Q,P$ and removing the cutoffs.

For $q(t)\ne0$, (2) gives
$$
 \operatorname{sd}F(Q)
 \le\|[F(Q)-F(q)]\psi\|
 \le L(q)\operatorname{sd}Q,\quad
 L(q):=C_1(1+|q|^{-1/2}),\tag{9}
$$
and also $|\langle F(Q)\rangle-F(q)|\le L(q)W$.
Consequently
$$
 D^+W\le[1+L(q)]W,\qquad W(0)=\sqrt{2\hbar}.\tag{10}
$$
On an interval reached from the initial time without a cusp crossing,
if $|q|\ge a_\hbar/2$ and its length is at most $2T$, (10) gives
$$
 W(t)\le\sqrt{2\hbar}\,e^{C_T/\sqrt{a_\hbar}},\qquad
 \int L(q(t))W(t)\,dt
    \le C_Ta_\hbar^{-1/2}\sqrt\hbar\,
                  e^{C_T/\sqrt{a_\hbar}}
    =o(a_\hbar^N)\tag{11}
$$
for every fixed $N>0$. Here and below $C_T$ may change from line to
line but is independent of $\hbar$. This super-polynomial smallness
in $a_\hbar$ is why the logarithmic separation in (3) is convenient.
After the controlled passage in §3, its additional factor
$e^{Ca_\hbar^{-1/4}}$ can be absorbed into $e^{C_T/\sqrt{a_\hbar}}$,
so the same form of bound applies on the outgoing interval.

On the positive side, $F(q)\ge0$ within the chosen core. For
$g_{\hbar,0}$ at positive times, or either preparation at negative
times, (11) and (8) bootstrap $q(t)\ge a_\hbar/2$: the total
force-bias error is $o(a_\hbar)$, whereas the force itself pushes
away from the cusp in the appropriate time direction. On those
intervals compare $(q,p)$ with the classical solution from (5).
The field is Lipschitz on $q\ge a_\hbar/2$ with constant
$O(a_\hbar^{-1/2})$. Gronwall and (11) show that their phase-space
distance is
$$O\!\left(a_\hbar^{-1/2}\sqrt\hbar\,
              e^{C_T/\sqrt{a_\hbar}}\right)=o(a_\hbar^N)
 \quad\text{for every fixed }N.\tag{12}$$
The displayed constant $C_T$ absorbs the additional Gronwall factor.

## 3. The transmitted packet crosses the cusp

It remains to control the $k=K$ preparation while its mean passes
through $q=0$, where (11) cannot be used with a fixed cutoff.
Start at $q=a_\hbar$ and $p=-Ka_\hbar^{3/4}$. Bootstrap, until the
first arrival at $q=-a_\hbar$, the two inequalities
$$W\le a_\hbar,\qquad p\le-\frac K2a_\hbar^{3/4}.\tag{13}$$
While $|q|\le a_\hbar$, the first inequality and (2) imply
$$
 |\langle F(Q)\rangle|\le C_0\sqrt{\mathbb E|Q|}
 \le C_0\sqrt{2a_\hbar}.\tag{14}
$$
The second inequality bounds the passage time by
$4a_\hbar^{1/4}/K$. In that time the total change in $p$ is at most
$(4\sqrt2 C_0/K)a_\hbar^{3/4}$, which is strictly below
$(K/2)a_\hbar^{3/4}$ by (4).

The same velocity bound makes the singular coefficient integrable:
$$
 \int_{\rm passage}|q(t)|^{-1/2}\,dt
 \le \frac{2}{K a_\hbar^{3/4}}
        \int_{-a_\hbar}^{a_\hbar}|q|^{-1/2}\,dq
 =\frac8K a_\hbar^{-1/4}.\tag{15}
$$
The mean crosses zero at most once, so (10) holds away from that
single time; apply it on the two sides and use continuity at the
crossing. It follows that
$$W\le\sqrt{2\hbar}\,e^{C a_\hbar^{-1/4}}=o(a_\hbar).\tag{16}$$
The inequalities (13) therefore close by continuity. The exit time
$\tau_\hbar$ satisfies $\tau_\hbar=O(a_\hbar^{1/4})$, and at exit
$$q(\tau_\hbar)=-a_\hbar,\qquad
 -\tfrac{3K}{2}a_\hbar^{3/4}
 \le p(\tau_\hbar)\le-\tfrac K2a_\hbar^{3/4}.\tag{17}$$

After this exit the force is negative in the chosen core. The same
bootstrap as in §2 keeps $q\le-a_\hbar/2$ and makes (11)--(12) valid
against the classical solution started at the **actual** exit mean
(17). No self-adjoint Hamiltonian with a regularized potential is
substituted for (1).

## 4. The classical limits and the mixtures

The zero-energy positive-side arrival solves
$\dot q=-\sqrt{\frac43q^{3/2}}$. Integration gives
$$
 |t|=\int_0^{q(t)}
 \frac{ds}{\sqrt{\frac43s^{3/2}}}
 =2\sqrt3\,q(t)^{1/4},\qquad
 q(t)=\frac{t^4}{144}.\tag{18}
$$
For the $k=0$ centre, energy conservation gives on either side of
$t=0$
$$
 |t|=\int_{a_\hbar}^{q_a(t)}
 \frac{ds}{\sqrt{\frac43(s^{3/2}-a_\hbar^{3/2})}}.\tag{19}
$$
The part from $a_\hbar$ to $2a_\hbar$ is $O(a_\hbar^{1/4})$;
on the remainder the integrand is bounded by $Cs^{-3/4}$ and tends
to the integrand in (18). Thus (19) tends to (18).

For $k=K$ at negative times, and for its outgoing classical comparison
after (17), the analogous integral has denominator
$$
 \sqrt{u_\hbar^2+\frac43(s^{3/2}-a_\hbar^{3/2})},
 \qquad u_\hbar\asymp a_\hbar^{3/4}.\tag{20}
$$
Condition (4) ensures $u_\hbar^2\ge(4/3)a_\hbar^{3/2}$ in the
outgoing case, so the integrand is dominated by $Cs^{-3/4}$; it tends
to the one in (18). At the entrance for negative times, $u_\hbar$ is
exactly $Ka_\hbar^{3/4}$ and the same argument applies. The exit-time
shift tends to zero. Energy conservation gives the corresponding
momentum limits, and the bounds in §§2--3 supply (7), including a
uniform estimate on the shrinking passage interval.

The overlap of the two initial Gaussians is
$$\langle g_{\hbar,0},g_{\hbar,K}\rangle
 =\exp\!\left[-\frac{K^2a_\hbar^{3/2}}{4\hbar}\right]
 \longrightarrow0.\tag{21}$$
It remains unchanged by unitary evolution. For $0\le\lambda\le1$ and
fixed $\theta$, normalize
$$
 \Psi_{\hbar,\lambda,\theta}(0)
 \propto\sqrt\lambda\,g_{\hbar,0}
       +e^{i\theta}\sqrt{1-\lambda}\,g_{\hbar,K}.\tag{22}
$$
For any $b\in C_c^\infty(\mathbb R^2)$, the Fourier representation of
Weyl quantization and
$\|(e^{iA}-1)\psi\|\le\|A\psi\|$ show that
$$
 \|[\operatorname{Op}^W_\hbar(b)-b(z_k(t))]
                         \psi_{\hbar,k}(t)\|\longrightarrow0
 \quad\text{uniformly for }|t|\le T,\tag{23}
$$
using (7). Thus the cross term in a Weyl expectation equals
$b(z_k(t))\langle\psi_{\hbar,0},\psi_{\hbar,K}\rangle+o(1)$ and
vanishes uniformly. The pure states (22) have the semiclassical limit
$$
 \lambda\delta_{z_+(t)}+(1-\lambda)\delta_{z_\times(t)}.\tag{24}
$$
For $t\le0$ this is a single point on the common incoming path; for
$t>0$ it has the prescribed two branch weights. The result does not
assert that the finite-$\hbar$ Wigner function is nonnegative.

## Three central forces on the same moving circle

**6.1 Sol Max, 2026-11-19.** Use the mass $m$, length $R$, inverse
time $\omega$ and reference action $S_0=mR^2\omega$ of the
[moving-circle construction](balaban-ode-lesson.md#tangent-orbits-under-the-two-impulse-orders).
Use dimensionless radii $r$ and time $t$. Write $y=r-1$,
$b=e^{-20}$, $L(y)=\log(1/|y|)$ and
$\alpha(y)=y(L(y)^4-2L(y)^3)$, with $\alpha(0)=0$.
Consider the three finite inward accelerations of magnitude

$$
 g_\kappa(r)=r^{-3}-\kappa^2\alpha(y),\quad |y|\le b,
 \qquad \kappa\in\{1/2,1,3/2\}.                                  \tag{25}
$$

Continue each by the linear core and inverse-square exterior of (C1),
matching the values at the ends of the annulus. All three are positive
on the annulus and have bounded $C^1$ potentials $U_\kappa$ with
$U_\kappa'=g_\kappa$. Each gives the same circular orbit with unit
speed and unit normal acceleration. Thus the tangent displacement in
Lemma X on that orbit is identical for the three laws. As in (C1) each
is a reciprocal two-body force. Their Poisson densities can be signed.

Fix $0<T<1/40$. The two immediate radial departures at $T$ are
$1\pm e^{-1/(\kappa T)}$. Fix one smooth $0\le f\le1$ equal to zero
for $r\le1-e^{-2/T}/2$ and one for $r\ge1+e^{-2/T}/2$. Write
$p_\kappa$ for the expectation of $f$ at $T$ after choosing that force.
Count an outward departure for the two extreme forces and an inward
departure for the middle force. The observable is

$$
 \mathcal P=\tfrac13(p_{1/2}+1-p_1+p_{3/2}).                      \tag{26}
$$

### What a common Newtonian preparation permits

Let $d\downarrow0$, $\ell=\log(1/d)$ and
$X=(r_0-1)/d$, $V=p_{r,0}/(d\ell^2)$ in dimensionless variables.
Admit any common positive initial law with $(X,V)$ tight and
$(\gamma-1)/(d\ell^4)\to0$ in probability, where $\gamma$ is squared
specific angular momentum. Require that no subsequential limiting law
charges $(X,V)=(0,0)$. An initial scaled position marginal with an
atomless limit already ensures this. Dependence between $X$ and $V$,
and any choice of an admissible continuation at a nonunique state,
are allowed. Then

$$
                  \tfrac13\le\liminf\mathcal P
                 \le\limsup\mathcal P\le\tfrac23 .                \tag{27}
$$

Indeed in time $u=t\ell^2$ the radial equation
$r''=\kappa^2\alpha(y)+(\gamma-1)/r^3$ gives
$y/d\to X\cosh(\kappa u)+(V/\kappa)\sinh(\kappa u)$ on bounded
$u$ intervals for convergent initial data. This follows from the
uniform scaled force estimate in [(C8)–(C9)](balaban-ode-lesson.md#which-part-of-the-initial-preparation-leaves-on-each-side).
Where $V+\kappa X\ne0$ the ray leaves immediately on its sign.
After a fixed inner time it has signed displacement $\ge c d$ and
positive signed velocity. The signed acceleration is then at least
$\kappa^2\alpha(|y|)/2$, including a perturbation
$|\gamma-1|=o(d\ell^4)$. The level estimate (C4) excludes waiting.
Compactness and the limiting energy equation
$|y'|=\kappa|y|L(y)^2$ give the stated terminal radius.

For $(X,V)\ne(0,0)$ the three numbers $V+\kappa X$ are ordered in
$\kappa$, and at most one vanishes. The middle lies between the
extremes. The sum in (26) is between one and two pointwise, even
assigning any score in $[0,1]$ to a vanishing number. For a sequence
of laws take a joint weak limit of the scaled inputs and three bounded
scores along a subsequence. The scores may be coupled conditional on
the common initial data. The sign conclusion holds uniformly on compact
sets away from each dividing line, and the common origin has zero
limiting mass. Integrating proves (27).

### A squeezed radial preparation in continuum quantum dynamics

Let $\epsilon=a/S_0=d^2\ell^2$ and let $k$ be the integer nearest
$1/\epsilon$. Use the same normalized angular mode $e^{ik\theta}/\sqrt{2\pi}$
in all three evolutions. Its squared centrifugal coefficient in radial
$L^2(dr)$ is $\gamma=\epsilon^2(k^2-1/4)=1+O(\epsilon)$.
In that space use initial radial amplitude proportional to
$d^{-1/2}\chi(r-1)\phi((r-1)/d)$, where $\|\phi\|_2=1$,
$\phi$ is Schwartz, and $\chi$ is a smooth cutoff equal to one on
$|y|\le b/2$ and zero on $|y|\ge3b/4$. The corresponding planar
amplitude includes $r^{-1/2}$. The angle is uniform. The incoming
scaled radial position has limiting density $|\phi|^2$, and the radial
velocity scale is $d\ell^2$. The product of the position and momentum
units is the trial action. The actual standard deviations also depend
on $\phi$.

**Continuum transport theorem (26 December 2026, continuation of
6.1 Sol Max).** For the specified three Hamiltonians and every fixed
normalized Schwartz profile the terminal expectation satisfies

$$
  p_\kappa\longrightarrow
  \int_0^\infty\left|\widehat{\exp(i\kappa X^2/2)\phi}(\xi)\right|^2d\xi
  =\langle\phi,\mathbf1_{(0,\infty)}(\Pi+\kappa Q)\phi\rangle ,
  \quad Q=X,\quad\Pi=-i\partial_X .                              \tag{28}
$$

Here the Fourier transform is unitary with kernel
$e^{-i\xi X}/\sqrt{2\pi}$. Equation (28) is the step transferring a
quadrature to a fixed macroscopic position score.

**Exit from the inner region.** On the annulus the effective potential
$W=U_\kappa+\gamma/(2r^2)$ satisfies

$$
 W(1+y)-W(1)=\tfrac{\gamma-1}{2}\big((1+y)^{-2}-1\big)
              -\tfrac{\kappa^2}{2}y^2L(y)^4 .                    \tag{29}
$$

In $X=y/d$, $u=t\ell^2$, remove the constant phase. The kinetic
operator is $\Pi^2/2$ and the potential is (29) divided by $d^2\ell^4$.
On the cutoff support its difference from $-\kappa^2X^2/2$ is bounded
by $C(1+|X|^3)/\ell+Cd|X|/\ell^2$. For $|X|\le1$ use boundedness
of $|X|^2|\log |X||^j$, $1\le j\le4$. For $1\le|X|\le b/d$ use
$0\le\log|X|/\ell\le1$. Let $G_\kappa(u)$ be the inverted oscillator
group and put $u_*=(\log\ell)/20$. The exact linear Heisenberg evolution
bounds its third position moment in norm by $C_\phi e^{3\kappa u}$ and
its momentum norm by $C_\phi e^{\kappa u}$. Applying Duhamel to
$\chi(dX)G_\kappa(u)\phi$ for $0\le u\le u_*$ costs $o(1)$ because
$u_* e^{3\kappa u_*}/\ell\to0$ and the cutoff commutator costs
$O(u_*(d e^{\kappa u_*}+d^2))$. The cutoff keeps the comparison in
the domain of the radial half-line operator. The removed norm tends
to zero by the same position bound.

At $u_*$ put $B=\sinh(\kappa u_*)/\kappa$ and $A=\cosh(\kappa u_*)$.
The exact quadratic propagator gives, up to a constant phase,

$$
 G_\kappa(u_*)\phi(X)= B^{-1/2} e^{i A X^2/(2B)}
       \widehat{e^{i A Q^2/(2B)}\phi}(X/B).
$$

This is the standard metaplectic kernel for the linear Hamiltonian
flow with upper row $(A,B)$.
[Nicola and Trapasso, Theorem 2.5](https://iris.polito.it/retrieve/72e5ea46-6226-42f1-b494-80940b4b02b8/NT_CMP20_rev.pdf)
(quadratic Fourier kernel) and [Schubert, Vallejos and Toscano,
Appendix A.3.1](https://arxiv.org/pdf/1112.4056) (quadratic
propagation). In the coordinate
$\xi=y/D$, $D=dB$, the envelope converges in Schwartz space to
$\widehat{\exp(i\kappa Q^2/2)\phi}$. The radial phase has slope
$p_r=\ell^2(A/B)y$. Thus on each side of the circle it points away
from the circle.

**Transport to the terminal radius.** We prove this step directly for the
continuous flow. The [impulse estimates (C11)–(C12)](balaban-ode-lesson.md#quantum-transport-through-the-circle)
concern a different dynamics. No convergence of those impulses is used.

Keep a smooth cutoff of the exit envelope supported on
$\eta<|\xi|<M$, with $0<\eta<M$ fixed. Let $t$ now denote elapsed
physical time in dimensionless units since the exit, and $R(t,x)$
the ray launched from $r=x$. Its initial velocity is the phase
gradient just found. The following proof also allows an affine
initial velocity whose derivative lies between $c\ell^2$ and
$C\ell^2$ and whose signed value divided by $\kappa |x-1|\ell^2$
lies between two positive constants. Assume
$|\gamma-1|=o(D\ell^4)$.

Put $q=|R-1|$, $q_0=|x-1|$. On either side, as long as
$q_0\le q\le b$, the outward acceleration is at least
$\kappa^2 qL(q)^4/2$ for small $d$, since $qL(q)^4$ is increasing
there. Consequently the sign cannot change. Energy conservation in
(29) gives
$$
 \dot q^2=\dot q_0^2+\kappa^2(q^2L(q)^4-q_0^2L(q_0)^4)
          +O(|\gamma-1|(q-q_0)).
$$
The error is little-oh of the positive potential difference uniformly,
by its derivative. Since $L(q_0)/\ell\to1$ uniformly, the speed is
bounded above and below by fixed positive multiples of $qL(q)^2$.
The time to $\sqrt d$ is $O(1/\ell)$ by integrating $dq/(qL^2)$.
On $[\sqrt d,b]$ the launch energy divided by $q^2L(q)^4$ tends
uniformly to zero, so $\dot q/(\kappa qL(q)^2)\to1$. The first
arrival time at $b$ therefore tends to $1/(20\kappa)>T$.
At the prescribed terminal time the two signed radii converge
uniformly to $1\pm e^{-1/(\kappa T)}$. These estimates include the
vanishing delay $u_*/\ell^2$.

**Jacobi estimates at width $D$.** Write $F=-W'$ and
$(J,H,I)=(R_x,R_{xx},R_{xxx})$. Along the retained rays
$F'=\kappa^2\alpha'-3(\gamma-1)/R^4>0$.
We have $J(0)=1$, $J'(0)=\ell^2 A/B$ for the original phase, and zero initial data
for $H,I$ and their time derivatives. Thus $J''=F'J$ implies
$J\ge1$ and $J$ is increasing. Put
$$
 t_1=4000\log\ell/\ell^2,\qquad t_2=2t_1 .
$$
While $q\ge\eta D$, $|\ddot q|\le C\ell^4 q$. Comparison with
the constant-coefficient growing solution gives
$q(t)\le CD\exp(C\ell^2t_2)<\sqrt d$ up to $t_2$.
Thus $L(q)\ge\ell/2$. Differentiation gives
$\alpha'=L^4-6L^3+6L^2\ge L^4/2$ in the annulus. Both $q$ and
$J$ dominate their starting values at any time $v$ times
$\cosh(\ell^2(t-v)/\sqrt{200})$ for $v\le t\le t_2$.
In particular
$$
 q(t)\ge D\ell^8\quad(t\ge t_1),\qquad
 J(v)/J(t)\le C\ell^{-8}\quad(v\le t_1,\ t\ge t_2).
$$
All bounds stop at the prescribed terminal time. Constants can depend
on the envelope cutoffs and $T$.

The zero-data Green kernel for $\partial_t^2-F'(R)$ is
$J(t)J(v)\int_v^t J(w)^{-2}dw\le(t-v)J(t)/J(v)$.
The sources for $H,I$ are $F''J^2$ and $F'''J^3+3F''JH$.
With $D_2=D|F''|$, $D_3=D^2|F'''|$, $E_2=D|H|/J^2$,
$E_3=D^2|I|/J^3$ and $P=J(v)/J(t)$, this gives
$$
 \begin{aligned}
 E_2(t)&\le\int_0^t(t-v)P D_2(v)\,dv,\\
 E_3(t)&\le\int_0^t(t-v)P^2(D_3+3D_2 E_2)(v)\,dv .
 \end{aligned}
$$
Differentiating (25) on each side gives
$D_j\le C[D^{j-1}+\ell^3(D/q)^{j-1}]$ for $j=2,3$.
Up to $t_2$ use $P\le1$ and $\ell^3t_2^2=o(1)$, first for $E_2$
and then for $E_3$. For $t\ge t_2$ the part $v\le t_1$ gains
$\ell^{-8}$ and the later integrands have $D_j=O(\ell^{-5})$.
Applying these bounds in order gives $E_2+E_3=O(\ell^{-5})$
there. In particular no derivative is taken through the cusp.

**Closing the norm estimate.** Transport the phase by the action
integral and the amplitude by
$A_t(R(t,x))=D^{-1/2}a_d((x-1)/D)J^{-1/2}$.
The map is injective on each interval and the cutoffs vanish near its
endpoints. The phase satisfies Hamilton–Jacobi by differentiating
the action with its initial phase. Applying $J^{-1}\partial_x$
twice to the amplitude gives $D^{-5/2}J^{-1/2}$ times
$$
 \frac{a_d''}{J^2}-\frac{2DH}{J^3}a_d'
 +\left(\frac{5D^2H^2}{4J^4}-\frac{D^2I}{2J^3}\right)a_d .
$$
Here primes on $a_d$ are in the initial scaled variable.
The Jacobian cancels in the squared norm. The eikonal and transport
equations leave only the amplitude Laplacian in the Schrödinger
residual. Thus by unitarity the norm error is at most
$$
 \frac{\epsilon}{2}\int\|\partial_r^2 A_t\|_2\,dt
 \le C\frac{\ell^2}{B^2}(t_2+T\ell^{-5})=o(1).
$$
Indeed $B$ grows like $\ell^{\kappa/20}/(2\kappa)$. The two terminal
supports lie in disjoint constant regions of $f$. Their squared norms
are their initial cutoff masses. The missing initial norm can be made
arbitrarily small by first taking $d\downarrow0$, then shrinking the
excluded interval at zero and increasing the outer cutoff. Unitarity
and $\|f\|_\infty\le1$ control the resulting expectation error by twice
the missing norm for norm-bounded states. This proves (28), including
its spectral form by conjugating momentum with the quadratic phase.

One can use a single moving point as the limiting launch. Replace
the constant angular amplitude by $d^{-1/4}g(\theta/\sqrt d)$,
with a fixed unit-norm smooth $g$ supported in $(-1,1)$, and retain
the factor $e^{ik\theta}$. Position and velocity now converge to
$(1,0)$ and $(0,1)$, respectively. Indeed the radial derivative in
the momentum norm costs $O(\epsilon/d)=O(d\ell^2)$, and the angular
envelope costs $O(\epsilon/\sqrt d)$ in angular momentum. In the
Fourier sum the probability of $|n-k|>M/\sqrt d$ is at most
$\|g'\|^2/M^2$. The remaining sectors have the same radial initial
profile and $\gamma-1=O_M(\epsilon/\sqrt d)$. In the inner potential
comparison this replaces $Cd|X|/\ell^2$ by
$C_M\sqrt d\,|X|/\ell^2$, still giving $o(1)$ in norm by $u_*$.
The outer force and Jacobi estimates are uniform for these sectors
since $\epsilon/\sqrt d=o(D\ell^4)$. Orthogonality for the radial readout and then $M\to\infty$ extend (28) to this localized launch.


### A common preparation with score above two thirds

Write $L_\kappa=\Pi+\kappa Q$ and $s=(\sqrt3/2)^{1/2}$. The pair
$Q'=sL_{3/2}$ and $P'=2s(L_{1/2}+L_{3/2}/2)/\sqrt3$ has
$[Q',P']=i$. Its three quadratures at angles $0,2\pi/3,4\pi/3$ are
$sL_{3/2},sL_{1/2},-2sL_1$. Equation (28) therefore identifies the limiting radial score (26) with the Tsirelson three-quadrature score. Take $\phi$ in the oscillator
number basis of $(Q',P')$ to be

$$
 \phi=\frac1{\sqrt2}\left(\frac4{\sqrt{21}}|0\rangle
          -|3\rangle+\sqrt{\frac5{21}}|6\rangle\right).
$$

This is Schwartz by metaplectic covariance. The published score of
this specific state is approximately $0.687>2/3$.
[Tsirelson, §1](https://arxiv.org/pdf/quant-ph/0611147) (original
oscillator sign problem) and [Zaw and Scarani, Eq. (3) and Fig. 2](https://arxiv.org/pdf/2212.06017)
(state and score, passage). Equations (25)–(29) give the same
strict excess for the limiting central-force radii. The gap persists
for all sufficiently small $d$ in this specified quantum family.
At each fixed $d>0$ its score also survives arbitrarily fine time
subdivision by the bounded-potential product formula.

For an exact check let $h_n$ be the normalized real oscillator
functions in $Q'$, with positive leading Hermite coefficients.
For even $j=0,6$ the half-line overlap with $h_3$ follows by
integrating the oscillator equations against each other:
$$
 I_{j3}=\int_0^\infty h_j h_3
 =\frac{h_j(0)h'_3(0)}{2(3-j)},\qquad
 I_{03}=-\frac1{2\sqrt{3\pi}},\quad I_{63}=\frac{\sqrt5}4 I_{03}.
$$
Here $h_6(0)/h_0(0)=-\sqrt5/4$. The even-even off-diagonal
overlap vanishes by parity and orthogonality. Thus
$P_*=1/2-(4 I_{03}+\sqrt5 I_{63})/\sqrt{21}
=1/2+\sqrt7/(8\sqrt\pi)>2/3$.

All three number states in $\phi$ have the same phase under rotation
by $2\pi/3$. Thus the three
outward probabilities in increasing $\kappa$ order are
$(P_*,1-P_*,P_*)$. If only the limiting launch point and final
radii are specified, a classical construction can reproduce this
triple. Prepare the circular point and a single uniform variable
$z\in[0,1]$ before choosing the force. For each law take the immediate
outward solution when $z$ is below its indicated probability and
the immediate inward solution otherwise. Both are exact central-force
trajectories. This preparation has $X=V=0$ with certainty. The
scaled initial position law in (27) and (28) distinguishes it.

The dimensional inputs to this comparison are $m,R,\omega$, the
trial $a=mR^2\omega\,d^2\log^2(1/d)$, the normal length $Rd$, the
radial momentum unit $mR\omega\,d\ell^2$, the fixed time $T/\omega$
and the common readout width $R e^{-2/T}$. The force and potential
units are $mR\omega^2$ and $mR^2\omega^2$. The three $\kappa$, the
cutoff ratios and the profiles are dimensionless. The angular
momentum is $k a\to S_0$ in the single mode. In the localized version
the tangential length is $R\sqrt d$ and the angular momentum spread
is $O(a/\sqrt d)$. This comparison fixes the same preparation
before the force is chosen. Its violation excludes the positive
classical preparation class in (27). Every trial action in the
construction can be made arbitrarily small.

### A quantitative bound with a common radial velocity spread

A finite common velocity spread gives a state-independent bound on
the trial action ratio. Set
$\tau=a/(S_0d^2\ell^2)>0$ and take the radial refinement at each
**fixed** $\tau$. In (28) the result is then the positive spectral
probability for $L_{\kappa,\tau}=\Pi_\tau+\kappa Q$,
$\Pi_\tau=-i\tau\partial_X$. Indeed the inner equation has
$i\tau\partial_u$ and kinetic energy $\Pi_\tau^2/2$. The same
quadratic kernel uses the Fourier transform with action $\tau$ and
phase $\kappa Q^2/(2\tau)$. Duhamel's inner error gains a fixed
factor $1/\tau$ and the outer transport error a fixed factor $\tau$.
The same convergence applies to a fixed mixed radial state by finite
Schwartz approximation in trace norm, since the scores are bounded.

Give the common preparation a signed radial momentum increment
$mR\omega\,d\ell^2 z$ in physical units. Draw $z$ uniformly on
$[-\eta,\eta]$, $\eta>0$ fixed, independently of the initial state
and the subsequent force choice.
In the canonical model the multiplier on the radial state is
$e^{izX/\tau}$. In either model this replaces the positive-sign
indicator by $F_\eta(v)=\Pr(v+z>0)$, a ramp with Lipschitz
constant $1/(2\eta)$ and $F_\eta(-v)=1-F_\eta(v)$. The classical
bound persists by conditioning on the common $z$. In particular
the continuous increment removes an atom at the common origin for
tight classical initial data. Even the circular-point construction
above must obey (27) when this boost is implemented as an actual
change of radial velocity before the force is chosen.

For any canonical state on the scaled radial line, its Husimi
distribution is a common positive law on $(X,V)$. Its marginal
along $V+\kappa X$ equals the spectral law of $L_{\kappa,\tau}$
convolved with a centered Gaussian of variance
$\tau(1+\kappa^2)/2$. This uses the isotropic coherent-state seed
with component variances $\tau/2$, the phase-space marginal formula,
and rotation of that seed. [Werner, (26)–(27)](https://www.rintonpress.com/xqic4/qic-4-67/546-562.pdf)
(covariant marginals and convolution error, passage).
Replacing a spectral marginal by this positive-law marginal changes
its ramp expectation by at most
$\sqrt{\tau(1+\kappa^2)/\pi}/(2\eta)$. The three positive-law
expectations obey the same pointwise order bound with the common
increment. Thus for the limiting boosted score $\mathcal P_\eta$,
any excess $\Delta=\mathcal P_\eta-2/3>0$ requires

$$
 \frac{a}{mR^2\omega\,d^2\log^2(1/d)}
 =\tau\ \ge\
 \frac{36\pi\,\eta^2\Delta^2}
 {(\sqrt{5/4}+\sqrt{2}+\sqrt{13/4})^2}.                         \tag{30}
$$

The explicit preparation above gives a positive excess even after
a nonzero boost spread. At $\tau=1$ its three limiting quadrature
densities are bounded by $M_\phi=\|\phi\|_1^2/(2\pi)$ by (28).
Averaging the momentum increment changes each probability by at most
$M_\phi\eta/2$. For example, taking
$\eta=(P_*-2/3)/M_\phi$ leaves an excess of at least
$(P_*-2/3)/2$. Dephasing the same three number-state populations
gives a parity-invariant mixture. All three linear quadratures then
have symmetric distributions and the boosted limiting score is $1/2$.

Equation (30) bounds the action relative to the declared preparation
area from its spread and a dimensionless probability. The uniform comparison below also covers joint decreases of the ratio and $d$ for fixed profiles. The dimensional
reference area itself tends to zero in this family. Newton's common
circular trajectory supplies the three force coefficients at launch.
It does not supply a premise requiring a positive boosted excess.

### Simultaneous decrease of the width and the trial ratio

There is a uniform version for a **fixed initial profile**. For every
fixed normalized Schwartz $\phi$, finite $\tau_0,Z_0>0$ and boost
$|z|\le Z_0$, take $\epsilon=\tau d^2\ell^2$, round the angular mode
using that $\epsilon$, and launch $e^{izX/\tau}\phi(X)$ with the same
radial cutoff as above. Then, uniformly in $0<\tau\le\tau_0$ and in $z$,
$$
 p_\kappa=\langle\phi,\mathbf1_{(0,\infty)}
     (\Pi_\tau+\kappa Q+z)\phi\rangle+o(1).
$$
This includes the localized angular launch. We prove it in two
overlapping regimes. In both, the retained angular sectors satisfy
$|\gamma-1|\le C_M\tau d^{3/2}\ell^2$.

**Ratios at least $\ell^{-1/2}$.** The scaled initial momentum
is shifted by at most $Z_0$. The inner position and momentum norm
estimates therefore hold with uniform constants, using
$\Pi_\tau$ in the linear evolution. The extra $1/\tau$ in Duhamel
costs at most $\ell^{1/2}$, so the error still vanishes since
$3\kappa/20<1/2$. For the cutoff commutator the coefficients after
division by $\tau$ are of order $d$ on $\Pi_\tau$ and $\tau d^2$
on the state.

To bound envelope derivatives independently of $\tau$, factor the
oscillator flow into a momentum shear, a dilation and free evolution.
At $u_*$ put $h=B/A$ and $U_\tau(h)=\exp(i\tau h\partial_X^2/2)$.
The exact expression up to constant phase is
$$
 A^{-1/2}
 \exp\left[\frac{i}{\tau}\left(\frac{\kappa^2 B}{2A}X^2+
                \frac zA X\right)\right]
 (U_\tau(h)\phi)(X/A-hz).
$$
Indeed the classical matrix has lower left entry $\kappa^2 B$
and determinant one. Free evolution carries the boost into translation
by $hz$. At $X=B\xi$ the scaled envelope is
$\sqrt h (U_\tau(h)\phi)(h(\xi-z))$, uniformly Schwartz since $h$
stays in a compact subset of $(0,\infty)$. The new radial phase slope
is $\ell^2(\kappa^2 h y+dz/A)$, outward with the required uniform
bounds on each retained interval. The transport proof applies with
$J'(0)=\ell^2\kappa^2h$ and the residual multiplied by $\tau$.
Since $h\to1/\kappa$, the exit sign probability tends uniformly to the
displayed spectral probability by
$U_\tau(h)^* Q U_\tau(h)=Q+h\Pi_\tau$. The uniformly bounded densities
and tails justify removing both cutoffs.

**Ratios below $\ell^{-1/2}$.** Here $\tau\to0$. Use a single phase
starting at launch, with initial momentum $z$ in the scaled equation.
Cut off smoothly to $|X|\le M$ and $|z+\kappa X|\ge\eta$.
Enlarging $M$ and shrinking $\eta$ removes arbitrarily little norm,
uniformly for the boosts. The unperturbed scaled rays
$$
 X(u)=X(0)\cosh(\kappa u)+(z/\kappa)\sinh(\kappa u)
$$
are uniformly outgoing on their selected sides at a sufficiently
large **fixed** $u=U$. Choose $U$ so both the signed position and
velocity there are bounded below by positive constants. On $[0,U]$
each zero is transverse because vanishing speed there would force both
initial coordinates to vanish, excluded by the cutoff. By compactness
the speed is bounded away from zero in one common neighbourhood of zero.

We detail the treatment of those crossings. Only on $[0,U]$ replace
$\log|X|$ in the scaled potential by
$\log\sqrt{X^2+w^2}$ with $w=\tau^{2/3}$.
Put $H_w=1+|\log w|$. On a fixed compact interval containing the
rays with a margin the potential error is $O(w^2 H_w^4)$. Indeed, use
$X^2\log(1+w^2/X^2)\le w^2$ for $|X|\ge w$ and rescale $X/w$
inside. The scaled accelerations converge uniformly there to
$\kappa^2 X$ including the centrifugal error. For example, inside
$|X|\le w$ the force is $O(wH_w^4)$ plus the modal error, and
outside it $|X|\,|\log|X||^j$ is bounded for $1\le j\le4$.
Comparison with the limiting linear equation up to first exit thus
gives uniform position and velocity convergence through $U$.

Write $G$ for the smoothed scaled acceleration. With
$P=1-\log\sqrt{X^2+w^2}/\ell$, its cusp part is
$\kappa^2 X P^3(P-2 X^2/(\ell(X^2+w^2)))$.
Hence $G'\ge0$ on this compact set for large $\ell$ and
$$
 |G^{(j)}(X)|\le C
 \frac{(1+|\log\sqrt{X^2+w^2}|)^4}{(|X|+w)^{j-1}},
 \qquad j=1,2,3 .
$$
Here $P$ is bounded below away from zero and derivatives of $P$
of order $j$ cost at most $C_j/(\ell(|X|+w)^j)$.
In the small neighbourhood the velocity of the limiting linear
ray has fixed sign and is separated from zero whenever that ray
approaches zero. A linear ray is monotone or has a single turning
point, outside a slightly enlarged neighbourhood. Using the uniform
velocity comparison there, change variables to $X$ on these passages.
The three bounds integrated in $u$ along each ray are respectively
$O(1),O(H_w^5),O(H_w^5/w)$. There is no factor proportional to the
total number of time steps.

At $U$ restore the original force. The rays have $|y|\asymp d$,
outgoing speed comparable to $d\ell^2$ and the required sign.
The energy argument gives their terminal radii. Use the same
Jacobi integrals from time zero with width $d$, $J(0)=1,J'(0)=0$.
The position and velocity derivatives match continuously at the
switch. The derivative of the force stays nonnegative, so $J\ge1$
and the ratio of earlier to later $J$ is at most one. For the early
part, $d^{j-1}|F^{(j)}|=\ell^4 |G^{(j)}|$, $dt=du/\ell^2$.
The bounds on the interval after $U/\ell^2$ through $t_2$ are as
above, now with $q\ge c d$. Growth by $\cosh$ from $U/\ell^2$
to $t_1$ and from $t_1$ to $t_2$ still gains at least $\ell^8$.
Consequently, putting $H_*=1+\log\ell+H_w$, the two Jacobi integrals
give successively
$$
 E_2=O(H_*^6),\qquad E_3=O(H_*^{12}/w)\quad (0\le t\le t_2).
$$
Indeed, the first interval costs $O(\ell^2t_2 H_w^5)$ for $E_2$,
and $O(\ell^2t_2 H_w^5(w^{-1}+\sup E_2))$ for $E_3$.
The later part costs $O(t_2^2\ell^3)$ times the respective factors
$1,1+\sup E_2$. For $t\ge t_2$, the earlier times through $t_1$
gain $\ell^{-8}$ in $E_2$ and $\ell^{-16}$ in $E_3$, while the
remaining force factors are $O(\ell^{-5})$. This gives
$E_2=O(\ell^{-5}H_*^6)$ and $E_3=O(\ell^{-5}H_*^{12}/w)$ there.
The Green estimates apply on both retained intervals without a
caustic. Their images at the switch have opposite signs and velocities
and stay disjoint.

Transporting the amplitude as above and using the potential error
only through $U$, the total norm error is bounded by
$$
 C\left[\frac{w^2 H_w^4}{\tau}
       +\tau\ell^2(t_2+T\ell^{-5})H_*^{12}/w\right]=o(1).
$$
Indeed $w^2/\tau=\tau/w=\tau^{1/3}$ and
$\log\ell\le2|\log\tau|$ here. The transported compactly supported
function lies in the radial operator domain throughout and is continuous
at the switch. Duhamel on the two intervals therefore compares it with
the original evolution, without changing the physical potential.
The terminal expectation tends to the initial probability that
$z+\kappa X>0$. The spectral expression has the same limit uniformly
in $z$ by the free shear above and $U_\tau(1/\kappa)\phi\to\phi$
in norm. This completes the uniform comparison.

The result extends to fixed density matrices by trace-norm approximation.
It supplies no uniform error for arbitrary $d$-dependent profiles.
In particular the boosted excess for a fixed profile must vanish in
positive part if $\tau\to0$ jointly with $d$. This follows also by
averaging the uniform comparison over $z$ and applying the Husimi
estimate. No fixed nonzero dimensional floor follows.

## 5. Consequence for STATE

The cusp's unique quantum evolution need not choose one classical
continuation from the limiting incoming phase-space history. Even
identical initial position densities admit distinct continuations
through vanishing momentum offsets, and coherent superpositions can
produce any mixture of the two demonstrated branches. These explicit
preparations supplement the earlier point-merger obstruction and
align with established rough-potential selection results; they do
not derive a physical preparation rule, a waiting-time selection,
or a necessary positive action constant.

Three forces sharing the same Lemma X displacement now give a
radial-position inequality for a common classical preparation.
The continuum transport estimate proves the violation for the explicit
squeezed preparation. Equation (30) gives a relative action bound.
For fixed profiles a positive boosted excess cannot persist if the trial
ratio tends to zero with the width. The discrete impulse comparison (C7)
uses other launch data and a different evolution. Whether Newton's trajectory argument independently
requires admission of those three responses remains open.
