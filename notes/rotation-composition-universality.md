# Composition and action normalization: reciprocal mechanics, rotations and spin phases

Interaction can constrain relative normalizations while leaving an absolute
action coefficient free. In the canonical product algebra the decisive
compatibility identity is
$$0=D[p_{ia},p_{jb}]=i(h_i-h_j)\partial_{ia}\partial_{jb}V.$$
Thus a Newton derivation and a nonzero mixed force derivative force equal
constituent constants on each connected interaction component. The common zero
branch remains admissible. Mechanical angular closure gives a separate
normalization test under faithful constituent observables; spatial covariance
alone permits unequal constants.

For a simultaneous force kick, dividing the central commutator defect by
the tested duration and coupling gives the action mismatch on each edge.
Shortest paths and effective resistance bound the accumulation of those
mismatches on growing graphs. For alternating free motion and spring
impulses, a test of the **last two momenta alone** recovers the
mismatch with the reversed-grid response as its coefficient. The
sharp time window uniform over all grids is given in (R2).
The matrix estimate (R6) also covers a whole network in one run.
A common positive floor still needs a separately supplied reference.

The hierarchy begins with reciprocal spring calibration and ends with the
extra phase premise on a spin sphere. Reciprocal forces fix inertia ratios.
A supplied phase constant $K>0$ makes global spin patching require
$2s/K\in\mathbb Z$. Neither the classical model, the algebraic equality nor
the phase ratio selects an absolute nonzero physical $\hbar$. Classical
fluctuation composition has its own probabilistic hypotheses and remains in
its [separate treatment](composition-universality.md).

These are conditional written proofs and established geometric comparisons,
not independent peer review or a claim of literature novelty. In the algebraic
sections $h$ denotes a reduced phase constant: quantum identification would
mean $h=\hbar$ and $h_P=2\pi\hbar$. $K$ in the phase section is supplied,
and equation labels M, A and P distinguish the three premise sets.

## Reciprocal mechanical calibration

### Measured response and reciprocal completion

Let two coordinates $x,y\in\mathbb R$ have the same length units and share
physical time $t$. Suppose their measured equations are

$$\ddot x=-\alpha(x-y),\qquad
\ddot y=\beta(x-y),\qquad \alpha,\beta>0. \tag{M1}$$

Both coefficients have units time$^{-2}$. Isolated free motion would leave
the sectors' positive inertias $m_1,m_2$ independently arbitrary. Now require
the specific mechanical completion

$$L=\tfrac12m_1\dot x^2+\tfrac12m_2\dot y^2
-\tfrac12k(x-y)^2,\qquad k>0. \tag{M2}$$

Here masses have mass units and $k$ has mass/time$^2$ units. This assumes a
diagonal constant kinetic energy and one reciprocal position-dependent
interaction. It is a physical model premise, not a consequence of observing
arbitrary coupled motion. Its forces are $F_1=-k(x-y)$ and $F_2=k(x-y)$.
The Euler--Lagrange equations agree with (M1) exactly when

$$m_1\alpha=m_2\beta=k,
\qquad \frac{m_2}{m_1}=\frac\alpha\beta. \tag{M3}$$

Thus fixed responses admit precisely the positive family
$(m_1,m_2,k)=m_1(1,\alpha/\beta,\alpha)$, with the entries interpreted
in their stated units. Coupling constrains relative normalization; equal
inertias follow only if the two acceleration responses are equal.

### Exchange currents and common scaling

Writing $r=x-y$, the conserved energy and total momentum are

$$H=\tfrac12m_1\dot x^2+\tfrac12m_2\dot y^2+\tfrac12kr^2,
\qquad P=m_1\dot x+m_2\dot y. \tag{M4}$$

Indeed $\dot T_1=-kr\dot x$, $\dot T_2=kr\dot y$, and
$\dot V=kr(\dot x-\dot y)$, so $\dot H=0$; the two forces give
$\dot P=0$. To display an exchange current, assign half the interaction
energy to each sector: $E_1=T_1+V/2$, $E_2=T_2+V/2$. Then

$$\dot E_1=-\tfrac{k}{2}r(\dot x+\dot y)=-\dot E_2. \tag{M5}$$

The half split is an accounting convention; conservation of $H$ is independent
of it. Generic initial data give nonzero exchange. Measuring power in an
independently calibrated energy unit would add information beyond (M1).

For every dimensionless $\eta>0$, replace
$(m_1,m_2,k)$ by $(\eta m_1,\eta m_2,\eta k)$. Equations (M1), all
coordinate histories with the same initial positions and velocities, and
their periods remain unchanged. $L,H,P,E_i$ and the currents in (M5) scale
by $\eta$. So does the trajectory action $S=\int L\,dt$ on any fixed
time interval. Independent rescaling of only one sector generally violates
(M3); common rescaling does not.

An on-shell positive action diagnostic makes this freedom visible without
cancellation in $S$. Set $M=m_1+m_2$, $\mu=m_1m_2/M$ and
$X=(m_1x+m_2y)/M$. Then

$$L=\tfrac12M\dot X^2+\tfrac12\mu\dot r^2-\tfrac12kr^2,
\qquad \omega^2=k/\mu=\alpha+\beta. \tag{M6}$$

In the stationary centre frame choose $r=A\cos(\omega t)$, $A>0$.
With $p_r=\mu\dot r$, its closed-orbit action is

$$I=\frac1{2\pi}\oint p_r\,dr
=\frac12\mu\omega A^2=\frac{E_{\rm rel}}\omega. \tag{M7}$$

The integral follows from $p_r\dot r=\mu A^2\omega^2\sin^2(\omega t)$
over one period. It has action units. Common rescaling sends $I$ to $\eta I$
at fixed trajectory. Even for fixed masses and spring, the admitted small
amplitudes $A\downarrow0$ send $I$ to zero. The full Lagrangian action over
this stationary-centre period is zero because the kinetic and potential
integrals coincide; (M7) must not be identified with that signed integral.

The relative frequency is strictly positive for this fixed two-body model.
The full system also has a free centre coordinate, so it has a zero-frequency
mode. This is a finite-dimensional classical frequency statement, with no
volume or continuum claim and no quantum energy gap.

### Connected networks and the cycle test

The relative mechanism extends to a finite connected undirected graph of
scalar coordinates, all measured in the same length and time units. On every
edge $\{i,j\}$ suppose both directed responses $a_{ij},a_{ji}>0$ are known:

$$\ddot q_i=-\sum_{j\sim i}a_{ij}(q_i-q_j). \tag{M8}$$

Seek only the mechanical class

$$L=\tfrac12\sum_i m_i\dot q_i^2
-\tfrac12\sum_{\{i,j\}}k_{ij}(q_i-q_j)^2,
\qquad m_i>0,\quad k_{ij}=k_{ji}>0. \tag{M9}$$

Comparison of coefficients requires
$m_i a_{ij}=m_j a_{ji}=k_{ij}$. Hence the necessary cycle condition is

$$\prod_{\ell=0}^{s-1}
\frac{a_{i_\ell i_{\ell+1}}}{a_{i_{\ell+1}i_\ell}}=1,
\qquad i_s=i_0. \tag{M10}$$

It is sufficient as well: choose any $m_0>0$, transport masses along a
spanning tree using $m_j/m_i=a_{ij}/a_{ji}$, and apply (M10) on each
remaining edge's fundamental cycle. This makes its transported ratio agree
with the edge ratio. All masses are positive and define the required springs.
Any two solutions have the same mass ratio along every edge; connectivity
makes their quotient one common constant. A disconnected graph instead
retains one constant per connected component.

For a concrete failed test take a triangle with $a_{12}=2\gamma$ and all
other directed edge coefficients $\gamma>0$. The cycle $1\to2\to3\to1$
has product 2. The required ratios would give $m_2=2m_1$, $m_3=m_2$,
and $m_1=m_3$, a contradiction. Such responses cannot have completion (M9).
This rejects that diagonal-inertia reciprocal-spring model; it does not
exclude completions with additional variables or a different kinetic form.

## Constituent algebras and the meaning of rotations

Take finitely many labelled bodies, $i=1,\ldots,N$, with masses $m_i>0$,
three spatial coordinates and three momenta. Assume an associative unital
complex algebra with self-adjoint generators satisfying

$$
[q_{ia},q_{jb}]=[p_{ia},p_{jb}]=0,\qquad
[q_{ia},p_{jb}]=i\delta_{ij}\delta_{ab}h_i1,
\quad a,b\in\{x,y,z\}. \tag{A1}
$$

