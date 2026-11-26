# Rivero's consistency conjecture: quartic paths and central-force angles

A normalized Wigner momentum window recovers the inverse-Hessian weights
of $\delta(S')$ at a fixed mesh when the dimensionless trial action obeys
$\epsilon=o(\sigma^2)$, where $\sigma$ is the window width. Localizing the
vertex mismatch before elimination agrees with eliminating the amplitude
before localizing the retained momentum for a free vertex. On two quartic
cells, two equal-action branches give a nonzero off-diagonal weight even
after the retained momentum is localized (Theorem 1).

The quartic oscillator's real-time path integral exists as a strong
operator limit for every supplied action constant $h>0$. Branch selection
gives the classical iterated limit. In Euclidean time a positive quartic
construction has agreeing iterated limits and joint zero-resolution limits
(Theorems 2--3).

For Newton's central-force polygon, angular momentum and equal areas
survive every central kick. Requiring a separated angular phase to descend
to the angle circle gives $L=n h$, or $\oint L\,d\theta=2\pi n h$
(Theorem 4). This condition uses an additional single-valued stationary-state premise.
For one fixed orbit it permits $h=|L|/n\to0$. Hooke and Kepler radial
actions give the corresponding Keller--Maslov conditions explicitly;
even a fixed torus satisfying both conditions admits a sequence
$h\downarrow0$ (Theorem 5). These are consistency relations between a
phase constant and orbit data. Selection of one universal positive value
requires a further premise.

The tests and proofs below develop the question in
[the fifth-postulate note, §7](principia-fifth-postulate.md), using
[the time-graded groupoid](groupoid-quantum-newton-states.md#geometric-zoom-and-kernel-composition) and
[the insertion laws, §§2--3](refinement-composition-and-limit.md).
The constructions assemble established stationary phase, product formulas
and semiclassical quantization.

Source scope for the 1998 paper: (i) Theorem 1
tests a case the paper excludes: its eq. (3) is introduced "if f has
only an extremal point", so Theorem 1 shows that the restriction is
sharp, and that the dynamical eq. (5), which drops it, inherits the
problem. With unit amplitudes at the three roots the common outer phase
makes $A_\varepsilon$ itself oscillate. (ii) The paper's eq. (2), with its stated
control $y\to x$, returns eq. (1) by the substitution $y=x+\varepsilon z$: a
diagonal sum with no cross terms for any number of critical points. The
separate diagonalization the proof of Theorem 1 calls for is the
paper's own eq. (2). (iii) Theorem 4's premise is a single-valued scalar
stationary-state premise (a trivial line bundle on the angle circle),
named "coherent-state premise" in the first version by mistake. (iv) The paper itself
asserts that $h$ is arbitrary (its eqs. (9)--(10)), so Theorems 2--5
agree with it; selecting one value is the later programme's question.

Checks are internal written derivations, not independent peer review.

## 1. Two regulators and three meanings of consistency

Use mass $m>0$, duration $T>0$, fixed endpoints, and a partition
$\pi=(0=t_0<\cdots<t_N=T)$. Write $\tau_j=t_{j+1}-t_j$ and
$\varepsilon'=|\pi|=\max_j\tau_j$. The symmetric discrete action is

$$
S_\pi(q)=\sum_{j=0}^{N-1}\left\{
\frac{m(q_{j+1}-q_j)^2}{2\tau_j}
-\frac{\tau_j}{2}[V(q_j)+V(q_{j+1})]\right\}. \tag{1}
$$

The action resolution $\varepsilon$ and the constant $h$ have units of
action. Throughout this note **$h$ denotes a reduced phase constant**:
when identified with quantum mechanics, $h=\hbar$ and the ordinary Planck
constant is $h_P=2\pi h$. Time steps always use $\tau$ or $\varepsilon'$.

[Rivero 1998, eqs. (1)--(10)](https://arxiv.org/pdf/quant-ph/9803035)
(full-read, three pages) proposes a critical-point distribution, its
halved oscillatory functional, a discretization with two regulators, and
a controlled limit with arbitrary positive $h$. The control map in
eq. (6) remains unspecified. The conjectural equivalence therefore needs
both a normalization and a topology. The following definitions supply
those for the tests here.

For $d=N-1$ internal coordinates, choose a reference length $b>0$ and put
$z_j=q_j/b$, so $\partial_{z_j}S_\pi$ has action units. With a smooth
compact cutoff $\chi$, supported away from degenerate critical points,
define a genuine regularization

$$
D_{\varepsilon,\pi}(O)=
\int\frac{\chi(z)O(z)}{(2\pi\varepsilon^2)^{d/2}}
\exp\left[-\frac{|\nabla_z S_\pi(z)|^2}{2\varepsilon^2}\right]dz.
$$

The change-of-variables formula at the finitely many critical points
$z_a$ gives

$$
D_{0,\pi}(O)=\sum_a
\frac{\chi(z_a)O(z_a)}{|\det S_\pi''(z_a)|}. \tag{2}
$$

The coordinate convention and determinant weights are part of the
definition. A normalized single-branch version is the point measure
$\delta_{z_a}$. Define separately the halved functional

$$
A_{\varepsilon,\pi}(O)=
(2\pi\varepsilon)^{-d/2}\int\chi(z)O(z)e^{iS_\pi(z)/\varepsilon}\,dz.
$$

If $\chi=1$ near all retained critical points, stationary phase gives

$$
A_{\varepsilon,\pi}(O)=
\sum_a\frac{O(z_a)e^{iS_\pi(z_a)/\varepsilon+i\pi\sigma_a/4}}
{\sqrt{|\det S_\pi''(z_a)|}}+O_\pi(\varepsilon), \tag{3}
$$

where $\sigma_a$ is the Hessian signature. For one critical point,
$|A(O)|^2\to D_{0,\pi}(|O|^2)$. The complex amplitude itself needs its
critical phase removed, or the ratio $A(O)/A(1)$. For several critical
points, (3) retains cross terms. Also, a squared amplitude is quadratic
in $O$, whereas (2) is linear in its test function. Equations (2)--(3)
state precisely the limited sense in which halving recovers a Dirac
measure.

The two proposed routes are now:

1. **Classical:** take $\varepsilon\downarrow0$ at fixed $\pi$ in (2),
   or in a branch-normalized (3), then refine the resulting discrete
   stationary paths. Convergence means weak convergence on continuous
   paths, or convergence against specified cylinder observables.
2. **Controlled at fixed $h$:** use free-kernel normalization on each
   cell and integrate $e^{iS_\pi/h}$ over the new vertices. Refine with
   $h>0$ fixed. In real time, convergence means strong operator convergence
   on $L^2$, allowing distributional coordinate kernels. A finite complex
   measure of bounded variation on all continuous paths is a stronger
   requirement and is not assumed here.

The second route implements Rivero's eqs. (7)--(8). Calling it a joint
limit of the *bare* regulators requires an explicit control map. For
example, with $\eta=\varepsilon'/T_0$ dimensionless, a prescribed rescaling
$S_\pi^{\rm bare}=Z_S S_\pi$ has effective phase constant
$h_{\rm eff}=\varepsilon/Z_S$. Taking $Z_S=\eta$ and
$\varepsilon=h\eta$ keeps $h_{\rm eff}=h$. Simply substituting
$\varepsilon=h\eta$ into $e^{iS_\pi/\varepsilon}$ changes the phase to
$S_\pi/(h\eta)$; obtaining $S_\pi/h$ requires the action/control
transformation as well. This specifies the dimensional form of a possible
control map; deriving that map remains an obligation.

**Conjecture R (a sharpened version to test).** For a specified action
class, boundary data, blocking maps and normalizations, existence of a
refinement-compatible classical critical-point distribution is equivalent
to existence of its controlled oscillatory continuum functional; the
classical limit of the latter recovers the former on a stated observable
class. Every quantifier here matters. A stronger *selection conjecture*
would also require these conditions to exclude all zero-action limits,
or to select a common $h>0$. The latter claim goes beyond existence.

There are three concrete theorem forms for “consistency”:

- **Classical elimination:** on a specified noncaustic branch,
  $S_{t+s}(x,y)=\operatorname{stat}_z[S_t(x,z)+S_s(z,y)]$ for the exact
  endpoint action. A minimum replaces stationarity when the branch is a
  genuine global minimizing problem. For real-time quartic mechanics,
  the unrestricted action is unbounded below; the $(\min,+)$ law in the
  groupoid note needs this qualification. Euclidean action restores a
  minimizing problem.
- **Oscillatory composition:** $U_h(t+s)=U_h(t)U_h(s)$, with intermediate
  coordinates integrated. Eliminating a vertex by stationary phase
  produces its Hessian factor and higher corrections as well as its
  stationary action. Exact integration carries those amplitudes along.
- **Compatibility of limits:** after specifying a common observable
  functional $F_{h,\pi}$, an estimate
  $|F_{h,\pi}(O)-F_{h,0}(O)|\le r(|\pi|,h)$ plus a controlled classical
  limit is sufficient along routes where $r\to0$. Uniformity in $h$
  would justify interchanging limits. The summable-defect theorem of the
  refinement note supplies such a criterion when its norm hypotheses
  hold. Determinant weights in (2) also need compatible pushforwards;
  meshwise existence alone does not supply them.

The determinant issue has an exact local formula. Write an insertion as
$S(z,y)$ and assume $S_y(z,y_*(z))=0$ defines one branch with invertible
$S_{yy}$. Set $S_{\rm eff}(z)=S(z,y_*(z))$. Integration of the two
Euler--Lagrange delta factors gives, locally on this branch,

$$
\int\delta(S_y(z,y))\,\delta(S_z(z,y))\,dy
=\frac{\delta(\nabla S_{\rm eff}(z))}
{|\det S_{yy}(z,y_*(z))|}.
$$

Indeed the first delta fixes $y=y_*(z)$ with the displayed Jacobian,
and $\nabla S_{\rm eff}=S_z$ there. At a joint critical point the same
identity follows from the Schur complement
$\det S''=\det S_{yy}\det S_{\rm eff}''$. Classical refinement therefore
has an explicit weight to transport; stationary phase transports its
square root, signature and higher corrections.

Thus even quadratic exactness presupposes a Gaussian normalization and
appropriate topology; focal times require distributional kernels. The
quartic test below separates the three theorem forms explicitly.

### A momentum window for the critical-point functional

At fixed endpoint times and on smooth branches of the principal action,
write the action at the inserted position $q$ as
$F(q)=S_1(q_i,q)+S_2(q,q_f)$. The fixed-time boundary variation of each
stationary leg is $p_{\rm out}\,\delta q_{\rm out}-p_{\rm in}\,\delta q_{\rm in}$.
Hence $F'(q)=p_{1,\rm out}-p_{2,\rm in}$. For the discrete action (1), the
two derivatives give the same identity with the discrete endpoint momenta

$$
p_{1,\rm out}=\frac{m(q-q_i)}{\tau_1}-\frac{\tau_1}{2}V'(q),\qquad
p_{2,\rm in}=\frac{m(q_f-q)}{\tau_2}+\frac{\tau_2}{2}V'(q).
$$

The delta of the mismatch selects equality of these momenta at the vertex.
This gives a fixed-endpoint variation for the connection between the action
principle and canonical transformations asked about in
[Rivero's 2013 retrospective](https://arivero.github.io/blog/delta-de-feynman/)
(passage).

Put $q=bz$ with reference length $b>0$, and let $S(z)=F(bz)/S_0$ for a
fixed reference action $S_0>0$. Use $\epsilon=\varepsilon/S_0$ for the
dimensionless trial action and $\sigma>0$ for the dimensionless momentum
width. Here $S'(z)=(b/S_0)(p_{1,\rm out}-p_{2,\rm in})$, so the physical
window width is $S_0\sigma/b$. The time steps $\tau_j$ and mesh $|\pi|$ are
independent of both parameters.

Let $a,g\in C_c^\infty(\mathbb R)$, $S$ be real and $C^3$, and
$\psi_\epsilon=a e^{iS/\epsilon}$. Use the Fourier transform
$\widehat\chi(v)=\int e^{-ivp}\chi(p)\,dp$, with inverse prefactor
$(2\pi)^{-1}$. For a real Schwartz window with $\int\chi=1$, define
$\chi_\sigma(p)=\sigma^{-1}\chi(p/\sigma)$ and

$$
W_\epsilon[\psi]\,(z,p)=\frac1{2\pi}\int e^{-ivp}
 \psi(z+\epsilon v/2)\overline{\psi(z-\epsilon v/2)}\,dv.
$$

This is a normalized version of the doubled phase in eq. (2) of the
[1998 paper](https://arxiv.org/pdf/quant-ph/9803035) (passage). The following
estimate uses the window proposed in the
[issue follow-up](https://github.com/arivero/navstokgap/issues/10#issuecomment-7143243475)
(passage). Denote the pairing with $g(z)\chi_\sigma(p)$ by
$\mathcal W_{\epsilon,\sigma}(g;a,S)$. Integration in $p$ gives
$\widehat\chi(\sigma v)$. Write
$A_\epsilon=a(z+\epsilon v/2)\overline{a(z-\epsilon v/2)}$ and
$\theta_\epsilon=[S(z+\epsilon v/2)-S(z-\epsilon v/2)]/\epsilon$.
The difference from $|a(z)|^2 e^{ivS'(z)}$ is

$$
(A_\epsilon-|a(z)|^2)e^{ivS'(z)}
+A_\epsilon(e^{i\theta_\epsilon}-e^{ivS'(z)}).
$$

The mean value bound on the first factor is
$|A_\epsilon-|a(z)|^2|\le\epsilon |v|\|a\|_\infty\|a'\|_\infty$.
In the second term, $A_\epsilon\ne0$ confines the chord to the convex hull
of $\operatorname{supp}a$. Let $M$ bound $|S'''|$ there. The two Taylor
remainders about $z$ have combined absolute value at most
$2M|\epsilon v/2|^3/6$ before dividing by $\epsilon$. Thus
$|e^{i\theta_\epsilon}-e^{ivS'(z)}|\le M\epsilon^2 |v|^3/24$ on those chords.
Fourier inversion gives the classical window $\chi_\sigma(S'(z))$.
Changing variables $w=\sigma v$ in the error yields

$$
\left|\mathcal W_{\epsilon,\sigma}(g;a,S)
-\int g|a|^2\chi_\sigma(S')\,dz\right|
\le C_1\frac{\epsilon}{\sigma^2}+C_2\frac{\epsilon^2}{\sigma^4},
$$
$$
C_1=\frac{\|g\|_1\|a\|_\infty\|a'\|_\infty}{2\pi}
       \int |w|\,|\widehat\chi(w)|\,dw,\qquad
C_2=\frac{\|g\|_1\|a\|_\infty^2 M}{48\pi}
       \int |w|^3|\widehat\chi(w)|,dw.
$$

Assume each zero $z_j$ of $S'$ on $\operatorname{supp}(g|a|^2)$ is simple.
There are finitely many on this compact set. In disjoint neighborhoods
of the zeros take $p=S'(z)$, with inverse $z_j(p)$ and absolute Jacobian
$1/|S''(z_j(p))|$. In each neighborhood, the window samples the value
of $g(z_j(p))|a(z_j(p))|^2/|S''(z_j(p))|$ at $p=0$. This follows by
$p=\sigma w$ and dominated convergence using $\chi\in L^1$. On the
rest of the test support $|S'|$ is bounded away from zero, so Schwartz
decay gives a vanishing contribution. Consequently, as $\sigma\downarrow0$
and $\epsilon=o(\sigma^2)$,

$$
\mathcal W_{\epsilon,\sigma}(g;a,S)\longrightarrow
\sum_j\frac{g(z_j)|a(z_j)|^2}{|S''(z_j)|}.
$$

For one quadratic root, $S'(z)=\kappa(z-z_*)$ with $\kappa\ne0$, the
classical integral is exactly
$|\kappa|^{-1}\int\chi(w)(g|a|^2)(z_*+\sigma w/\kappa)\,dw$.
This displays the inverse Hessian for either sign of curvature.

## 2. Quartic real time: a finite interference obstruction

### The two test functionals

Take two cells of duration $\tau=T/2$, with physical endpoints $-bx,bx$
and vertex $q=bz$. The parameter $x$ records half the signed endpoint
separation in units of $b$. Keeping $x$ lets us apply a momentum window
to an actual retained variable after eliminating $z$. The original
zero-endpoint quartic is the member $x=0$. On a stationary branch the
conjugate momentum for $x$ is $(b/S_0)(p_{1,\rm in}+p_{2,\rm out})$
by the fixed-time endpoint variation.

For the free action and for $V(q)=\lambda q^4$, $\lambda>0$, the
dimensionless action (1) is $F(x)+F(z)$, where

$$
F(u)=\frac{\kappa}{2}u^2-\gamma u^4,\qquad
\kappa=\frac{4mb^2}{TS_0},\qquad \gamma=\frac{\lambda T b^4}{2S_0}.
$$

For the free case set $\gamma=0$. The sum of the squared increments is
$b^2[(z+x)^2+(x-z)^2]=2b^2(z^2+x^2)$. The trapezoidal potential
sum is $\lambda T b^4(z^4+x^4)/2$. This proves the separation and gives
the Hessian $\kappa$ for the free vertex.

Use a compact smooth vertex insertion $O(z)$ and a compact smooth retained
amplitude $B(x)$ with $B(0)=1$. Choose the support of $B$ within an
interval whose only zero of $F'$ is zero. Let $g$ be any compact smooth
retained test. Set

$$
R_{\epsilon,\sigma}(g)=\mathcal W_{\epsilon,\sigma}(g;B,F),\qquad
L_{\epsilon,\sigma}(O)=\mathcal W_{\epsilon,\sigma}(1;O,F),\qquad
I_\epsilon(O)=\frac{1}{\sqrt{2\pi\epsilon}}\int O(z)e^{iF(z)/\epsilon}\,dz.
$$

In $L_{\epsilon,\sigma}$, the position test can be any compact smooth
function equal to one on the convex hull of $\operatorname{supp}O$,
which contains the midpoints of all contributing chords.

*Localize first.* The Wigner transform of
$B(x)O(z)e^{i[F(x)+F(z)]/\epsilon}$ factors into the two one-variable
Wigner transforms by separate integration over their chords. Test it
against $g(x)\chi_\sigma(p_x)\chi_\sigma(p_z)$ and integrate out
$(z,p_z)$. The resulting scalar functional is
$P_{\epsilon,\sigma}(g,O)=R_{\epsilon,\sigma}(g)L_{\epsilon,\sigma}(O)$.
The $p_z$ window probes the dimensionless vertex momentum mismatch
$F'(z)$.

*Integrate first.* Integrate the oscillatory kernel in $z$ with the
normalization in $I_\epsilon$, obtaining
$I_\epsilon(O)B(x)e^{iF(x)/\epsilon}$. Test its Wigner transform against
$g(x)\chi_\sigma(p_x)$. A constant multiplier of the wave multiplies
its Wigner transform by the squared modulus, so this functional is
$Q_{\epsilon,\sigma}(g,O)=R_{\epsilon,\sigma}(g)|I_\epsilon(O)|^2$.
For the fixed-endpoint vertex coefficients alone the comparison is
$L_{\epsilon,\sigma}(O)$ versus $|I_\epsilon(O)|^2$.

In both orderings the retained window has limit
$R_{\epsilon,\sigma}(g)\to g(0)/\kappa$ when
$\sigma\downarrow0$, $\epsilon=o(\sigma^2)$. This follows from the
simple-root formula with $a=B$. The two orderings differ only in their
vertex coefficients for this endpoint family.

### The free vertex and the Gaussian normalization

For $F(z)=\kappa z^2/2$, the vertex mismatch is $\kappa z$. In the
localize-first ordering, $p=\kappa z$ gives the classical window
exactly as

$$
\int |O(z)|^2\chi_\sigma(\kappa z)\,dz
=\frac1\kappa\int |O(\sigma w/\kappa)|^2\chi(w)\,dw.
$$

The window estimate and dominated convergence give
$L_{\epsilon,\sigma}(O)\to |O(0)|^2/\kappa$.

For the integrate-first ordering, insert $e^{-\rho z^2}$, $\rho>0$, and
apply Fourier inversion to $O$. The Gaussian integral of
$e^{-(\rho-i\kappa/(2\epsilon))z^2+ikz}$ is
$\sqrt{\pi/(\rho-i\kappa/(2\epsilon))}
\exp[-k^2/(4(\rho-i\kappa/(2\epsilon)))]$, with the square root continued
from a positive real Gaussian. Its exponential has modulus at most
one. Absolute integrability of $\widehat O$ permits taking
$\rho\downarrow0$ inside the Fourier integral. With the same Fourier
convention as the window,

$$
I_\epsilon(O)=\frac{e^{i\pi/4}}{2\pi\sqrt\kappa}
 \int \widehat O(k)e^{-i\epsilon k^2/(2\kappa)}\,dk
 \longrightarrow \frac{e^{i\pi/4}}{\sqrt\kappa}O(0).
$$

Squaring gives the same weight $|O(0)|^2/\kappa$. Thus both
$P_{\epsilon,\sigma}$ and $Q_{\epsilon,\sigma}$ tend to
$g(0)|O(0)|^2/\kappa^2$. For the uncut free vertex the equality of vertex
coefficients is exact. Its quadratic chord phase is $v\kappa z$, so
the Wigner transform is $\delta(p_z-\kappa z)$ and its window integral
is $1/\kappa$. The damped Fresnel integral for $O=1$ gives
$I_\epsilon(1)=e^{i\pi/4}/\sqrt\kappa$.

In physical kernel units each free cell has prefactor
$N_\tau=(m/(2\pi i\varepsilon\tau))^{1/2}$, where $i^{-1/2}=e^{-i\pi/4}$.
This prefactor follows from the Fourier Gaussian for the free propagator
in (5). Inserting $O$ between the cells and using $dq=b\,dz$ gives the
common amplitude multiplier $N_\tau^2 b\sqrt{2\pi\epsilon}$ in front
of $I_\epsilon(O)$. The normalized intensity functionals above use units
of the squared modulus of this multiplier. Restoring it in the uncut free
case gives

$$
N_\tau^2 b\sqrt{2\pi\epsilon}\,\frac{e^{i\pi/4}}{\sqrt\kappa}
=\frac{m}{2\pi i\varepsilon\tau}
 \sqrt{\frac{2\pi\varepsilon T}{4m}}\,e^{i\pi/4}
=\left(\frac{m}{2\pi i\varepsilon T}\right)^{1/2}.
$$

The remaining phase $F(x)/\epsilon=m(2bx)^2/(2\varepsilon T)$ is the free
endpoint phase at time $T$. The real-time quartic cells have the same
kinetic prefactors because the potential factors in (5) act by
multiplication. The two normalized tests therefore compare the same
determinant convention in both models.

### The equal-action quartic pair

**Theorem 1.** For the two-cell real-time quartic, all three vertex roots
are nondegenerate. A compact test seeing the two outer roots gives a
localize-first limit and an integrate-first limit differing by a positive
off-diagonal term. A test seeing all three can give a finite localize-first
limit and an oscillating integrate-first functional.

*Proof.* The physical action at endpoints zero is
$f(q)=2mq^2/T-\lambda Tq^4/2$. In dimensionless coordinates,

$$
F'(z)=z(\kappa-4\gamma z^2),\qquad F''(z)=\kappa-12\gamma z^2.
$$

The roots are $z_0=0$ and $z_\pm=\pm\sqrt{\kappa/(4\gamma)}$.
The Hessians are $\kappa$ at zero and $-2\kappa$ at both outer roots.
Substitution gives $F(0)=0$ and $F(z_\pm)=s=\kappa^2/(16\gamma)
=2m^2/(\lambda T^3 S_0)$. In physical coordinates the outer roots are
$q_\pm=\pm\sqrt{2m/(\lambda T^2)}$. The window result gives

$$
L_{\epsilon,\sigma}(O)\longrightarrow
\frac{|O(0)|^2}{\kappa}+
\frac{|O(z_+)|^2+|O(z_-)|^2}{2\kappa}.
$$

For integration first, separate the integral with smooth cutoffs
equal to one near each root. At a root $z_j$ with Hessian $H_j$,
make the local change of variable

$$
v=(z-z_j)\sqrt{\frac{2(F(z)-F(z_j))}{H_j(z-z_j)^2}}.
$$

The ratio extends smoothly with value one. Thus $dv/dz=1$ at $z_j$
and the phase becomes $F(z_j)+H_j v^2/2$. The compact amplitude in $v$
takes value $O(z_j)$ at zero. The Fourier Gaussian formula above with
$\kappa$ replaced by $H_j$ and phase $e^{i\pi\operatorname{sgn}(H_j)/4}$
gives the leading amplitude below. The error is $O(\epsilon)$ by
$|e^{-i\epsilon k^2/(2H_j)}-1|\le\epsilon k^2/(2|H_j|)$ and the
rapid decay of the transformed cutoff amplitude. On the remaining
compact support $F'$ is bounded away from zero. Two integrations by
parts using $(e^{iF/\epsilon})'=(i/\epsilon)F'e^{iF/\epsilon}$ give
$O(\epsilon^2)$ before the prefactor $(2\pi\epsilon)^{-1/2}$.
We obtain

$$
I_\epsilon(O)=c_0+c_+ e^{is/\epsilon}+c_-e^{is/\epsilon}+O(\epsilon),
\quad
c_0=\frac{O(0)e^{i\pi/4}}{\sqrt\kappa},\qquad
c_\pm=\frac{O(z_\pm)e^{-i\pi/4}}{\sqrt{2\kappa}}.
$$

Choose $O$ supported in two disjoint small neighborhoods of $z_\pm$,
equal to one near each. This gives $L_{\epsilon,\sigma}(O)\to1/\kappa$.
Each outer amplitude supplies $1/(2\kappa)$ to the diagonal of
$|I_\epsilon(O)|^2$. Their relative action and their relative signature
phase both vanish, so the sum of the two off-diagonal terms is

$$
c_+\overline{c_-}+c_-\overline{c_+}
=\frac{\operatorname{Re}[O(z_+)\overline{O(z_-)}]}{\kappa}
=\frac1\kappa
$$

for this test. Consequently $|I_\epsilon(O)|^2\to2/\kappa$ and the
two retained functionals have limits

$$
P_{\epsilon,\sigma}(g,O)\longrightarrow \frac{g(0)}{\kappa^2},
\qquad
Q_{\epsilon,\sigma}(g,O)\longrightarrow \frac{2g(0)}{\kappa^2}.
$$

Taking $g(0)=1$ detects the discrepancy. The equality of the outer
actions holds for every $x$ in the test support, so the retained
momentum window leaves the cross term in the limit. The fixed-endpoint
vertex coefficient in physical units is $T/(4m)$ for the off-diagonal
pair. Indeed, changing $dz$ to $dq=b\,dz$ and using the prefactor
$(2\pi\varepsilon)^{-1/2}$ multiplies the amplitude by $b/\sqrt{S_0}$,
so the weight is $(b^2/S_0)/\kappa=T/(4m)$. The classical
$\delta(f')\,dq$ has the same conversion factor since
$f'(q)=(S_0/b)F'(q/b)$.

For $O$ equal to one near all three roots the vertex diagonal is
$2/\kappa$. The constant part of $|I_\epsilon(O)|^2$ is $3/\kappa$.
The center-to-outer cross terms are
$2\operatorname{Re}[c_0(\overline{c_+}+\overline{c_-})e^{-is/\epsilon}]
=(2\sqrt2/\kappa)\sin(s/\epsilon)$. Restoring physical units, set
$s_*=S_0 s$ and $A_\varepsilon=(b/\sqrt{S_0})I_\epsilon(O)$ to recover

$$
|A_\varepsilon|^2=\frac{3T}{4m}
+\frac{T}{\sqrt2\,m}\sin(s_*/\varepsilon)+O(\varepsilon). \tag{4}
$$

Sequences with $s_*/\varepsilon=2\pi k+\pi/2$ and
$2\pi k+3\pi/2$ give different limits. They can both be taken with
$\sigma=\epsilon^{1/3}$, so the localize-first limit still holds.
In physical vertex units that limit is $T/(2m)$. Removing the sine
by averaging leaves $3T/(4m)$, which still contains the outer-pair
weight $T/(4m)$.
$\square$

Selecting one isolated branch gives $|I_\epsilon|^2\to |c_j|^2$, the
same weight as localizing first. For finitely many isolated branches,
labeling them and testing diagonally in the label gives
$\sum_j|c_j|^2$, hence the same limit. Coherently summing the labeled
amplitudes before squaring retains the off-diagonal terms. Nondegenerate
Hessians suffice for the expansion and its diagonal weights. The
equal-action pair shows that they do not suffice for coherent blocking.
Distinct actions at a fixed endpoint can give oscillation, as in (4).
Smearing a different retained coordinate can separate the branch
momenta. With fixed initial position and variable final position the
separation is proved for the position test in the
[coherent-record calculation](zero-branch-reachability.md#3-theorem-2-determinate-preparations-with-several-paths).

### Estimates needed as the mesh shrinks

For a sequence of refinements, write $\epsilon_\pi=\varepsilon_\pi/S_0$
and choose $\sigma_\pi$ independently of the time mesh. A one-vertex
window error tends to zero when
$C_{1,\pi}\epsilon_\pi/\sigma_\pi^2+
C_{2,\pi}\epsilon_\pi^2/\sigma_\pi^4\to0$. The constants above involve
the amplitude and its first derivative, the test norm, and the third
derivative of the phase on chords. In the classical window, the root
charts need controlled inverse Hessians and a controlled change of
Jacobian under momentum displacements of size $\sigma_\pi$. Indeed,
writing $H=g|a|^2$ and $|S''|\ge c_\pi>0$ on a chart, the derivative in
$p$ of $H(z(p))/|S''(z(p))|$ is bounded by
$\|H'\|_\infty/c_\pi^2+\|H\|_\infty\|S'''\|_\infty/c_\pi^3$.
Multiplying this bound by $\sigma_\pi\int |w|\,|\chi(w)|\,dw$
controls the change in the Jacobian-weighted test inside the chart.
For a chart with momentum image $[-\eta_\pi,\eta_\pi]$ the missing
tail is bounded by $|H(z_j)/S''(z_j)|$ times
$\int_{|w|>\eta_\pi/\sigma_\pi}|\chi(w)|\,dw$. Outside all charts, a mismatch
bound $|S'|\ge d_\pi>0$ gives the bound
$\|H\|_1\sigma_\pi^{-1}\sup_{|w|\ge d_\pi/\sigma_\pi}|\chi(w)|$.

For oscillatory elimination, keep the stationary roots separated enough
to choose cutoffs with controlled derivatives. Bound the inverse
eliminated Hessians and the normalized determinant weights carried to
the reduced action. In a larger block this includes control of the
smallest singular values as well as the determinants and the reduced
Schur Hessians. The quadratic-coordinate proof uses derivatives of
the action and cutoff amplitudes in the root charts and a lower bound on
the mismatch outside them. These bounds must control the stationary-phase
remainder at the window resolution. For example, if $\Phi=\Phi_0+r$ is
the reduced wave with leading branch sum $\Phi_0$, the Wigner window
changes by at most

$$
\frac{\|g\|_\infty\|\widehat\chi\|_1}{2\pi\sigma_\pi}
 (2\|\Phi_0\|_2+\|r\|_2)\|r\|_2.
$$

To get this bound, expand the Wigner product into its two mixed terms
and the term quadratic in $r$. Bound the $x$ integral of each shifted
pair by Cauchy--Schwarz, then integrate $|\widehat\chi(\sigma_\pi v)|$
over the chord variable $v$.

Coherent blocking also needs a bound on the sum of mixed branch
pairings. For a pair $\beta_a e^{iG_a/\epsilon_\pi}$,
$\beta_b e^{iG_b/\epsilon_\pi}$, the phase in the mixed pairing is
$D_v(x)=G_a(x+\epsilon_\pi v/2)-G_b(x-\epsilon_\pi v/2)$.
Suppose $|G'_a-G'_b|\ge\delta_{ab,\pi}>0$ on the retained test support.
Let $M_{ab,\pi}$ bound $|G_a''|+|G_b''|$ on a neighborhood of that
support, using the sum of supremum norms. Choose a radius
$\ell_\pi$ inside the neighborhood with
$\ell_\pi M_{ab,\pi}\le\delta_{ab,\pi}/2$. For
$|\epsilon_\pi v/2|\le\ell_\pi$ the mean value bound gives
$|D_v'|\ge\delta_{ab,\pi}/2$. Put
$H_v=g\,\beta_a(\,\cdot+\epsilon_\pi v/2)
\overline{\beta_b(\,\cdot-\epsilon_\pi v/2)}$. Integration by parts
in $x$ bounds the inner integral by

$$
\left|\int H_v e^{iD_v/\epsilon_\pi}\,dx\right|
\le \epsilon_\pi\left(
\frac{2\|H'_v\|_1}{\delta_{ab,\pi}}+
\frac{4M_{ab,\pi}\|H_v\|_1}{\delta_{ab,\pi}^2}\right).
$$

The short chords therefore cost at most this bound, taken uniformly in
$v$, times $\|\widehat\chi\|_1/(2\pi\sigma_\pi)$. Longer chords cost at
most

$$
\frac{\sup_v\|H_v\|_1}{2\pi\sigma_\pi}
\int_{|w|>2\ell_\pi\sigma_\pi/\epsilon_\pi}|\widehat\chi(w)|\,dw .
$$

This is one sufficient dephasing estimate if the sum of the bounds
over pairs and blocks vanishes after the block normalizations. A
diagonal prescription removes the mixed pairings from the test itself.
In the quartic counterexample $G_+=G_-$ throughout the retained
interval, so the momentum separation is zero and the mixed term is
explicitly nonzero. A joint real-time refinement theorem remains open.
It needs a choice of retained observable and bounds along the entire
mesh sequence on window errors, normalized determinants, stationary-phase
remainders and the accumulated coherent contribution.

### Selected real-time quartic limits

**Theorem 2 (two existing limits for the quartic).**

(a) On every partition, select only a small neighborhood of the zero
stationary path. Then $A_{\varepsilon,\pi}(O)/A_{\varepsilon,\pi}(1)$
converges to $O(0)$, and refining these branch measures gives the Dirac
measure on the zero path.

(b) For every $h>0$, the symmetric time-sliced operators converge strongly
on $L^2(\mathbb R)$ to the unitary quartic evolution, independently of
the sequence of partitions with mesh tending to zero:

$$
A_h=-\frac{h^2}{2m}\frac{d^2}{dq^2},\quad B=\lambda q^4,\quad
H_h=A_h+B,
$$
$$
Q_{h,\tau}=e^{-i\tau B/(2h)}e^{-i\tau A_h/h}e^{-i\tau B/(2h)},
\qquad Q_{h,\pi}\longrightarrow U_h(T)=e^{-iTH_h/h}. \tag{5}
$$

*Proof of (a).* At zero the Hessian of (1) is the positive definite
Dirichlet kinetic matrix: the quartic term has zero second derivative.
The inverse function theorem isolates this branch at each partition.
Equation (3) cancels its nonzero leading coefficient in the ratio. Its
polygon is identically zero on every partition, proving the outer limit.
This proves branch selection explicitly; its cutoff may depend on $\pi$.

*Proof of (b).* The positive polynomial Schrödinger operator is essentially
self-adjoint on $C_c^\infty(\mathbb R)$; see the continuous,
bounded-below case recorded in
[Simon 1999, p. 2](https://arxiv.org/pdf/math-ph/9907022)
(passage, Theorem 1.1 and following self-adjointness statement).
Its domain is $D(A_h)\cap D(B)$. For completeness, the estimate ensuring
this domain identification follows by integration by parts. With
$a_h=h^2/(2m)$,

$$
\|H_h f\|^2=a_h^2\|f''\|^2+\lambda^2\|q^4f\|^2
+2a_h\lambda\int q^4|f'|^2dq
-12a_h\lambda\int q^2|f|^2dq.
$$

The pointwise inequality
$12a_h\lambda q^2\le\lambda^2q^8/2+C_h$, with
$C_h=9a_h\lambda(6a_h/\lambda)^{1/3}$, absorbs the negative term.
Closure and smooth cutoff approximation give the stated domain and its
equivalent graph norm. Both factors in (5) are unitary, and on this
domain

$$
\tau^{-1}(Q_{h,\tau}-U_h(\tau))f\longrightarrow0.
$$

The difference quotients are uniformly bounded from the graph domain to
$L^2$. The orbit $\{U_h(s)f:0\le s\le T\}$ is compact in that domain,
so convergence is uniform on the orbit. Telescoping an arbitrary
partition therefore bounds the error by

$$
T\sup_{\substack{0<\tau\le|\pi|\\0\le s\le T}}
\frac{\|(Q_{h,\tau}-U_h(\tau))U_h(s)f\|}{\tau}\longrightarrow0.
$$

Density extends convergence to $L^2$. This is the product-formula
argument of [Teschl, Theorem 5.10, pp. 131--132](https://www.mat.univie.ac.at/~gerald/ftp/book-schroe/schroe.pdf)
(passage), with the same telescoping proof for unequal cells.
The kernel of $Q_{h,\tau}$ has phase (1) and normalization
$(m/(2\pi i h\tau))^{1/2}$. Hence (5) is exactly the stated time slicing.
$\square$

Composition and $\|U_h(T)\|=1$ hold for every supplied $h>0$. The proof
gives convergence at fixed $h$, with graph estimates depending on $h$;
it makes no assertion of an unnormalized real-time amplitude limit as
$h\downarrow0$. Theorem 1 blocks the unrestricted classical-first
halved prescription, while (a) gives a precise classical-first repair.
An equivalence in Conjecture R must retain that distinction.

## 3. Quartic Euclidean time: a uniform two-limit theorem

A positive version gives a stronger existence test, with a direct
uniform estimate. Keep the quartic potential and endpoints zero; change
the action to

$$
S^E_\pi=\sum_j\frac{m(q_{j+1}-q_j)^2}{2\tau_j}+W_\pi,
\qquad W_\pi=\frac\lambda2\sum_j\tau_j(q_j^4+q_{j+1}^4).
$$

Let $\nu_{h,\pi}$ be the normalized density proportional to
$e^{-S^E_\pi/h}$, embedded as piecewise linear paths. Here $h$ is the
same action resolution called $\varepsilon$ in the classical-first route.

**Theorem 3.** For every $h>0$, arbitrary mesh refinement gives the
quartic Feynman--Kac bridge $\nu_h$ on $C([0,T])$. Both iterated limits,
and every joint limit $h\downarrow0$, $|\pi|\downarrow0$, give
$\delta_{q\equiv0}$. More precisely, for every $r>0$ and every partition,

$$
\nu_{h,\pi}(\|q\|_\infty>r)
\le 2\exp\left\{\frac{3\lambda hT^3}{16m^2}
-\frac{2mr^2}{hT}\right\}. \tag{6}
$$

*Proof.* Let $B_h$ be the zero-endpoint Brownian bridge with covariance

$$
\mathbb E[B_h(s)B_h(t)]=\frac hm
\left(\min(s,t)-\frac{st}{T}\right).
$$

Its values at the vertices have the normalized free kinetic density.
Thus $\nu_{h,\pi}$ is their polygonal interpolation, tilted by
$e^{-W_\pi(B_h)/h}/Z_{h,\pi}$. Continuity of bridge paths gives uniform
convergence of the interpolation and convergence of the trapezoidal
potential sum to $\lambda\int_0^T B_h^4dt$. The weights lie between
zero and one, and their expectation tends to a strictly positive value.
Dominated convergence proves the fixed-$h$ limit. Its identification
with the heat kernel of $H_h$, including diffusion coefficient $h/m$,
is the bounded-below Feynman--Kac formula
([Simon, Theorem 1.1](https://arxiv.org/pdf/math-ph/9907022), passage).
The unnormalized heat kernels obey exact convolution.

For uniformity in $h$, use
$\mathbb E B_h(t)^4=3[ht(T-t)/(mT)]^2\le3h^2T^2/(16m^2)$.
The trapezoidal weights sum to $T$, so Jensen gives

$$
Z_{h,\pi}\ge
\exp[-\mathbb E W_\pi/h]
\ge\exp[-3\lambda hT^3/(16m^2)].
$$

The interpolated supremum is bounded by the bridge supremum. Reflection
of Brownian motion at its first passage through $r$, followed by
conditioning on the final value zero, gives
$\mathbb P(\sup B_h>r)=e^{-2mr^2/(hT)}$; applying the same identity to
$-B_h$ gives the two-sided bound with factor two. Multiplying by
$Z_{h,\pi}^{-1}$ proves (6). It tends to zero uniformly in $\pi$ as
$h\downarrow0$; the limiting bridge obeys the same bound.
The unique Euclidean minimizing path is zero since every term of
$S^E$ is nonnegative and the endpoints vanish. This proves all the
claimed orders of limits. $\square$

This theorem concerns the Euclidean positive measure, with its stated
boundary data. Analytic continuation provides real-time operators through
the self-adjoint $H_h$; transferring probability estimates such as (6)
to oscillatory real-time path measures would require another argument.
Together, Theorems 1--3 give an explicit status for each limit: a failing
unrestricted halved classical limit, an existing selected classical
limit, an existing fixed-$h$ real-time continuum limit, and commuting
Euclidean limits with a bound. These consistency tests permit phase
constants approaching zero.

## 4. Proposition I: the polygon and the angle circle

Now use the plane, a central potential $V(r)$, and scalar signed angular
momentum $L=q\mathbin{\times}p$. Work on a regular segment away from
$r=0$. A central kick changes $p$ by $-a q$ for some scalar $a$, and a
drift changes $q$ by $\tau p/m$. Each separately preserves $L$.
The oriented area of the drift triangle is exactly

$$
\Delta\mathcal A=\frac12q_j\mathbin{\times}q_{j+1}
=\frac{\tau_j L}{2m}. \tag{7}
$$

This is the finite equal-area mechanism of Newton's Proposition I.
Symmetric kicks from (1) have the same property. Nonlinear forces
generally change old endpoints when a finite cell is split; their
consistent integrators converge on compact collision-free segments as
the mesh vanishes. Equation (7) remains exact at each mesh. These swept
areas serve the angular test here; the Galileo inertial--parabola defect
in the Planck programme remains a separate observable.

In polar coordinates the kinetic numerator in (1) is

$$
r_j^2+r_{j+1}^2-2r_jr_{j+1}\cos(\theta_{j+1}-\theta_j).
$$

The full discrete action and its exponential are single-valued under
every change of angular representative $\theta_j\mapsto\theta_j+2\pi k_j$,
for every $\varepsilon>0$. The angular discrete Euler--Lagrange equation
conserves

$$
L_j=\frac{m r_jr_{j+1}}{\tau_j}
\sin(\theta_{j+1}-\theta_j).
$$

Thus periodicity of the original path weight, together with the polygon
law, places no arithmetic restriction on $\varepsilon$.

An extra requirement arises when a *stationary state* is assembled from
a fixed angular-momentum branch. The separated Hamilton--Jacobi function
on the angular cover is
$S(r,\theta,t)=W_r(r;E,L)+L\theta-Et$.

**Theorem 4 (angular descent).** Assume the branch amplitude is a scalar,
single-valued function of $\theta$, and require its angular phase
$e^{iL\theta/h}$ to descend from $\mathbb R$ to $S^1$ with trivial
boundary holonomy. Then, necessarily and sufficiently,

$$
\frac Lh\in\mathbb Z,
\qquad \oint L\,d\theta=2\pi n h. \tag{8}
$$

*Proof.* Translation by $2\pi$ multiplies the phase by
$e^{2\pi iL/h}$. Its equality to one is (8). For lifted polygon
increments the product is
$\prod_j e^{iL\Delta\theta_j/h}=e^{iL\sum_j\Delta\theta_j/h}$;
inserting a vertex leaves it unchanged. Descent through a full turn
then imposes exactly the same condition, independently of the mesh.
$\square$

This is also the exact angular spectrum of $-ih\partial_\theta$ on
periodic scalar wavefunctions. Allowing a flat boundary phase
$\psi(\theta+2\pi)=e^{2\pi i\alpha}\psi(\theta)$ changes the relation to
$L/h\in\mathbb Z+\alpha$. The trivial scalar choice is an explicit
premise; neither central kicks nor angle periodicity chooses a state
space. Distinct winding paths remain distinct integration histories,
even when their endpoints agree.

For a fixed $\ell=|L|>0$, (8) permits precisely $h=\ell/n$ with
$n=1,2,\ldots$, whose infimum is zero. Holding the winding number $n$
fixed determines $h$ from that orbit. A bound $n\le N_*$ would produce
the conditional floor $h\ge\ell/N_*$, with both orbit scale and bound
supplied. A common $h$ for several prescribed orbits requires their
angular actions to be integer multiples of it; incommensurate actions
cannot all satisfy that exact-state premise.

## 5. Hooke and Kepler: radial actions and Maslov phases

For regular noncircular bound tori with $\ell=|L|>0$, define

$$
I_\theta=\ell,\qquad
I_r=\frac1\pi\int_{r_-}^{r_+}
\sqrt{2m(E-V(r))-\ell^2/r^2}\,dr.
$$

The angular cycle has no turning point. The radial cycle has two simple
turning points. Supplying the usual WKB transport and its caustic phase
gives the Keller--Maslov rule

$$
\exp\left[\frac{i}{h}\oint p\cdot dq-\frac{i\pi\mu}{2}\right]=1,
\qquad I=h(n+\mu/4). \tag{9}
$$

Here $\mu_\theta=0$, $\mu_r=2$. Each simple turning point contributes
$-\pi/2$ to the transported cycle phase, yielding
$I_r=h(n_r+1/2)$ and $I_\theta=h|n_\theta|$.
This is semiclassical state consistency, with WKB transport supplied;
the angular rule is exact on the stated scalar state space.
[Keller 1958](https://doi.org/10.1016/0003-4916(58)90032-0)
(metadata, *Annals of Physics* 4, 180--188) is the established source;
[Keller's later account](https://doi.org/10.1137/1027139)
(abstract) describes the integer and half-integer conditions from WKB.
We use (9) conditionally and derive the following mechanical actions.

**Hooke, $V=m\omega^2r^2/2$, $\omega>0$ (Proposition X).** The radial
period is $T_r=\pi/\omega$, since $r^2$ oscillates at $2\omega$.
Differentiating the action integral gives
$\partial I_r/\partial E=T_r/(2\pi)=1/(2\omega)$.
The circular orbit has $E_c=\omega\ell$ and $I_r=0$, hence

$$
I_r=\frac{E}{2\omega}-\frac\ell2,
\qquad E=\omega(2I_r+\ell). \tag{10}
$$

Equation (9) consequently gives the EBK values

$$E=h\omega(2n_r+|n_\theta|+1).$$

For a circle $\ell=m\omega R^2$, taking $R\downarrow0$ produces
arbitrarily small positive classical angular actions at fixed $m,\omega$.
The radial turning-point argument applies to noncircular tori; circular
orbits follow as the mechanical limit of (10), with a degenerate radial
cycle requiring its own wave analysis.

**Kepler, $V=-k/r$, $k>0$.** For $E<0$ and
$0<\ell<k\sqrt{m/(-2E)}$, the ellipse has two distinct positive radial
turning points. Its semimajor axis is $a=-k/(2E)$ and its period is
$T_r=2\pi\sqrt{ma^3/k}$. Thus
$\partial I_r/\partial E=k\sqrt m/(-2E)^{3/2}$.
At the circle $E_c=-mk^2/(2\ell^2)$, $I_r=0$, giving

$$
I_r=k\sqrt{\frac{m}{-2E}}-\ell,
\qquad E=-\frac{mk^2}{2(I_r+\ell)^2}. \tag{11}
$$

The planar EBK rule yields

$$E=-\frac{mk^2}{2h^2(n_r+|n_\theta|+1/2)^2}.$$

This is the planar action calculation; the three-dimensional Coulomb
problem has additional angular variables. The angular law alone fixes
$\ell/h$ and leaves $I_r$ free. Classical circles satisfy
$\ell=\sqrt{mkR}$, so $R\downarrow0$ also gives angular infimum zero
at fixed $m,k$, through regular circles of individually positive radius.

**Theorem 5 (even both cycle conditions allow $h\downarrow0$).**
Fix a Hooke or Kepler noncircular torus satisfying (9) at some $h_0>0$,
with integers $n_r\ge0$, $|n_\theta|\ge1$. The *same* actions satisfy
(9) at every

$$
h_j=\frac{h_0}{2j+1},\quad
n_{r,j}=(2j+1)n_r+j,\quad
n_{\theta,j}=(2j+1)n_\theta,\qquad j=0,1,\ldots . \tag{12}
$$

*Proof.* Substitution gives
$h_j(n_{r,j}+1/2)=h_0(n_r+1/2)$ and
$h_j|n_{\theta,j}|=h_0|n_\theta|$.
Equations (10)--(11) then preserve the energy and angular momentum.
$\square$

Some fixed tori admit no $h$ satisfying both exact EBK relations,
because their action ratio fails the required integer/half-integer
relation. Whenever one value exists, (12) excludes a positive lower
bound from these relations alone. Asymptotic WKB errors carry their
usual separate status; (12) is an exact statement about the proposed
cycle conditions.

Finally, the action in a closed spatial circuit must be identified
correctly. Write $W=\oint p\cdot dq=2\pi J_{\rm orb}$, whereas
$S_T=W-ET$. For Hooke, $J_{\rm orb}=2I_r+\ell=E/\omega$ and
$T=2\pi/\omega$, so $S_T=0$ on every ellipse. Imposing
$e^{iS_T/h}=1$ there gives no restriction whatever. For Kepler,
$J_{\rm orb}=I_r+\ell$ and $ET=-\pi J_{\rm orb}$, so
$S_T=3\pi J_{\rm orb}$. Equal configuration after a dynamical period
allows a stationary state to acquire its temporal phase
$e^{-iET/h}$. The spatial cycle condition (9) therefore uses $W$ and
the caustic phase, with time held separate. Identifying it with the
bare full-period halved action would change the condition.

## 6. Relation to the orbit bounds and Kepler threshold

The [closed-orbit force-action note](action-unit-dimensional-selection.md#a-sharp-excitation-and-force-bound-for-all-closed-regular-orbits)
proves $J_{\rm orb}\ge m^2v_*^3/F_{\max}$ in Newtonian mechanics under a
uniform speed floor and force ceiling. For eccentric orbits this is the
total orbit action above; it differs from $I_\theta=\ell$.
The excitation and force hypotheses supply that bound. Combining it
with an integer rule would still require an upper bound on the integer
to bound $h$ from below.

On a circle $J_{\rm orb}=\ell$. The
[bound-orbit observable note](action-unit-dimensional-selection.md#a-prepared-orbit-covariance-and-transport-response)
gives $2\sqrt{\det\Sigma}=\ell$ for its uniform-phase preparation.
Equation (8) would turn this into $2\sqrt{\det\Sigma}=|n_\theta|h$
if that classical estimator is used to label an admitted angular action.
Identifying the classical ensemble with a quantum state would need an
additional preparation argument.

The [relativistic Kepler note](action-unit-dimensional-selection.md#singular-and-softened-relativistic-coulomb-cores)
has a different, explicit mechanism: in the external singular potential
$-k/r$, regular bound motion requires $\ell>k/c$. Combining this
classical admissibility condition with angular descent gives

$$|n_\theta|h>k/c.$$

For fixed $h$ it excludes low angular integers. For a fixed integer it
requires $h>k/(c|n_\theta|)$. With unbounded integers it permits
arbitrarily small $h$; for a fixed allowed orbit use $h=\ell/n$.
The threshold remains coupling dependent and closes in the Newtonian
limit $c\to\infty$. A softened core has angular infimum zero already at
fixed $m,k,c$, as proved in that note. Thus the singular-core threshold,
the orbital action estimator, and the angular phase lattice each retain
their distinct hypotheses.

## 7. Consequence for STATE

The normalized window closes the fixed-mesh critical-point recovery test.
Free one-vertex elimination preserves the window limit, and the coherent
two-cell quartic fails it. Joint real-time refinement in Conjecture R
still needs a retained observable with mesh-uniform diagonal and
interference control. The fixed-$h$ real-time product limit and the
commuting Euclidean limits have their stated separate hypotheses.
Physical phase-scale selection still needs a premise surviving the
sequences (8) and (12).
