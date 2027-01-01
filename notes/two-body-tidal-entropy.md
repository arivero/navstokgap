# Tidal entanglement of two Newtonian bodies and a conditional action gap

**6.1 Sol Max, 1 January 2027.** Two freely falling bodies start at
rest in independent clouds of fixed width. The force between them can
go uniformly to zero on every classical path used here and still
produce arbitrarily large entanglement in the wave theory. The
controlling ratio is
$$
          \lambda=\frac{Gm_1m_2\,T\,d^2}{a\,D^3},
$$
where $D$ is the initial distance between the centres, $d$ the fixed
length unit of the clouds, $T$ the flight time and $a$ the trial
reduced action. For large $\lambda$ and large $D/d$ the entropy in
natural units is $3\log\lambda$ plus an explicit constant and $o(1)$.
The constant contains the determinant of the Newtonian tidal tensor.

Here is the implication for action selection. Make two independent
copies of the flight. At the end exchange the second bodies, keeping
the first bodies in place. If sufficiently distant bodies are
independent in **complete state**, this exchange must become
undetectable. For the cold preparations below, uniformity of this
condition over the admitted actions is equivalent to a positive
lower bound on them. Section 4 gives a bound in physical units from
a single tolerance and a specified minimum distance beyond which it
holds.

There is a price for using just the ordinary two-body force. The
[remote recoil argument](recoil-at-a-distance.md) uses a special
binding-dependent interaction and a fixed smooth position test.
Here the state comparison can resolve arbitrarily small differences
of momentum. A test of coarse trajectories misses the effect. Even
the complete-state test admits zero for a smooth fixed spread of
launch velocities in §5. No finite collision, six-body explosion or
additional force enters this paper.