The scalars $h_i\in\mathbb R$ remain fixed when the body is put in a
composite. Distinct constituent algebras commute. Assume also that the
normally ordered monomials $q^\alpha p^\beta$ are linearly independent:
we retain the full tensor product of canonical polynomial algebras,
including its commutative factors when some $h_i=0$. This is the
precise independence used in coefficient comparisons. Statistical
independence of states is unnecessary; entangled states are allowed.
For unbounded operator realizations all displayed identities are on a
common invariant dense domain representing these polynomials faithfully.

Define, with $\epsilon_{xyz}=1$,

$$
L_{ia}=\sum_{b,c}\epsilon_{abc}q_{ib}p_{ic},\qquad
L_a=\sum_iL_{ia}. \tag{A2}
$$

Each term in (A2) has unambiguous ordering because $q_{ib}$ and $p_{ic}$
commute for $b\ne c$. The additivity and mechanical normalization in
(A2) are hypotheses. Independently rescaling each body's momentum would
change its measured quantity of motion and these hypotheses.

Three distinct requirements can now be stated precisely.

- **Spatial covariance:** the map $q_i\mapsto Rq_i$, $p_i\mapsto Rp_i$
  is an algebra automorphism for every $R\in SO(3)$.
- **Mechanical closure:** for one real $h$,
  $[L_a,L_b]=ih\sum_c\epsilon_{abc}L_c$ on the full algebra.
- **Mechanical generator identification:** for $h\ne0$, the generator
  $K_a=L_a/h$ satisfies
  $[K_a,q_{ib}]=i\sum_c\epsilon_{abc}q_{ic}$ and
  $[K_a,p_{ib}]=i\sum_c\epsilon_{abc}p_{ic}$ for every body.

The last convention gives
$U(\theta)=\exp(-i\theta K_a)$ and
$U(\theta)^\dagger q_{ib}U(\theta)
=q_{ib}-\theta\sum_c\epsilon_{abc}q_{ic}+O(\theta^2)$,
the usual active rotation of the vector's components about axis $a$.
Integration to a group representation additionally needs a strongly
continuous unitary action with these generators. Lie commutator
identities alone leave those domain and integrability obligations open.
For $h\ne0$, such an action is a representation of $SU(2)$; descent to
$SO(3)$ additionally requires a full $2\pi$ rotation to act as the identity.

The orbit-phase premise $e^{iL\theta/h_i}$ yields (A1) only after an additional
canonical observable/quantization prescription. A single orbit's angular
descent condition by itself supplies neither the tensor algebra nor its
mechanical generator identification. The present theorem begins at that
explicit algebraic extension.

## Mechanical closure forces a shared constant

**Theorem 1.** Under (A1)--(A2) and the monomial independence hypothesis,
mechanical closure holds for a scalar $h$ if and only if $h_i=h$ for
all $i$. It suffices to impose the single identity
$[L_x,L_y]=ihL_z$. For $h\ne0$, mechanical generator identification
is also equivalent to $h_i=h$ for all $i$.

*Proof.* The product rule for commutators gives

$$
[L_{ia},q_{jb}]=i\delta_{ij}h_i\sum_c\epsilon_{abc}q_{ic},\qquad
[L_{ia},p_{jb}]=i\delta_{ij}h_i\sum_c\epsilon_{abc}p_{ic}. \tag{A3}
$$

For example, writing $L_{ix}=q_{iy}p_{iz}-q_{iz}p_{iy}$ and
$L_{iy}=q_{iz}p_{ix}-q_{ix}p_{iz}$, their commutator has exactly the
surviving terms

$$
-i h_i q_{iy}p_{ix}+i h_i q_{ix}p_{iy}=ih_iL_{iz}.
$$

Different bodies commute, so closure of the sum is equivalent to

$$
\sum_i(h_i-h)L_{iz}=0. \tag{A4}
$$

The monomial $q_{ix}p_{iy}$ in (A4) occurs only in $L_{iz}$, with
coefficient $h_i-h$. Independence makes that coefficient zero for
each $i$, including a constituent with $h_i=0$. Conversely, equal
constants give closure in all three directions by the same calculation.

For generator identification, (A3) gives, for example,
$[L_x,q_{iy}]=ih_iq_{iz}$, whereas the required action is
$ihq_{iz}$. Independence makes $q_{iz}\ne0$, hence $h_i=h$.
The converse follows directly from (A3). $\square$

A restricted observable space needs the corresponding separation
hypothesis in place of monomial independence: each relation
$\sum_i c_iL_{ia}=0$ must force every $c_i=0$. Compression to a subspace
where all orbital $L_i$ vanish makes closure vacuous for arbitrary
$h_i$. A single orbit, expectation value or rigidly constrained
configuration can likewise lose the necessary separation. The theorem
uses observable identities valid for all admitted preparations and
configurations, with the constituents still individually accessible.

**Transitivity.** Form a graph whose vertices are bodies or species with
persistent constants $h_i$. Put an edge between two vertices when their
full pair algebra is admitted and its mechanical sum is required to
have one closure constant. Theorem 1 gives equality on each edge and
therefore throughout each connected component. Connectedness gives one
constant for the whole class, without assuming that every pair interacts
directly. Disconnected components remain unrelated unless a common
composite or generator condition links them. A context-dependent $h_i$
would require a further preparation-equivalence premise before this
argument could compare contexts.

**Role of three dimensions.** A single planar rotation generator has
$[L_z,L_z]=0$, which tests no normalization. In three dimensions the
non-abelian bracket in (A4) compares the mechanical sums internally.
Requiring the correct action on each $q_i,p_i$ already compares
normalizations in two dimensions by (A3). Three dimensions strengthen
the closure test; generator identification itself needs only one
nontrivial rotation plane.

## Rotation covariance and interaction compatibility

### Covariance with unequal constants

For arbitrary $h_i$, each scalar canonical block in (A1) is rotation
invariant. An explicit associative realization on polynomials is

$$
f*g=\mu\exp\left[\frac i2\sum_i h_i P_i\right] (f\otimes g),\qquad
P_i=\sum_a\left(\partial_{q_{ia}}\otimes\partial_{p_{ia}}
-\partial_{p_{ia}}\otimes\partial_{q_{ia}}\right). \tag{A5}
$$

The exponential terminates on polynomials. The constant derivative
operators commute, so either association of three factors gives the
same exponential of the sum over their three pairings. Each $P_i$ is
invariant under simultaneous spatial rotations. Thus (A5) supplies
covariance for every tuple $(h_1,\ldots,h_N)$.

If all $h_i\ne0$, define

$$
K_a=\sum_i L_{ia}/h_i.
$$

Equations (A3) give $[K_a,K_b]=i\epsilon_{abc}K_c$ (summed $c$)
and the correct rotations of all constituent observables. Concretely,
on $L^2(\mathbb R^{3N})$, $p_i=-ih_i\nabla_i$ yields
$\mathbf K=-i\sum_i\mathbf q_i\times\nabla_i$, which integrates to
simultaneous scalar rotations for arbitrary nonzero $h_i$. The
identification $K_a=L_a/h$ adds exactly the normalization tested in
Theorem 1. With some zero factors, spatial covariance still holds as
an automorphism; commutators with their central observables vanish,
so their rotations require an outer derivation.

### Central interactions and conservation

For classical Newton dynamics about a fixed inertial origin,
$\dot q_i=p_i/m_i$ and $\dot p_i=\sum_{j\ne i}F_{ij}$, the strong central
form of the Third Law is
$F_{ji}=-F_{ij}$ with $F_{ij}$ parallel to $q_i-q_j$. It gives

$$
\dot{\mathbf L}
=\sum_{i<j}(q_i-q_j)\times F_{ij}=0. \tag{A6}
$$

Equal and opposite forces together with centrality do the work here.
Equation (A6) uses neither a commutator nor an action constant. Transferring
this conservation law to the deformed observable algebra needs a
specified evolution law.

**Theorem 2 (conservation propagates equality along interacting pairs).**
Assume (A1), faithful configuration observables on open sets, and a
Hamiltonian

$$
H=\sum_i\frac{p_i^2}{2m_i}+\sum_{i<j}V_{ij}(r_{ij}),\qquad
r_{ij}=|q_i-q_j|. \tag{A7}
$$

Assume commutator differentiation
$[p_{ia},V]=-ih_i\partial_{q_{ia}}V$ on a common domain. This holds
algebraically for polynomial potentials, or on a smooth domain away
from collisions for the coordinate realization. Give time evolution
one fixed nonzero action normalization $h_t$,
$\dot A=[A,H]/(ih_t)$. Require conservation of the mechanical sum
for every admitted pair interaction, with other pair couplings
independently switchable off. For each tested edge require
$V_{ij}'(r_{ij})\ne0$ on some open set allowing
$q_i\times q_j\ne0$. Then conservation forces $h_i=h_j$ on that
edge, and therefore one value per connected interaction component.

*Proof.* The kinetic energies commute with each $L_i$. For one pair,
$\nabla_j V_{ij}=-\nabla_i V_{ij}$, and centrality gives
$(q_i-q_j)\times\nabla_i V_{ij}=0$. Consequently

$$
[\mathbf L,V_{ij}]
=i(h_i-h_j)q_i\times\nabla_i V_{ij}
=+i(h_i-h_j)\frac{V_{ij}'(r_{ij})}{r_{ij}}q_i\times q_j. \tag{A8}
$$

The configuration factor is a nonzero observable on the stated open
set. Conservation, equivalent to $[\mathbf L,H]=0$, forces $h_i=h_j$.
When constants agree on every interacting edge, (A8) proves the converse
conservation statement as well. $\square$

One central harmonic interaction suffices as a polynomial test:
$V_{ij}=k_{ij}|q_i-q_j|^2/2$, $k_{ij}>0$, gives the exact defect
$+ik_{ij}(h_i-h_j)q_i\times q_j$ (the displayed sign includes the earlier correction). This permits full configuration
variation and keeps every step inside the polynomial algebra.
Restriction to collinear configurations or to a pair's fixed
centre-of-mass frame would remove this particular torque test;
conservation about arbitrary fixed origins restores its stated scope.
An external central potential for each isolated body gives no such
exchange test and allows different constants.

Theorem 2 compares the $h_i$ but leaves their common value relative to
$h_t$ undetermined. Demanding the full Newton equations with the
physical Hamiltonian (A7) gives the stronger identities

$$
\dot q_i=\frac{h_i}{h_t}\frac{p_i}{m_i},\qquad
\dot p_i=-\frac{h_i}{h_t}\nabla_i V. \tag{A9}
$$

Requiring $\dot q_i=p_i/m_i$ for unrestricted momenta forces
$h_i=h_t$. This route already assumes a nonzero inner-commutator
clock. Alternatively, assigning each body its own denominator and
retaining all Newton equations must respect the shared product:
for any derivation $D$ with $Dp_{ia}=-\partial_{ia}V$,

$$
0=D[p_{ia},p_{jb}]
=i(h_i-h_j)\partial_{ia}\partial_{jb}V,\qquad i\ne j. \tag{A10}
$$

A nonzero mixed force derivative again equates the constants. This
is the main dynamical result of the note under the displayed derivation premise: it
needs no centrality and no angular momentum, and it holds for every
interacting pair. Equation
(A10) follows by applying the Leibniz rule to the zero cross commutator;
it exposes the compatibility obligation of separate denominators.
The common zero branch satisfies (A10) and supports ordinary classical
Hamiltonian evolution by a Poisson derivation.

### Simultaneous force kicks and time refinement

For a finite undirected graph $G=(V,E)$, take one canonical pair $Q_i,P_i$
per vertex on a common invariant dense domain $\mathcal D$ in a nonzero
Hilbert space for all polynomials in the pairs. This is the scalar version
of (A1), with
$[Q_i,P_j]=i a_i\delta_{ij}\mathbf 1$ and
$[Q_i,Q_j]=[P_i,P_j]=0$ on $\mathcal D$. The real $a_i$ have action units.
Use common mechanical units for position, momentum and time. Choose
real $g_{ij}=g_{ji}\ne0$ on each tested edge and put $g_{ij}=0$ off the
edges, including $i=j$. For the potential
$V(Q)=\sum_{\{i,j\}\in E}g_{ij}Q_iQ_j$, the pure force step holds $Q_i$
fixed and prescribes $\dot P_i=-\partial_i V=-\sum_jg_{ij}Q_j$.
Integrating this constant right hand side over a duration $\tau>0$
on $\mathcal D$ gives $Q_i'=Q_i$ and
$P_i'=P_i-\tau\sum_jg_{ij}Q_j$.

The position and mixed commutators are preserved because the positions
commute. For $i\ne j$, the only terms left in the momentum commutator
are

$$
\begin{aligned}
C_{ij}(\tau):=[P_i',P_j']
  &=-\tau\sum_k g_{jk}[P_i,Q_k]
    -\tau\sum_k g_{ik}[Q_k,P_j]\\
  &=i\tau(g_{ji}a_i-g_{ij}a_j)\mathbf 1
   =i\tau g_{ij}(a_i-a_j)\mathbf 1.
\end{aligned} \tag{A10a}
$$

This is the finite force-step form of (A10). Only the bounded central
extension of $C_{ij}(\tau)$ is normed. For each edge $e=\{i,j\}$,

$$
\eta_e=\frac{\|C_{ij}(\tau)\|}{|\tau g_{ij}|}
      =|a_i-a_j|. \tag{A10b}
$$

The commutator has units of momentum squared and $\tau g_{ij}$ has
units of momentum per length, so $\eta_e$ has action units. Exact
preservation of all the displayed relations for one such kick is
equivalent to equality of the constants on every tested edge. This
gives one real constant per connected component, including zero.
A zero coupling tests no relation. Along a sequence of nonzero
couplings tending to zero, the raw norm can go to zero at fixed
mismatch. The same loss of information occurs when $\tau$ tends to zero.

For $m$ equal pure force steps over fixed $T>0$, set $\tau=T/m$. After
$k$ steps the positions are still $Q_i$ and the momentum is
$P_i-k\tau\sum_jg_{ij}Q_j$, by adding the same shift at each step.
Thus (A10a) at the endpoint gives

$$
C_{ij}(T)=iTg_{ij}(a_i-a_j)\mathbf 1,\qquad
\|C_{ij}(T)\|=m\|C_{ij}(T/m)\|. \tag{A10c}
$$

For a nonzero fixed coupling, a vanishing endpoint defect in this
benchmark requires a cell defect $o(\tau)$, equivalently
$\|C_{ij}(\tau)\|/|\tau g_{ij}|\to0$. Refining time with a fixed unequal
pair gives an $O(\tau)$ cell defect and a nonzero endpoint defect.

Alternating force and free steps require control of how later steps
transport local defects on a common domain of the products. One sufficient
estimate in a norm controlling the endpoint compatibility errors is
$\|e_{k+1}\|\le(1+L\tau)\|e_k\|+\delta_k$, with $e_k$ the propagated
error, $\delta_k$ a bound on the cell defect in that norm and $L\ge0$.
Iteration bounds the initial error by $(1+L\tau)^m\|e_0\|$ and each $\delta_k$ by
$(1+L\tau)^{m-1-k}\delta_k$. Hence
$\|e_m\|\le e^{LT}(\|e_0\|+\sum_{k=0}^{m-1}\delta_k)$.
Convergence follows if the initial error and the sum tend to zero and
$L$ is bounded as the mesh shrinks. For joint time and graph refinement
the right hand side must tend to zero along the joint sequence to use
this estimate. Inferring the converse from the endpoint requires
control of cancellation. The following spring calculation supplies it
for specified alternating products.

### Response on an arbitrary drift-first grid

The final momentum test for a spring needs just one scalar response.
Put $w=\omega^2\ge0$, let $h_j=t_j-t_{j-1}>0$, $t_0=0$, $t_n=T$,
and use the cell and product
$$
 M_h=\begin{pmatrix}1&h\\-wh&1-wh^2\end{pmatrix},\qquad
 S_\pi=M_{h_n}\cdots M_{h_1}=\begin{pmatrix}A_\pi&B_\pi\\ C_\pi&D_\pi\end{pmatrix}.
$$
The variables are position and **velocity**. Drift precedes the kick at
the new position. Thus $B_\pi$ has time units and the response to a
unit of initial momentum at mass $m$ is $B_\pi/m$. The following
estimates hold without a step ratio or a minimum number of cells.

**Finite bound.** For $5wT^2\le24$,
$$
 T(1-5wT^2/24)\le B_\pi\le T .                                  \tag{R1}
$$
The same inequalities hold for the secant response to initial velocity
of a nonlinear acceleration $F$ with all its secant slopes in $[-w,0]$.
Take two launches at equal position with velocity difference $d>0$.
Divide their position difference by $d$ and call the result $x$.
At each right endpoint the difference of the kicks divided by $d$ is
$-h_j w_j x(t_j)$ with $0\le w_j\le w$ (take $w_j=0$ at equality).
For any vertex $u$,
$$
 x(u)=u-\sum_{t_j\le u} h_j (u-t_j)w_j x(t_j).
$$
Induct on vertices. The current kick contributes zero. If all earlier
values lie in $[0,t_j]$, the loss lies between zero and
$w\sum_{t_j\le u}h_j t_j(u-t_j)$. The least nonincreasing majorant
of $r(u-r)$ on $[0,u]$ equals $u^2/4$ up to $u/2$ and $r(u-r)$
thereafter. Each right-endpoint rectangle lies below its integral on
that cell. The whole integral is $u^3/8+u^3/12=5u^3/24$, closing the
induction. In the harmonic case $x(T)=B_\pi$.
[NewtonLean, HarmonicResponse](https://github.com/arivero/newtonlean/blob/49264cab2903f896ffafd489e44eb014e169179f/ModernLib/Diagnostic/HarmonicResponse.lean)
(reading: full module, Lean 4.34.1 build and dependency check). Its
rational proof tracks free extrapolation to every future $u$ with
budget $6tu^2-(2t-u)_+^3$ through time $t$, which is 24 times the
partial integral of this majorant.

A single step attains the upper bound. Two equal steps give
$T(1-wT^2/8)$. For unequal steps
$B_{(h,s)}-B_{(s,h)}=whs(s-h)$, so orientation matters.
The coefficient $5/24$ is optimal among bounds of the form
$T(1-cwT^2)$ even on arbitrarily short intervals. Indeed the
first-order loss divided by $w$ at $w=0$ is the right-endpoint
sum above. Take one step to $T/2$, then refine the second half.
Its sum approaches the majorant integral. First choose a finite
list with sum greater than $cT^3$ for any $c<5/24$, then take $w>0$
small. This also gives rational examples by continuity.

**What this response calibrates.** On the Schwartz core let
$[Q_0,P_0]=iaI$, with one supplied $a>0$, and implement these same
cells by the free and quadratic phase factors of the network proof
below, with inverse mass $1/m$ and stiffness $mw$. Then
$Q_T=A_\pi Q_0+(B_\pi/m)P_0$. For every unit vector in the core,
$$
 J_\pi=\langle[Q_0,Q_T]\rangle/i=a B_\pi/m,\qquad
 \frac{J_\pi}{\partial q_T/\partial p_0}=a
 \quad (B_\pi\ne0).
$$
The force and clock fix the denominator. This works at finite mesh,
with no ground-state choice. A lower bound $J_\pi\ge j_*>0$ at fixed
short $T$ would imply $a\ge mj_*/T$. Mechanical refinement alone
allows every $a$ to be rescaled together with $J_\pi$. Compare the
[quarter-period test](newton-neighbouring-motions.md#concentration-under-joint-refinement)
(reading: proposition and proof), which allows different trial
actions within a period under a specified wave-number matching rule.
Here each trial holds its constituent constants fixed along the grid.

**Exact infimum.** For $\omega>0$ let $z=\omega T$ and let $r$ be the
unique nonnegative solution of $r+\arctan r=z$. Put
$z_* = \sqrt2+\arctan\sqrt2$. Then
$$
 \inf_{\pi}\omega B_\pi=\frac{r(2-r^2)}{\sqrt{1+r^2}},
 \qquad 0< z\le z_* .                                            \tag{R2}
$$
The infimum uses all finite positive subdivisions. A first drift of
length $r/\omega$ with its full terminal kick, followed by arbitrarily
fine steps for the remaining time, approaches it. Thus $z_*$ is the
first loss of a strictly positive margin uniform over all partitions.
The first large cell in this optimization stays macroscopic at fixed
$z$. Along vanishing maximum step the response tends instead to
$\sin(z)/\omega$ by consistency and stability. The [oscillator Hessian
comparison](balaban-newton-time-blocking.md#3-the-action-hessian-and-elimination)
(reading: (10)–(11) and (16)–(17)) uses trapezoidal weights
$(h_j+h_{j+1})/2$ at the interior vertices. Those are different
from $h_j$ on an unequal grid. The two equal-step formulas agree.

*Proof.* Scale time by $\omega$ and position by $\omega$ for the
unit-velocity launch. In the rest of this proof $x$ is dimensionless.
Replace the atoms of size $\omega h_j$ at $\omega t_j$ by any positive
measure $\mu$ on $[0,z]$ of mass $z$ with $\mu([0,t])\le t$. This
allows a unit rate of impulse to be postponed. Solve
$$
 x(t)=t-\int (t-s)_+ x(s)\,d\mu(s).
$$
The larger class is compact after rescaling to probability measures
on $[0,1]$. Equivalently its quantiles dominate the uniform quantiles,
or its integrals against continuous increasing functions dominate
the uniform integrals. These closed inequalities characterize the
constraint by approximation of interval indicators.

The integral equation has a uniformly convergent iteration series.
Its term with $j$ integrations has modulus at most
$z^{2j+1}/j!$, since the kernel vanishes at ties and forces strict
ordering. Each term after rescaling integrates a continuous product
of positive parts against a product measure. Thus the endpoint minimum
$M(z)$ exists and is continuous in $z$ on bounded intervals. The same
series gives $M(z)=z+O(z^3)$ near zero. At $z_*$, an atom of mass
$\sqrt2$ at $\sqrt2$ followed by Lebesgue measure to $z_*$ gives zero
by the oscillator solution below. There is therefore a first zero
$z_0\in(0,z_*]$.

Fix $z<z_0$ and a minimizing measure. Then $x(t)>0$ for $0<t\le z$.
Indeed truncate the measure at $t$ and put the missing mass at $t$,
which does not change $x(t)$. The resulting measure is admissible
for duration $t$. Define the backward solution
$$
 y(t)=z-t-\int (s-t)_+ y(s)\,d\mu(s).
$$
Both functions are continuous with slopes of bounded variation.
Their slope measures on the interior are respectively $-x\,d\mu$
and $-y\,d\mu$. Thus $x'y-xy'$ is constant, including through the
jumps, equal to $x(z)>0$ at the right boundary. Since
$(y/x)'=-x(z)/x^2$ almost everywhere and $y(z)=0$, $y$ is positive
to the left in the interior. Both functions are concave. The product
$xy$ has a unique maximum at some $a\in(0,z)$ since its logarithm is
concave and any interval of maxima would force both functions constant
there by strict concavity of the logarithm on values and concavity of
each function. That would contradict the Wronskian.

For any admissible $\nu$, the derivative of the endpoint along
$(1-\eta)\mu+\eta\nu$ at $\eta=0$ is
$$
 -\int x(s)y(s)\,d(\nu-\mu)(s).
$$
In the iteration series mark each integration in turn. The earlier
integrations sum to $x(s)$, the later ones to $y(s)$, leaving the
minus sign of the marked interaction. Absolute convergence follows
from the same ordered bound with $\mu+\nu$ and the extra factor $j$.
Minimality therefore requires maximizing $\int xy\,d\nu$. Assign
each uniform time $s$ its quantile image $t\ge s$. The unique best
image is $\max(s,a)$ because the product increases strictly up to
$a$ and decreases strictly afterwards. These choices are jointly
admissible. Hence the minimizing measure must be
$a\delta_a+\mathbf1_{(a,z)}dt$.

For this family the position and outgoing slope at $a$ are $a,1-a^2$.
The endpoint and its derivative with respect to the switch time are
$$
 f_z(a)=a\cos(z-a)+(1-a^2)\sin(z-a),\qquad
 f_z'(a)=a\{a\cos(z-a)-\sin(z-a)\}.
$$
Since $z\le z_*<\pi$, the interior critical point requires
$z-a<\pi/2$ and $a+\arctan a=z$. Substitution gives (R2) below
$z_0$. Continuity forces $z_0=z_*$. The single initial step and fine
tail converge weakly to the optimizing measure, so the infimum is the
same in the original class, including at the threshold. $\square$

The bound in (R2) also bounds restoring secants from below up to the
threshold, after dividing by $\omega$. Subtract the constant-$w$
recurrence from the variable one. Each additional velocity increment
$h_j(w-w_j)x(t_j)$ is transported to the chosen endpoint by the
constant-$w$ response of its remaining suffix. These responses are
nonnegative by (R2), including zero on the empty suffix. Induction
over prefixes gives $x(t_j)\ge B_{\pi|_{[0,t_j]}}\ge0$ and then
$x(T)\le T$ by the loss formula. This uses only secant bounds on the
actual pairs of positions.

### A spring tested only at the last vertex

Take one coordinate per body. Write $q,p$ as two-component columns,
$e=(1,-1)^{\mathsf T}$ and let $H$ be a constant symmetric positive
definite inverse kinetic matrix. A cell of duration $h$ acts by
$$
 q'=q+hHp,\qquad p'=p-h\kappa e e^{\mathsf T}q',\qquad \kappa>0.
$$
With $H=\operatorname{diag}(1/m_A,1/m_B)$ this is precisely
[NewtonLean's reciprocal spring](https://github.com/arivero/newtonlean/blob/49264cab2903f896ffafd489e44eb014e169179f/ModernLib/Diagnostic/ReciprocalPhase.lean#L54-L80)
at zero constant load (reading: cell, schedule and momentum theorem).
Define $\gamma=e^{\mathsf T}He>0$ and $w=\kappa\gamma$. The relative
pair $(x,v)=(e^{\mathsf T}q,e^{\mathsf T}Hp)$ obeys $M_h$ exactly.

Give the initial pairs the brackets of (A10a) with constants
$a_A,a_B$, on a common invariant polynomial domain. For a concrete
realization take $Q_i$ multiplication and $P_i=-ia_i\partial_i$ on
Schwartz functions. One can add commuting constants to the momenta.
Propagate the **linear expressions** by the mechanical cells and test
whether a common unitary could implement the endpoint. In particular
the terminal momenta must still commute for such an implementation
preserving the products on the domain. No intermediate bracket test
is assumed. The resulting commutator is a scalar times the identity,
so its bounded extension has an unambiguous norm.

**Endpoint theorem.** With $\pi^R$ the reversed duration list,
$$
 [P_A^\pi,P_B^\pi]
 =i\kappa(a_B-a_A)B_{\pi^R}(w)\,I.                              \tag{R3}
$$
Every cell is self-adjoint for the bilinear pairing
$v\tilde v-wx\tilde x$. Transferring one factor at a time to the
other argument reverses the order. The initial data $(1,0)$ and
$(0,1)$ give $C_\pi=-w B_{\pi^R}$ and the two velocity inputs
give $D_\pi=D_{\pi^R}$. Total momentum is conserved and
$\Delta v=\gamma\Delta p_A$. Consequently
$$
 p_A^\pi=p_A-\kappa B_{\pi^R}(q_A-q_B)
       +\frac{D_\pi-1}{\gamma}\,e^{\mathsf T}Hp,\qquad
 p_B^\pi=p_A+p_B-p_A^\pi .
$$
Commuting the first row with $P_A+P_B$ proves (R3), including the
sign. The kinetic cross term enters the tested frequency through
$\gamma$. No diagonalization or simultaneous measurement of positions
and velocities is needed.

At fixed $\sqrt w T<z_*$ and $T>0$, divide the observed defect norm
by $\kappa$ times the lower response in (R2) to bound $|a_A-a_B|$.
For $5wT^2<24$ the simpler rational divisor is
$\kappa T(1-5wT^2/24)$. The bounds are independent of the number and
ordering of the steps. Vanishing final defects force matching even
if the two constants vary between trials, provided this divisor stays
uniformly positive. At the first loss of uniformity reverse the
optimizing sequence in (R2) to hide a fixed mismatch. At unit masses,
$\kappa=1$ and two unit steps, $w=2$ and $B_{\pi^R}=0$ exactly.
This cancellation concerns the terminal momentum test only. If the
maximum step vanishes at fixed $T$, the divisor tends in magnitude
to $\kappa|\sin(\sqrt w T)|/\sqrt w$, so full refinement can recover
the test beyond the all-partition window except at resonances.

Two independently chosen finite sampling grids with common duration
admit a sorted union. Drift both bodies and recompute each spring
impulse on that union. This operation preserves the clocks and can
change both paths. The original course of either body cannot be held
fixed while inserting the missing kicks. The [rational endpoint
proof](https://github.com/arivero/newtonlean/blob/49264cab2903f896ffafd489e44eb014e169179f/ModernLib/Diagnostic/SpringEndpoint.lean)
(reading: full module, Lean 4.34.1 build and dependency check) covers
the two momentum rows, (R3)'s alternating coefficient, (R1)'s margin,
the zero example, common breakpoints and paths of separately tested
edges. It uses $K$ for the inverse matrix denoted here by $H$. The
[one-body load test](https://github.com/arivero/newtonlean/blob/49264cab2903f896ffafd489e44eb014e169179f/ModernLib/Diagnostic/AppliedForce.lean#L106-L125)
(reading: theorem and proof) can separately remove a kinetic cross
term under its measured-response and fixed spring-gain hypotheses.

### One terminal test on a network with independent spring clocks

The preceding edge tests can be replaced by a single evolution on
the whole graph. Let $H$ now be the constant positive definite
symmetric inverse kinetic matrix on $n$ bodies. Each undirected edge
$e=ij$ has $\kappa_e>0$ and $b_e=e_i-e_j$ in the vertex basis. Give
each edge an arbitrary positive subdivision of $[0,T]$. Drift with
velocity $Hp$ to each time in the union, and kick by $-L_s q(s)$,
where
$$
 L_s=\sum_{e\text{ due at }s}\kappa_e h_{e,s} b_e b_e^{\mathsf T},
 \qquad L=\sum_s L_s=T\sum_e\kappa_e b_e b_e^{\mathsf T}.
$$
Here $h_{e,s}$ is the time since *that edge's* previous kick or the
start. The two ends get opposite impulses at the same event. This
hypothesis excludes a delayed reaction at just one end. The
displacement used at a kick is its current value.

Write the last two blocks of the transfer as $p'=Cq+Dp$. Set
$A=\operatorname{diag}(a_i)$ and $E_{ij}I=[P'_i,P'_j]/i$. Each
drift and kick is a symplectic shear by symmetry of its matrix.
Multiplying the standard symplectic form through the product gives
$CD^{\mathsf T}=DC^{\mathsf T}$, independently of the trial constants.
Where $D$ is invertible, $F=D^{-1}C$ is symmetric and
$$
 E=CAD^{\mathsf T}-DAC^{\mathsf T},\qquad
 (D^{-1}ED^{-\mathsf T})_{ij}=F_{ij}(a_j-a_i).                  \tag{R4}
$$
This is exact at any duration with invertible $D$. Thus the relevant
graph for equality is the support of the off-diagonal entries of
$F$. In particular no independent switching off of spectators is
needed if all the intended edges survive in $F$.

**An explicit short-time margin.** Use maximum absolute row sum for
matrix norms and entrywise absolute value inside sums. Put
$$
 l=\left\|\sum_s |L_s|\right\|_\infty
   =2T\max_i\sum_{e\ni i}\kappa_e,\qquad
 \theta=T\|H\|_\infty l .
$$
For $\theta<1/2$ one has
$$
 \|D^{-1}\|_\infty\le\frac{1-\theta}{1-2\theta},\qquad
 \|F+L\|_\infty\le\frac{2l\theta}{1-2\theta}.                  \tag{R5}
$$
Indeed the two initial-data blocks $X,Y$ of $q(t)$ satisfy
$$
 (X(t),Y(t))=(I,tH)-\sum_{s\le t}(t-s)HL_s(X(s),Y(s)).
$$
For any block $Z(s)$, each absolute row sum of
$\sum_s c_s L_s Z(s)$ is bounded by
$l\sup_s\|Z(s)\|_\infty$ when $|c_s|\le1$, by summing first over
the output columns. Thus the suprema of $\|X\|_\infty,\|Y\|_\infty$
are at most $1/(1-\theta), T\|H\|_\infty/(1-\theta)$ respectively,
and $\sup\|X-I\|_\infty\le\theta/(1-\theta)$. The impulse sums
$C=-\sum L_sX(s)$, $D=I-\sum L_sY(s)$ give
$\|C+L\|_\infty\le l\theta/(1-\theta)$ and
$\|D-I\|_\infty\le\theta/(1-\theta)$. The Neumann series and
$F+L=D^{-1}(C+L+(D-I)L)$ prove (R5).

Whenever $m_e=T\kappa_e-2l\theta/(1-2\theta)>0$, (R4) gives
$$
 |a_j-a_i|\le
 \frac{(1-\theta)^2}{(1-2\theta)^2}
 \frac{\max_{r,s}|E_{rs}|}{m_e}.                               \tag{R6}
$$
The two row sums in each transformed entry explain the square.
On every fixed connected graph with positive couplings these margins
hold on a common short interval since the correction is $O(T^3)$.
For example if the weighted degrees are bounded by $d_*$, the inverse
matrix norms by $H_*$ and the tested spanning-tree springs below by
$k_*>0$, it suffices to take $2T^2H_*d_*<1/4$ and
$16T^2H_*d_*^2<k_*$. This works uniformly in the number of bodies.
Use the right side of (R6) as an upper edge cost in the path and
resistance bounds below. A growing diameter can still magnify the
error. If $D$ is singular or a required entry vanishes, this particular
inversion gives no such inference.

Every common positive $a$ implements these maps on the standard
Schwartz core by the free Fourier multiplier and the position
quadratic phase with that denominator. The multiplier exponents are
$-ih p^{\mathsf T}Hp/(2a)$ and $-iq^{\mathsf T}L_s q/(2a)$.
Both preserve Schwartz space, and differentiation gives the indicated
shears. Common zero also passes every coefficient test in the
commuting classical model. Scaling all action constants to zero
together leaves every mechanical response unchanged.

### Uniform matching on growing interaction graphs

**Shortest paths.** For a connected finite graph, fix a reference vertex
$r$. On a path $\gamma=(r=v_0,v_1,\ldots,v_\ell=v)$, the increments
$a_{v_j}-a_{v_{j-1}}$ telescope to $a_v-a_r$. Taking absolute values and
minimizing over paths gives

$$
|a_v-a_r|\le d_\eta(r,v):=\min_{\gamma:r\to v}\sum_{e\in\gamma}\eta_e,
\qquad
\max_v d_\eta(r,v)\le \operatorname{diam}(G)\max_e\eta_e . \tag{A10d}
$$

Here the nonnegative lengths $\eta_e$ are the normalized defects
(A10b). The diameter bound uses a path of minimum edge count. On a singleton
there are no differences to bound. On a fixed
finite graph, convergence of every normalized edge defect to zero
therefore gives uniform matching. For connected graphs $G_N$ with
references $r_N$, $\max_v d_{\eta,N}(r_N,v)\to0$ suffices. In
particular the diameter times the largest normalized defect may tend
to zero. Edgewise convergence alone can fail even when the largest
edge defect tends to zero, as the path below shows.

**Sharp resistance bound.** Choose positive dimensionless weights $w_e$
as graph conductances. These are declared inputs. For an arbitrary
orientation, let $B$ be the incidence matrix with
$(Ba)_e=a_{\rm head}-a_{\rm tail}$, and put $W=\operatorname{diag}(w_e)$.
The graph Laplacian and the quadratic defect are

$$
L_w=B^{\mathsf T}WB,\qquad
\mathcal E_w(a)=a^{\mathsf T}L_wa=\|W^{1/2}Ba\|_2^2
  =\sum_{e=\{i,j\}}w_e\frac{\|C_{ij}(\tau)\|^2}{|\tau g_{ij}|^2}.
  \tag{A10e}
$$

The quadratic form vanishes exactly on constant vectors by positivity of the
weights and connectedness. Thus the Moore–Penrose inverse $L_w^+$
is the inverse on $\mathbf 1^\perp$ and zero on constants. For
$j=e_v-e_r$, where $e_v$ is the coordinate vector at $v$, set
$x=L_w^+j$. Since $j\perp\mathbf 1$, we have $L_wx=j$ and

$$
\begin{aligned}
a_v-a_r &= x^{\mathsf T}L_wa
          =\langle W^{1/2}Bx,W^{1/2}Ba\rangle,\\
\|W^{1/2}Bx\|_2^2 &= x^{\mathsf T}L_wx
                    =j^{\mathsf T}L_w^+j=:R_w(r,v).
\end{aligned}
$$

Cauchy–Schwarz now gives

$$
|a_v-a_r|^2\le R_w(r,v)\,\mathcal E_w(a). \tag{A10f}
$$

Here $R_w$ is the dimensionless effective resistance. For $r\ne v$,
equality in Cauchy–Schwarz requires $W^{1/2}Ba$ to be a scalar
multiple of $W^{1/2}Bx$. The kernel computation then gives exactly
$a=c\mathbf 1+\lambda L_w^+(e_v-e_r)$ for real $c,\lambda$.
Any nonzero $\lambda$ gives a nonconstant equality case, proving
optimality of the coefficient. For $r=v$ both sides vanish.
[Klein and Randić, *Resistance distance*, §3, Theorem A](https://math.pku.edu.cn/teachers/yaoy/Fall2011/KleinRandic1993.pdf#page=7)
(passage) and [issue #7, resistance calculation](https://github.com/arivero/navstokgap/issues/7#issuecomment-7055117533)
(full-read).

For the growing graphs, let $R_N^{\max}=\max_v R_{w,N}(r_N,v)$.
An application needs a physical estimate of the **total calibrated
defect** in (A10e). For instance, suppose the force model supplies
an action tolerance $\varepsilon_N$ with
$\sum_e w_{N,e}\|C_{N,e}(\tau_N)\|^2/|\tau_N g_{N,e}|^2
\le\varepsilon_N^2$, uniformly over the time refinements used at each
$N$. The weights and the tolerance are separate from the tested couplings.
Taking the maximum in (A10f) gives

$$
\max_v |a_{N,v}-a_{N,r_N}|
 \le \sqrt{R_N^{\max}\mathcal E_{w,N}(a_N)}
 \le \sqrt{R_N^{\max}}\varepsilon_N . \tag{A10g}
$$

In particular $R_N^{\max}\mathcal E_{w,N}(a_N)\to0$ suffices for
uniform matching, and $R_N^{\max}\varepsilon_N^2\to0$ suffices
when using the tolerance. Both use the nonzero duration and coupling
of each tested edge. Convergence to a single action across the sequence
also needs convergence of the reference values.

**Unit path.** Take $N$ unit-weight edges on the vertices $0,\ldots,N$
and let $a_j=A(1-j/(N+1))$ for fixed action $A>0$. Every constant is
positive and every edge length is $A/(N+1)\to0$. The unique path
from $0$ to $N$ gives $d_\eta(0,N)=NA/(N+1)=a_0-a_N\to A$,
and $a_N=A/(N+1)\to0$. To compute $R_w(0,k)$ for $k>0$, take
$x_j=\min(j,k)$ minus its mean over the path. The forward differences
are one for $j<k$ and zero for $j\ge k$. The path Laplacian takes
the incoming difference minus the outgoing one, with the missing
endpoint differences zero. Thus $L_wx=e_k-e_0$, and the mean-zero
solution has $x_k-x_0=k$. This gives $R_w(0,k)=k$ and

$$
R_N^{\max}=N,\qquad
\mathcal E_{w,N}(a)=\frac{NA^2}{(N+1)^2},\qquad
R_N^{\max}\mathcal E_{w,N}(a)=\frac{N^2 A^2}{(N+1)^2}\longrightarrow A^2.
$$

The endpoint saturates (A10f). This family has a fixed positive
reference and loses both uniform matching and a uniform positive floor.

**Unit complete graph.** For $K_n$, $n\ge2$, the diagonal of $L_w$
is $n-1$ and each off-diagonal entry is $-1$. Hence
$L_w=nI-\mathbf 1\mathbf 1^{\mathsf T}$ acts as $nI$ on
$\mathbf 1^\perp$. For distinct $r,v$ this gives
$L_w^+(e_v-e_r)=(e_v-e_r)/n$, and $R_w(r,v)=2/n$.
Then $R_N^{\max}\mathcal E_{w,N}\to0$ holds if
$\mathcal E_{w,N}=o(n)$ in common action units with $n=|V(G_N)|$.
A single vertex shifted by $A$ from a common value costs $(n-1)A^2$ and keeps a
maximal difference of $A$ from a reference among the unshifted vertices.

### Conditional positivity from an oscillator reference

Suppose independently that every reference coefficient satisfies
$a_{N,r_N}\ge a_\star>0$ in common action units. Combining this with
(A10g), for the calibrated defects (A10b), gives

$$
\min_v a_{N,v}
 \ge a_\star-\sqrt{R_N^{\max}\mathcal E_{w,N}(a_N)}. \tag{A10h}
$$

If $R_N^{\max}\mathcal E_{w,N}(a_N)<a_\star^2/4$, every vertex
has action $>a_\star/2$. All the kick defects depend on differences,
so adding a common real constant changes none of the graph estimates.

For one conditional source of the reference, assume that the isolated
reference at each $N$ is a spinless regular planar oscillator at the
same sharp $J>0$. Use its canonical reduced action $a=a_{N,r_N}$,
with $J/a$ a positive integer, also as the coefficient tested by
the mechanical kick. Use the equilibrium work convention of two
endpoint energy readings and hold the two temperatures $\theta$ and $\theta/2$
in energy units and the compression $\omega\to2\omega$ fixed as
$N$ varies. Set $z=2a\omega/\theta$. The dimensionless response
$B_a=[G_a(\theta,\omega)-G_a(\theta/2,\omega)]/(\theta/2)$
for $G_a=F_a(\theta,2\omega)-F_a(\theta,\omega)$ satisfies
$e^{B_a}=1+\operatorname{sech}z$. [Oscillator equations (4), (6)
and (7)](thermal-action-central-force.md#the-reduced-action-in-the-regular-canonical-theory)
(passage).

Assume $B_a\le b$ at every reference for one fixed $0<b<\log 2$.
Then $1/\cosh z\le e^b-1$, so
$\cosh z\ge (e^b-1)^{-1}>1$. Inverting on $z\ge0$ gives the
same positive lower bound on every graph,

$$
a_\star=\frac{\theta}{2\omega}
 \operatorname{arcosh}\!\left(\frac{1}{e^b-1}\right)>0.
  \tag{A10i}
$$

This uniform finite-temperature input is stronger than pointwise
Nernst. To test the distinction, assign $a_{N,v}=J/N$ for every
vertex on any sequence of connected graphs. This has the allowed
integer $J/a=N$ and makes every calibrated defect and
$\mathcal E_{w,N}$ zero. For each fixed $N$, $z\to\infty$ as
$\theta\downarrow0$. Differentiating
$G_a=\omega(J+a)+\theta\log(1+e^{-z})$ at fixed $a,\omega,J$ gives the
entropy loss in units of $k_B$,
$\log(1+e^{-z})+z/(1+e^z)\le(1+z)e^{-z}\to0$.
At fixed positive $\theta,\omega$, $z=2J\omega/(N\theta)\to0$,
so $B_{J/N}\to\log 2$ and eventually exceeds any fixed
$b<\log 2$. The exactly matched positive action $J/N$ tends to
zero. [Issue #7, thermal reference and counterexample](https://github.com/arivero/navstokgap/issues/7#issuecomment-7143241381)
(full-read).

The mechanical contact question in [issue #5](https://github.com/arivero/navstokgap/issues/5)
concerns when the reciprocal force premise applies. The
[two-oscillator exchange example](thermal-action-central-force.md#two-interacting-oscillators-and-a-common-action)
(passage) allows unequal actions with equilibrium and cyclic work.
For the alternating spring systems, (R3) and (R6) give edge costs
from final momentum brackets. A bound on their accumulation along a
growing family and justification of the uniform reference response
remain physical obligations. Identifying the propagated action with
a universal physical $\hbar$ requires further input.

## The common zero branch and angular representations

**Corollary (universality and positivity).** Theorem 1 forces a common
real value, with $h=0$ allowed. If one constituent has an independently
established $h_i\ne0$, connected composition propagates its nonzero value
to the entire component. The positivity input lies in that reference
constituent. Theorem 2 likewise permits all $h_i=0$; its commutator
clock then gives trivial evolution. Classical nontrivial dynamics uses
the Poisson bracket instead.

For the common family (A5), all real $h$ give associative algebras.
At $h=0$ the product is ordinary multiplication. Spatial rotations
remain non-abelian: their derivations are
$D_a f=\{f,L_a\}_{\rm P}$, and classical angular momenta obey
$\{L_a,L_b\}_{\rm P}=\epsilon_{abc}L_c$. The Poisson algebra supplies
the rotation structure while the multiplication algebra is commutative.
For polynomial observables the common Moyal family has

$$
\lim_{h\to0}\frac{[f,g]_{*_h}}{ih}=\{f,g\}_{\rm P}. \tag{A11}
$$

Requiring a nontrivial rotation to be implemented specifically by
$\exp(-i\theta L_a/h)$ selects $h\ne0$ in the premise. Its formula
requires division by $h$; classical rotations remain perfectly defined
by their derivations at zero. A strongly continuous unitary rotation
representation alone also leaves this choice open: pullback rotates
classical phase-space functions in $L^2$ using differential generators,
while measured classical angular momenta act by multiplication.

For $h\ne0$, supply self-adjoint angular generators integrating to a
unitary $SU(2)$ representation. Its irreducible sectors have

$$
J^2=h^2j(j+1),\qquad J_z=hm,\qquad
j\in\{0,\tfrac12,1,\tfrac32,\ldots\},\quad
m=-j,-j+1,\ldots,j. \tag{A12}
$$

Here $J$ denotes total angular momentum, including any supplied
internal spin. To recall the dimensionless argument, put $K=J/h$ and
$K_\pm=K_x\pm iK_y$. Then
$[K_z,K_\pm]=\pm K_\pm$ and
$K_\mp K_\pm=K^2-K_z^2\mp K_z$. In an irreducible unitary sector,
positivity bounds the ladder above and below. Its highest weight $j$
has $K^2=j(j+1)$; the lowest weight is $-j$, so $2j$ is a nonnegative
integer. A full rotation acts by $e^{-2\pi im}=(-1)^{2j}$;
$SO(3)$ descent retains integer $j$.

For ordinary scalar orbital wavefunctions, $L=q\times(-ih\nabla)$
has integer orbital labels and spherical harmonics. The canonical
angular algebra and this orbital spectrum are standard; see
[Tong, *Quantum Mechanics*, §§4.1.1--4.1.2](https://www.damtp.cam.ac.uk/user/tong/qm/qmhtml/S4.html)
(passage, commutator and spherical-harmonic derivations read).
Half-integer spin requires additional internal degrees of freedom or
an explicitly different state space. The central-force orbital
construction supplies no such degrees of freedom by itself.
If independent spin observables commute with the orbital variables,
requiring $J=L+S$ to rotate those variables still gives (A3), hence the
same orbital universality result. Requiring it also to rotate each
nontrivial spin algebra fixes the spin normalization in the same way.

Equation (A12) supplies dimensionless spectral ratios. The Casimir is
discrete; its factor $j(j+1)$ is integer for integer $j$ and can be
fractional for half-integer $j$. Conditional on fixed $|h|>0$, the
smallest nonzero $J^2$ among all integer sectors is $2h^2$, and among
all $SU(2)$ sectors it is $3h^2/4$. A chosen representation can omit
these sectors; the scalar sector $j=0$ always remains an allowed
representation. Both spectral factors leave the dimensional value of $h$ free.

More explicitly, rescaling $J\mapsto\lambda J$, $h\mapsto\lambda h$
for $\lambda>0$ preserves the generators $K$, all rotation matrices,
and the integer/half-integer labels. A measured nonzero magnitude
$\ell$ and a known $j>0$ would fix
$|h|=\ell/\sqrt{j(j+1)}$, using that dimensional measurement as input.
With only $\ell$ fixed, unbounded $j$ allows values tending to zero.
Several specified component and Casimir eigenvalues can further
constrain $j$ and their ratios; this constitutes additional spectral
data. The scale freedom of the representation conditions alone remains.

## Relation to fluctuation composition and dimensional selection

The [classical composition note, §§1--3](composition-universality.md)
(full-read) concerns a fluctuation coefficient $\kappa(m)\ge0$ and
independent displacement variances. Its whole-body premise is

$$
\kappa(m_1+m_2)
=\frac{m_1\kappa(m_1)+m_2\kappa(m_2)}{m_1+m_2}.
$$

For all positive masses, $f(m)=m\kappa(m)$ is additive and nonnegative,
hence linear; $\kappa(m)=K\ge0$. A reference constituent then supplies
$K=m_0u_0^2/\lambda_0>0$ under the stated nonzero-speed and finite-rate
premises. The rotation theorem replaces this mass-additivity premise
with mechanical generator identification and separation of constituent
observables. A connected species graph suffices, and arbitrary positive
masses need not be admitted. Both arguments propagate a coefficient;
each obtains positivity only with additional input. Identifying $K$
with the phase constant $h$ remains another physical obligation.

There is an exact parallel in centre and relative variables. Set
$M=m_1+m_2$, $\mu=m_1m_2/M$,

$$
R=\frac{m_1q_1+m_2q_2}{M},\quad r=q_1-q_2,\quad
P=p_1+p_2,\quad p=\frac{m_2p_1-m_1p_2}{M}.
$$

Bilinearity in (A1) gives

$$
\begin{aligned}
{}[R_a,P_b]&=i\delta_{ab}\frac{m_1h_1+m_2h_2}{M},&
[r_a,p_b]&=i\delta_{ab}\frac{m_2h_1+m_1h_2}{M},\\
[R_a,p_b]&=i\delta_{ab}\frac{\mu}{M}(h_1-h_2),&
[r_a,P_b]&=i\delta_{ab}(h_1-h_2).
\end{aligned} \tag{A13}
$$

Thus canonical independence of the centre and relative algebras forces
$h_1=h_2$. The classical note has the corresponding covariance
$\operatorname{Cov}(\Delta R,\Delta r)=\Delta(\kappa_1-\kappa_2)/M$;
for its Gaussian preparations vanishing covariance gives statistical
independence. Equation (A13) concerns commuting observable algebras,
which can carry correlated or entangled states. The two independence
premises have distinct meanings despite their matching coefficients.

The [fifth-postulate note](principia-fifth-postulate.md) (full-read)
places these results as follows. Its Theorem B obtains a single Moyal
constant under full affine symplectic covariance. Applying that premise
to the combined phase space already includes transformations mixing
bodies, including (A13), whereas separate one-body covariance allows
one constant per factor as in (A5). Theorem 1 isolates a narrower
comparison using physical angular generators; it leaves general
star-product uniqueness to the stronger covariance theorem. Theorem A
retains the common zero and nonzero families under its Newton equations.
Theorems C and E give conditional disturbance and concentration bounds
once $|h|>0$ is supplied. Theorem D records action rescaling. The
Gaussian state restriction of B' supplies its own $\zeta$ in a
commutative algebra; spatial rotations and the present commutator
test leave a relation $2\zeta=|h|$ to an additional premise.

Finally, [the dimensional note, Theorem A](action-unit-dimensional-selection.md)
(full-read) applies to a universal floor $g(c)$ determined by fixed
constants $c_r$. If an action product exists, its form is

$$
g(c)=\left(\prod_r c_r^{a_r}\right)F(\pi_1,\ldots,\pi_s),\qquad
\sum_r a_r d_r=(1,2,-1). \tag{A14}
$$

It reduces to a pure number times the product when the fixed constants
have no independent dimensionless products. Rotation angles, group
structure constants, $j$ and $m$ are dimensionless and add no action
unit to (A14). When the fixed constants admit no action-dimensional
product, Theorem A allows only a zero or infinite universal floor;
dimensionless rotations preserve that conclusion. Treating $h$ as a new independent fixed constant makes
$|h|$ the supplied unit. Deriving a universal $|h|$ from pre-existing
constants instead requires dimensional homogeneity and the same
covariance argument as (A14); angular universality provides no value
for its dimensionless factor or proof of its positivity. For the
fixed $k_e=e^2/(4\pi\epsilon_0)$, $c$ and $G$ of that note, this would
read $|h|=Ck_e/c$. The rotation theorem leaves $C$ undetermined.
A coefficient and the infimum of a specified action observable also
need a proved relation before (A14) can be used as a floor statement.

## Global spin phases

### Classical patches and complete dynamics

Let the spin direction n lie on the unit sphere with polar coordinates
$(\theta,\phi)$. Supply $s>0$ with action units and define

$$\omega_s=s\sin\theta\,d\theta\wedge d\phi,
\qquad \int_{S^2}\omega_s=4\pi s. \tag{P1}$$

For any smooth real Hamiltonian H, define the vector field by
$\iota_{X_H}\omega_s=-dH$. Nondegeneracy gives a unique smooth vector field;
compactness gives its complete flow. Thus s may be any positive real value.
There is no globally defined one-form with derivative $\omega_s$, since the
integral of an exact two-form on the closed sphere would vanish.

Instead use regular north and south potentials

$$\alpha_N=s(1-\cos\theta)d\phi,\qquad
\alpha_S=-s(1+\cos\theta)d\phi. \tag{P2}$$

Each has derivative $\omega_s$. On a simply connected part of the overlap,

$$\alpha_N-\alpha_S=2s\,d\phi=d(2s\phi). \tag{P3}$$

The local actions $S_U=\int[\alpha_U(\dot n)-H(n)]dt$ differ by an endpoint
term. Their fixed-endpoint variations agree, yielding the same global
Hamiltonian equation. The azimuth is not single-valued on the entire overlap;
going around it changes $2s\phi$ by $4\pi s$. This constant ambiguity does
not change the equations. Classical variational consistency requires the
local derivatives to agree, not a globally single-valued real action value.

As a concrete clock, take $H=-\Omega s\cos\theta$, where $\Omega$ has inverse
time units. The equation gives $\dot\phi=\Omega$, $\dot\theta=0$. Multiplying
s and H by the same positive factor leaves this physical-time motion intact.

### The additional phase premise

Now supply $K>0$ with action units and ask for phase transport compatible
with the local factors $\exp(iS_U/K)$. On the overlap the transition phase,
up to convention for its inverse, is

$$g_{NS}(\phi)=\exp(i2s\phi/K).$$

This must be single-valued when $\phi$ advances by $2\pi$. Hence

$$\exp(i4\pi s/K)=1
\quad\Longleftrightarrow\quad \frac{2s}{K}\in\mathbb Z. \tag{P4}$$

The same condition follows by spanning a closed loop with a surface: two
spanning surfaces differ by an integer number of spheres, so their geometric
actions differ by $4\pi s$ times an integer. Equation (P4) makes the exponent
independent of this choice. For open paths the transport is a map between
endpoint phase fibres, rather than a gauge-independent scalar.

The extra premise is a U(P1) phase with curvature proportional to
$\omega_s/K$. Equation (P4) is its compatibility condition. The classical
symplectic form alone supplies no such phase, no interference rule and no K.
Prequantization also leaves further state-space and measurement choices open.

### Common scaling, local caps and coupled spheres

**Common rescaling.** If (s,H,K) satisfies the classical and phase conditions,
so does $(\eta s,\eta H,\eta K)$ for every $\eta>0$. Both the Hamiltonian
flow and the dimensionless phase remain unchanged. Thus even phase
consistency fixes a ratio rather than an absolute dimensional constant.

**Local contraction.** With H=0, the geometric action around a latitude
bounding a north-pole cap is

$$A(\theta_0)=2\pi s(1-\cos\theta_0)\longrightarrow0
\quad(\theta_0\downarrow0). \tag{P5}$$

These are trial loops, not nonconstant solutions for H=0. They test local
action resolution: quantization of the total sphere flux allows arbitrarily
small nonzero cap actions. It does not impose a minimum polygonal cell or
invalidate ordinary time subdivision. At fixed K and s>0, (P4) instead
restricts the allowed total sphere area, giving $s\ge K/2$ in that family.

**Two coupled spheres.** Take the product with form
$\omega_{s_1}\oplus\omega_{s_2}$ and any smooth interaction, for example
$H=J n_1\cdot n_2$ with J in energy units. It defines complete classical
dynamics for arbitrary $s_1,s_2>0$, including $s_2/s_1=\sqrt2$.
A common prequantization phase constant would require

$$2s_1/K=m_1,\qquad 2s_2/K=m_2,
\qquad m_1,m_2\in\mathbb Z_{>0}. \tag{P6}$$

Restriction to each sphere with the other held fixed proves these necessary
conditions; product transition functions make them sufficient for this
prequantization construction. Thus $s_2/s_1=m_2/m_1$ must be rational.
Classical coupling admits the irrational example, while a single-K phase
bundle excludes it. The exclusion comes from the added phase structure,
not from a failure of reciprocal Hamiltonian mechanics. Even a permitted
rational ratio leaves infinitely many choices obtained by K replaced by K/n.

## Source boundary for spin patching

F. Bonechi, A. S. Cattaneo and M. Zabzine, *Geometric quantization and
non-perturbative Poisson sigma model*, Advances in Theoretical and Mathematical
Physics **10**, 683--712 (2006),
[arXiv:math/0507223v3](https://arxiv.org/abs/math/0507223v3),
explicitly attributes its integrality condition to requirements on a path
integral. Coverage here: one discovery query and its arXiv abstract; no
full-proof or exact sphere-formula audit. The local potentials, variational
patching and tests (4)--(6) are written out above. The source was not read for the exact sphere formulas; those calculations
are the displayed written derivation, with no independent review or novelty
claim.

## Consequence for STATE

A connected reciprocal network fixes compatible mass ratios; canonical Newton
derivations or mechanical rotation closure equate constituent algebra constants;
a common spin phase imposes an integral ratio. These implications retain their
different premises. On growing interaction graphs, control of calibrated path
lengths or of the resistance times the quadratic defect gives uniform
matching. For drift-first spring polygons the terminal comparison is
reached, including an explicit all-grid time window and a sufficient
short-time bound for independent edge clocks. A positive floor propagates with a uniform positive reference
and a sufficiently small graph error. The common scale freedom, the
classical zero branch and arbitrarily small local cap actions survive.
Identification of a universal
nonzero physical $\hbar$ still needs independent physical preparation,
state/dynamics and calibration laws.