**Source scope.** Entanglement by a gravitational phase and
entanglement of released masses are established subjects
([Bose et al.](https://arxiv.org/abs/1707.06050),
[Marletto and Vedral](https://arxiv.org/abs/1707.06036) and
[Krisnanda et al.](https://arxiv.org/abs/1906.08808), abstracts).
[OpenAI, paper V](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Newtonian-explosions-and-superlinear-escape-in-the-semiclassical-limit-December-29-2026/paper.pdf),
Theorem 12.3 and the remarks on pp. 85–86 (passages), give
divergent particle entropies for six or more bodies with a strictly
positive continuous limiting density under the stated volume
conditions. Their construction uses information carried by complete
orbits. They explicitly leave the need for six open in the broader
entanglement discussion. Our launch has a singular momentum law in
the limit. We do not settle the minimum number for their density
hypothesis. The calculation below is independent of the explosion
papers. It concerns a prescribed instantaneous potential, with no
conclusion about a mediator or literature priority.

## 1. What is exchanged?

Put $k=Gm_1m_2$, $S_0=kT/d$, $h=a/S_0$ and $R=D/d$.
If $a=\hbar$ then $h=\epsilon$ and $h_P=2\pi\hbar$.
Use units $d,T,S_0$, keeping these fixed while $h$ varies. Write $e$
for a unit vector along the line of centres. In coordinates relative
to the two initial centres the exact equation is
$$
 ih\partial_t\psi=H_R\psi,\qquad
 H_R=-\tfrac12 h^2(\alpha_1\Delta_x+\alpha_2\Delta_y)-W_R,
 \qquad W_R=|Re+y-x|^{-1},\qquad
 \alpha_i=\frac{kT^2}{m_i d^3}.                                  \tag{1}
$$
The final time is one. For $0<h\le1$ start with $\psi_0=f(x)g(y)$,
where $f,g$ are normalized smooth functions supported inside the
unit ball of three-space. They may be taken real. For $h=0$ use
independent positions with densities $u=|f|^2$, $v=|g|^2$ and both
momenta zero. This is the classical limit of the product waves.
Use the usual self-adjoint operator on $H^2$ by relative-coordinate
Hardy and Kato–Rellich. At the large $R$ in the classical argument
all the indicated trajectories exist for the full flight.

For a final two-body state $\rho$ write $\sigma=\rho\otimes\rho$ and
let $S$ exchange only the two $y$ factors. Define the distinguishability
$$
          d_{\rm ex}=\tfrac12\|\sigma-S\sigma S^*\|_1 .             \tag{2}
$$
Classically use total variation distance with the same range $[0,1]$.
This tests whether the assignment to partners matters. Independent
bodies give zero for either definition. This is a premise about what
states and comparisons the theory admits. No mechanical implementation
of an exchange operation is required to define the distance.

For pure states with reduced density $\rho_1$, write
$\mathcal P=\operatorname{Tr}\rho_1^2$. Direct integration, or a
Schmidt expansion of the two copies, gives
$$
 \langle\psi\otimes\psi,S(\psi\otimes\psi)\rangle=\mathcal P,
 \qquad d_{\rm ex}=\sqrt{1-\mathcal P^2}.                        \tag{3}
$$
The second equality follows by diagonalizing the difference of the
two rank-one states on their span. In particular all one-body phases
and unitaries can be removed in the purity calculation.

**Theorem 1 (uniform separation).** For a nonempty
$\mathcal A\subset[0,1]$ and the preparations above,
$$
 \lim_{R\to\infty}\sup_{h\in\mathcal A} d_{\rm ex}(R,h)=0
                   \quad\Longleftrightarrow\quad
                    \inf\mathcal A>0.                            \tag{4}
$$
For each sufficiently large fixed $R$, $d_{\rm ex}(R,0)=1$ and
$d_{\rm ex}(R,h)\to1$ as $h\downarrow0$. For fixed positive actions
bounded away from zero the waves approach independent free motion.
The dependence on distance between these regimes is given next.

## 2. The exact force on regular trajectories

Put $D_e=3ee^{\mathsf T}-I$. Its eigenvalues are $2,-1,-1$.
Write $X=(x,y)$, $A=\operatorname{diag}(\alpha_1 I,\alpha_2 I)$.
For large $R$ the flow from zero momentum has a smooth action
function $S_R(t,X)$ on a fixed box containing the moving support. It satisfies
$$
 \partial_t S_R=W_R-\tfrac12\nabla S_R\cdot A\nabla S_R,\qquad
 S_R(0,X)=0.
$$
Here and below boxes can be enlarged by a fixed margin before
increasing $R$. On each such box derivatives of $W_R$ of order
$j$ are $O_j(R^{-1-j})$. The characteristic equations are
$\dot X=A p$, $\dot p=\nabla W_R$. They move a starting point by
$O(R^{-2})$ and the derivative of the final position in the starting
point is $I+O(R^{-3})$. These estimates follow by integrating the
equations and their first variations up to time one. Differentiating
again gives bounded higher derivatives by induction, with each
positive-order derivative of the momentum $O(R^{-3})$. The
near-identity map on the larger convex box has a smooth inverse on
the smaller one, by contraction. Thus there is no caustic. Integrate
the Lagrangian along the characteristics to get $S_R$ with
$\nabla S_R=p$. In every fixed smooth norm on the box,
$$
 S_R(1,X)=W_R(X)+O(R^{-4}),\qquad
 M_R(X):=R^3\partial_x\partial_y S_R(1,X)=-D_e+O(R^{-1}).       \tag{5}
$$
The first error follows by integrating the quadratic term in the
action equation. The second follows by expanding the potential.
In particular $y\mapsto \partial_x S_R(1,x,y)$ is injective for
fixed $x$ on the box. Multiply its differences by $R^3$ and compare
to the invertible linear map $-D_e$ along the segment.

**Classical exchange.** The final positions have a smooth density.
In the original pairing $p_x=\partial_x S_R(1,x,y)$ with probability
one. After exchange, $y$ comes independently from the other flight.
For each $(x,p_x)$ at most one such $y$ satisfies the relation, a
null event. This proves mutual singularity and the classical
assertion in Theorem 1. The mismatch in momentum is only $O(R^{-3})$.
A uniformly Lipschitz comparison of the two phase records loses it.
Indeed couple the original sample with the exchanged sample by
permuting the two independent initial $y$ labels before running the
second experiment. The uncoupled records then coincide after exchange.
The force itself gives at most $O(R^{-2})$ changes in each flight,
and the common constant acceleration cancels, leaving $O(R^{-3})$.

**Uniform wave approximation.** For any integer $J\ge0$ at the final
time write
$$
 \psi=e^{i S_R/h}a_{R,h}+r_J,\qquad
 a_{R,h}=\sum_{j=0}^J h^j a_j(1,X),\qquad \|r_J\|\le C_J h^{J+1}.
                                                                  \tag{6}
$$
The amplitudes are smooth and supported in a fixed box with uniform
bounds in each fixed smooth norm. To verify (6) use the transport
operator
$$
 L=\partial_t+(A\nabla S_R)\cdot\nabla+
                      \tfrac12\operatorname{div}(A\nabla S_R).
$$
Solve $L a_0=0$ from $fg$ and $L a_j=(i/2)\operatorname{div}(A\nabla
a_{j-1})$ from zero for $j>0$. The support follows the regular flow,
and $a_0(1)=fg+O(R^{-2})$ in each fixed smooth norm. Extend the
amplitudes by zero. The residual is $h^{J+2}$ times a uniformly
smooth compact amplitude times the phase. Unitarity and Duhamel
prove (6) for the actual Coulomb Hamiltonian.

We record a moment estimate for the entropy below. The same residual
has graph norm $O(h^{J+2})$ for $H_R$, and its first position
moment in norm has that bound. This uses only its support away from
the pole and scaled differentiation. Hence
$$
 \|H_R r_J\|=O(h^{J+1}),\qquad
 \|h\nabla r_J\|+\||X|r_J\|=O(h^J).                             \tag{7}
$$
The kinetic estimate follows from $H_R\ge c(-h^2\Delta)-C/h^2$
by Hardy, uniformly under translation of the pole. For the position
estimate propagate each residual by the exact group. The same energy
bound controls its scaled derivative throughout the interval, and
the position norm increases by at most the integral of the velocity
norm, by the current identity with truncated weights. Integrate the
Duhamel formula including its $1/h$ factor.

For $h\ge h_*>0$ compare instead with free evolution. The freely
evolved product has uniformly bounded Schwartz seminorms for
$0\le t\le1$. On $|y-x|\le R/2$ the potential is bounded by $2/R$.
On the tail within one unit of the pole use local square
integrability of $1/r$ in three relative dimensions and rapid decay,
integrating also in the centre coordinate. On the remaining tail the
potential is bounded by one. Thus the product error in norm is
$O(1/(hR))$ by Duhamel. This proves the positive-gap direction of
(4).

## 3. The distribution of entanglement

In the rest of the wave calculation take $h>0$ and write
$\lambda=1/(hR^3)$. Let $\widehat v(\xi)=\int e^{-i\xi\cdot y}v(y)\,dy$
and $\mathcal H(u)=-\int u\log u$, in the dimensionless coordinates
of (1). All entropies use natural logarithms.

**Theorem 2.** As $R\to\infty$ and $h\to0$, if
$\lambda\to\lambda_0<\infty$ then
$$
 \mathcal P\ \longrightarrow\
 \iint u(x)u(x')|\widehat v(\lambda_0 D_e(x-x'))|^2\,dx\,dx'.  \tag{8}
$$
This is one at zero and strictly less than one for each positive
$\lambda_0$. If $\lambda\to\infty$, then
$$
 \begin{aligned}
 \mathcal P&\sim \frac{(2\pi)^3}{2\lambda^3}
                       \int u^2\,\int v^2,\\
 -\operatorname{Tr}\rho_1\log\rho_1
    &=3\log\lambda+\mathcal H(u)+\mathcal H(v)
                            +\log 2-3\log(2\pi)+o(1).
 \end{aligned}                                                    \tag{9}
$$
There is no upper restriction on how fast $\lambda$ grows. Replacing
the potential by its quadratic Taylor polynomial in the wave phase
alone would require extra control when $\lambda/R$ is large.

**Finite ratio.** Subtract the single-body phases by using
$$
 \Phi_R(x,y)=R^3[S_R(x,y)-S_R(x,0)-S_R(0,y)+S_R(0,0)]
$$
at time one. Integrating (5) twice gives
$\Phi_R=-x\cdot D_e y+O(R^{-1})$ in each fixed smooth norm.
By (6) the wave after local unitaries converges in norm to
$f(x)g(y)\exp(-i\lambda_0 x\cdot D_e y)$. Taking the partial
trace gives (8). Equality in $|\widehat v(\xi)|\le1$ requires
constant phase on the positive set of $v$, which contains a ball.
Thus equality requires $\xi=0$.

**All fixed trace powers.** For any integer $m\ge2$,
$$
 \begin{aligned}
 \lambda^{3(m-1)}\operatorname{Tr}\rho_1^m
   &=(2\pi)^{3(m-1)}
     \int\frac{|a_0(1,x,y)|^{2m}}{|\det M_R(x,y)|^{m-1}}\,dx\,dy\\
   &\quad +O_m(\lambda^{-1}+h),\qquad \lambda\ge1.
 \end{aligned}                                                    \tag{10}
$$
Take $J\ge3(m-1)$ in (6). The error in the trace power from
dropping $r_J$ is $O_m(h^{J+1})$ by trace-norm contraction under
partial trace and telescoping. This suffices even after multiplication
by $\lambda^{3(m-1)}$ since $\lambda\le1/h$.

Write out the trace integral. The amplitude is the product over
$j=1,\ldots,m$ of
$a_{R,h}(x_j,y_j)\overline{a_{R,h}(x_{j+1},y_j)}$, with
$x_{m+1}=x_1$. The phase divided by $\lambda$ is
$$
         \sum_{j=1}^m
              [\Phi_R(x_j,y_j)-\Phi_R(x_{j+1},y_j)].
$$
Subtract the telescoping sum obtained with every $y_j$ replaced by
$y_m$. Use coordinates $x_m,y_m$ and, for $j<m$,
$u_j=x_j-x_{j+1}$, $v_j=y_j-y_m$, with unit absolute Jacobian.
The phase divided by $\lambda$ becomes $\sum_{j<m} u_j\cdot z_j$,
where
$$
 z_j=\int_0^1\left[
   \nabla_x\Phi_R(x_{j+1}+s u_j,y_m+v_j)
  -\nabla_x\Phi_R(x_{j+1}+s u_j,y_m)\right]ds .
$$
For fixed $x$ variables and $y_m$, each derivative in $v_j$ is
$-D_e+O(R^{-1})$. On the convex boxes of support the change from
$v_j$ to $z_j$ is injective with uniformly smooth inverse, by the
same segment argument as in (5). Allow a fixed margin about the
supports to extend the transformed amplitude by zero. The only
stationary point in the difference variables has all $u_j=z_j=0$.
There the inverse Jacobian is $|\det M_R(x_m,y_m)|^{-(m-1)}$.

For a compact smooth amplitude $b$ in $u,z$ of dimension $l$ each,
Fourier inversion gives
$$
 \int e^{i\lambda u\cdot z} b(u,z)\,du\,dz
     =(2\pi/\lambda)^l [b(0,0)+O(\lambda^{-1})].
$$
Indeed transform in $z$, set $\xi=-\lambda u$ and replace
$\widehat b(-\xi/\lambda,\xi)$ by $\widehat b(0,\xi)$ using one
derivative and uniform rapid decay. Here $l=3(m-1)$ and the required
seminorms are uniform. Replacing the leading diagonal amplitude by
$|a_0|^{2m}$ costs $O_m(h)$ after scaling. This proves (10).

For $m=2$, (10) gives purity tending to zero even at each fixed
sufficiently large $R$ as $h\to0$. Together with §2 and (3), this
finishes Theorem 1. In the joint limit use
$|\det D_e|=2$ and $a_0\to fg$ to obtain the first formula in (9).

**The small eigenvalues.** Let $p_i$ be the nonzero eigenvalues of
$\rho_1$ with multiplicities and give $Z=\lambda^3p_i$ probability
$p_i$. By (10) its moments converge to those of
$$
       Z_\infty=\frac{(2\pi)^3}{2}\,u(X)v(Y),\qquad
                   X\sim u,\quad Y\sim v\quad\text{independent}.
$$
The limit has bounded support. Tightness follows from the first moment,
and higher moments give uniform integrability of each lower power,
so moment determinacy gives weak convergence. The positive part of
$\log Z$ is uniformly integrable. The negative part needs a separate
estimate.

After removal of the local phases as above write $\widetilde\rho_1$
for the resulting first marginal. Extend the single-body phases
smoothly with fixed cutoffs outside the support box.
For $\lambda\ge1$ put
$L_\lambda=-\lambda^{-2}\Delta_x+|x|^2$. Then
$$
            \operatorname{Tr} L_\lambda\widetilde\rho_1\le C .
$$
For the main term in (6), differentiation of the remaining phase
costs $O(\lambda)$ on a fixed support. For the residual, (7) with
$J\ge2$ bounds the unscaled derivative by $O(h^{J-1})$ and the
cost of differentiating the local unitaries by $O(h^J)$.
The oscillator partition function is
$[2\sinh(\beta/\lambda)]^{-3}\le(\lambda/(2\beta))^3$.

Let $s$ be the total weight of $Z<\delta<1$. Apply the Gibbs entropy
inequality to the normalized spectral part of $\widetilde\rho_1$
on this set, of energy at most $C/s$. For $s>0$ this gives
$$
 \sum_{Z<\delta} p_i\log\frac1{\lambda^3p_i}
       \le \beta C+s\log\frac{1}{(2\beta)^3s}.
$$
Take $\beta=s$. The limiting upper weight goes to zero with $\delta$
because $Z_\infty>0$ almost surely. This proves the required log
integrability. Now the entropy is $3\log\lambda-\mathbb E\log Z$.
Evaluation of the limiting expectation proves (9).

## 4. A lower bound with all constants

A common tolerance is enough. Suppose for this release the purity
is at least $1/2$ at **every** $R\ge R_0$ for every admitted positive
trial. Independent free motion has purity one. The classical analogue
of the tolerance, $d_{\rm ex}\le\sqrt3/2$, fails by §2.

Define
$$
 \begin{aligned}
 \lambda_*&=[4(2\pi)^3\|u\|_\infty\|v\|_\infty]^{1/3},\\
 C_*&=128\lambda_*+
  \sum_{i=1}^2\alpha_i\left(
  \frac{\|\Delta f_i\|_2}{2\lambda_*}
       +2\|\nabla f_i\|_2+\frac{8\lambda_*}{3}\right),
               \qquad (f_1,f_2)=(f,g),\\
 R_*&=\max(4,R_0,16 C_*).
 \end{aligned}
$$
Then the admitted reduced actions obey
$$
                 a>\frac{kT}{d\,\lambda_* R_*^3}.                \tag{11}
$$
This bound needs no unspecified large-distance constant from (6).

**Proof.** Choose $R$ so $h=1/(\lambda_*R^3)$.
For $\psi_{\rm fr}(t)=e^{itW_R/h}fg$, Duhamel applied to the
discarded kinetic operator bounds the norm error at time one by
$$
 \sum_{i=1}^2\alpha_i\left(
 \tfrac h2\|\Delta f_i\|_2+
 \frac{\|\nabla f_i\|_2}{2(R-2)^2}
     +\frac{1}{6h(R-2)^4}\right).
$$
Indeed on the support $\Delta_i W_R=0$,
$|\nabla_i W_R|\le(R-2)^{-2}$, and the terms linear and quadratic
in $t$ integrate to $1/2$ and $1/3$. The expansion through degree
two in $y-x$ has error at most $8/(R-2)^4$ by the third directional
derivative bound $6/r^4$ for a unit direction. The constant, linear
and single-body quadratic pieces are local phases. Thus for $R\ge4$
the norm error relative to a wave with just the mixed phase
$-\lambda_*x\cdot D_e y$, up to local phases, is at most $C_*/R$.

The purity of the mixed-phase wave is bounded using (8) and Plancherel by
$$
       \frac{\|u\|_\infty}{2\lambda_*^3}\int |\widehat v|^2
       \le \frac{(2\pi)^3\|u\|_\infty\|v\|_\infty}{2\lambda_*^3}
       =\frac18 .
$$
By (3) the error in purity is at most four times the norm error.
If (11) fails, the chosen $R$ is at least $R_*$, giving purity
at most $1/8+1/4<1/2$, a contradiction.

## 5. Which part of the premise does the work?

**Loss of coherence alone.** Change the input to independent mixed
states with the *same* limiting phase law as in §1. For example mix
packets of width $\sqrt h$ with centres drawn from $u,v$ and zero
mean momentum, as in the
[incoherent swarm in §3c](zero-branch-reachability.md)
construction. At every sufficiently large fixed $R$ one still has
$d_{\rm ex}\to1$. The purity identity (3) is no longer applicable.

Indeed at fixed $R$ the limiting support follows regular orbits
through time one. The final Husimi laws converge weakly to the
classical graph law in §2. For the indicated mixture this follows
by propagating each packet on its regular arc, then integrating.
More generally it holds for any normalized incoming Husimi laws
converging weakly to the specified cold probability. Localize with
a smooth compact phase cutoff equal to one near that compact support
and confined to regular arcs. Its Weyl quantization differs in norm
by $O(h)$ from the coherent-state quantization by Gaussian smoothing.
The discarded squared norm in a purification tends to zero by the
same comparison for the square of the cutoff. Apply the compact-tube
transport argument of [the recoil note, §2](recoil-at-a-distance.md)
to the localized state. Taking products of two independent copies
and permuting their factors commutes with the product Husimi
measurement. The resulting two classical limits are mutually
singular. Their total variation distance is one, and is bounded by
the lower limit of the measured distances by testing bounded
continuous functions. Trace distance bounds every measured distance
from above. This proves the claim without any inference about
entanglement of the mixed states.

**A fixed spread of momenta.** Choose independent
smooth compact probability densities $w_1(x,p_x)$ and $w_2(y,p_y)$
on full phase space. For positive $h$ mix independent normalized
Gaussian packets of spatial scale $\sqrt h$ with these centre laws.
For zero action take the laws themselves. Then for all $0\le h\le1$,
$$
                       d_{\rm ex}(R,h)=O(R^{-3}).               \tag{12}
$$
In particular smooth momentum spreads can be arbitrarily narrow
provided they stay fixed as the action goes to zero. The constants
in (12) can depend on their derivatives.

To verify this let $F_{\rm lin}$ denote the time-one phase map
under the constant force at the initial centres, and $F_R$ the
interacting map on a neighbourhood of the compact launch set.
The constant force translates the free flights independently.
Throughout a fixed box containing these flights both the difference
of the forces and its derivative are $O(R^{-3})$. Consequently
$F_{\rm lin}^{-1} F_R$ is $O(R^{-3})$ close to the identity in
$C^1$ on the launch set. Changing variables in $w_1w_2$ shows that
its pushforward under this map differs in $L^1$ by $O(R^{-3})$,
proving the classical comparison with a product. One may extend the
force smoothly outside a larger fixed tube for this calculation.

For the quantum comparison propagate each wave with the potential
linearized along its true centre trajectory. The exact solution for
this affine potential is, up to phase, the free Gaussian shape
translated and modulated to the true final centre. The norm error
for the original wave is $O(R^{-3})$ uniformly in $h$. In fact,
on distances at most $R/8$ from the trajectory the Taylor remainder
is bounded by $C R^{-3}$ times squared distance, hence its norm
on the Gaussian is $O(hR^{-3})$. Cut off the comparison solution
smoothly between distances $R/16$ and $R/8$. The omitted tail and
all cutoff commutators are bounded by arbitrary powers of $h/R^2$
by Gaussian decay, including the moving-centre term. The retained
support stays off the pole. Duhamel divides the residual by $h$.
All bounds are uniform on the compact launch set.

The free shape is independent of the centre. Thus the mixture of
comparison projectors is the constant-force evolution of the Gaussian
mixture with label law $(F_{\rm lin}^{-1}F_R)_*(w_1 w_2)$. The trace-norm
error from changing these labels back is bounded by the preceding
$L^1$ error, independently of the size of the packets. Adding the
integrated projector error proves closeness to a product, hence
(12) by the triangle inequality on two copies.

**Interpretation.** Complete-state independence is a way of saying
that two systems prepared independently may be reassigned to fresh
partners after a distant flight, with no detectable change in *any*
subsequent use. This premise is independent of a numerical action
budget. It is substantially stronger than small trajectory changes
or weak convergence to independent laws. The classical cold graph
and the spread example test that difference on the same force.
Neither a trace distance for fixed positive action nor the choice
of a coherent preparation by itself entails the uniform premise.
Nothing here gives a practical comparison at arbitrary resolution.

## Consequence for STATE

The action question is **narrowed** on ordinary regular inverse-square
flights. The tidal entropy and the finite bound (11) require no
explosion input. The open physical issue is whether independent
preparation requires uniform freedom to exchange distant partners
in complete state, and whether the admissible launches include the
cold family at every trial action. A fixed smooth velocity spread
or only weak independence permits zero. The criterion supplies
neither the common canonical state law nor a calibration of
physical $\hbar$. It does not settle the distant **position** test
for seven ordinary gravitating bodies.
