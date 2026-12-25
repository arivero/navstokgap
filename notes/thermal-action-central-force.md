# A thermal action scale from Newton's central-force limit

**6.1 Sol Max, 2026-11-19.** A central force proportional to radius admits
a test of zero physical action in Newton's own time. Fix a body in a
plane with positive angular momentum. Prepare its radial degree of
freedom in thermal equilibrium and allow changes of the strength of
this one force. If a positive ensemble of Newtonian trajectories obeys
the equilibrium work identity, doubling the orbital frequency costs
exactly $k_B\log 2$ in isothermal entropy loss at *every* temperature.
Nernst's heat theorem requires this loss to tend to zero. For the
inverse-square force, two changes of strength separated by a short
interval force the equilibrium radius law by the acceleration term
in Lemma X. With both circular orbits inside fixed reflecting walls,
the entropy loss tends to the logarithm of their radial frequency
ratio in units of $k_B$. Both exclusions include singular ensembles
and survive arbitrary time subdivision.

The two-temperature work observable below defines a positive thermal
action from the body's equation of state, given the usual high-temperature
correspondence and harmonic virial relation. In the regular planar
Schrödinger family it determines the reduced action $a$ uniquely,
including a lower bound from two finite temperatures. Within the rotating
oscillator families compared here, the heat theorem holds precisely on
the positive-action branch. Its application to this sector is an extra
thermodynamic assumption. The value
across different bodies, and an identification with quantum phase in
other theories, remain open. A coupled pair with unequal actions obeys
the cyclic work identity under a specified exchange interaction.
Reciprocal Newton forces impose a stronger constraint on that pair.
The four-dimensional Maxwell trace supplies a gapless control for
the thermal comparison.

## From the finite force to a thermodynamic question

In 1687 Newton specified a regular force in Lemma X. In 1713 he specified
a finite force, allowed it to vary, and added Corollary 4 relating it to
initial displacement divided by time squared. Proposition VI applies the
construction to orbits. Proposition X finds the force toward the centre
of an ellipse proportional to distance, with equal periods for all its
ellipses at a common strength. These are edition passages. The thermal
condition in this note is modern. [Lemma X in 1687 and 1713](newton-insertion-action.md#lemma-x-and-the-measurement-of-initial-force)
and [Newton, 1713, Book I, Proposition X and its corollaries](https://www.newtonproject.ox.ac.uk/view/texts/diplomatic/NATP00082).

Write the acceleration as $-\omega^2 {\bf q}$. At a point ${\bf q}_0\ne0$
the departure from its inertial tangent, divided by $t^2/2$, tends
to $-\omega^2{\bf q}_0$. This fixes the frequency in mechanical time.
The independently fixed sector is $J=q_xp_y-q_yp_x>0$, with mass
$m>0$. A radial thermal contact can exchange energy while preserving
$J$. Write $\theta=k_BT>0$ for temperature in energy units. At
each fixed strength the initial law is stationary. During a prescribed
strength change the body is isolated. For a Newtonian path the full source
work on it is the change in

$$
 H_\omega=K+V=\frac{|{\bf p}|^2}{2m}
                 +\frac{m\omega^2|{\bf q}|^2}{2}.
$$

The comparison uses a constraint on source work and a low-temperature
condition on equilibrium entropy.

1. For an initial equilibrium and each smooth positive strength
   protocol from $\omega$ to $\omega_f$, inclusive work satisfies
   $\langle e^{-W/\theta}\rangle=\exp[-(F(\theta,\omega_f)- F(\theta,\omega))/\theta]$, with finite Helmholtz free energies.
   The right side is common to all routes between the two strengths.
   This is Jarzynski's identity for an initially thermal, subsequently
   isolated drive. It is used here as a constraint on *any* candidate
   law. Its usual forward derivation starts with a Gibbs state. The
   corresponding quantum work is the difference of the two endpoint
   energy readings. [Jarzynski, equations (2) and (8)](https://arxiv.org/pdf/cond-mat/9610209)
   and [Deffner and Lutz, equations (1)–(3)](https://arxiv.org/pdf/0711.3914) (passages).
2. At fixed $J$ assume differentiable equilibrium thermodynamics,
   $S=-k_B\partial_\theta F$, and the Nernst heat theorem for the two
   strengths. In symbols $S(\theta,\omega)-S(\theta,2\omega)\to0$
   as $\theta\downarrow0$. It concerns entropy differences within the same
   equilibrium sector. Given condition 1, the Newtonian branch has
   entropy loss $k_B\log 2$ for every $\theta$. In the regular canonical
   branch, differentiation of (6) gives, with $z=2a\omega/\theta$,

   $$
   \frac{S(\theta,\omega)-S(\theta,2\omega)}{k_B}
     =\partial_\theta G_a
     =\log(1+e^{-z})+\frac{z}{1+e^z}
     \le (1+z)e^{-z}.
   $$

   Thus condition 2 holds for every fixed $a=J/k>0$ and fails on the
   zero-action branch. This proves the equivalence directly for entropy.
   The finite difference (4) has the same limits. Establishing Nernst
   independently for a constrained rotating body would require another
   physical argument. The converse below explains why changing the
   stationary Newtonian ensemble cannot repair its entropy loss.
   Independent copies give the same test per copy by entropy additivity.
   [Nernst, Nobel lecture,
   pp. 358–359](https://www.nobelprize.org/uploads/2017/03/nernst-lecture2.pdf)
   and [Masanes and Oppenheim, opening discussion of the heat theorem
   and its degeneracy condition](https://arxiv.org/pdf/1412.3828) (passages).

### Historical antecedents

Maxwell's 18 February 1875 lecture identifies the observed specific
heats of gases as a difficulty for the available molecular degrees
of freedom. Weber reports the strong temperature dependence of
diamond's specific heat in his 1874 monograph and refers there to
his own measurements published in 1872. Kelvin calls the
Maxwell–Boltzmann partition of energy his second cloud in the
lecture of 27 April 1900, printed in 1901.
[Maxwell, collected edition vol. II, p. 433](https://upload.wikimedia.org/wikipedia/commons/1/16/The_Scientific_Papers_of_James_Clerk_Maxwell%2C_Cambridge_University_Press%2C_1890%2C_vol._2.pdf),
[Weber, pp. 26 and 32–33](https://www.e-rara.ch/zut/content/titleinfo/29188787)
and [Kelvin, §1](https://gilles.montambaux.com/files/histoire-physique/Kelvin-1900-Nineteenth%20century%20clouds.pdf)
(primary passages).

Planck's December 1900 resonator count uses energy elements $h_P f$,
where $f$ is frequency in cycles per unit time. Einstein in 1905
uses the dependence of entropy on volume in the dilute Wien regime
to infer the thermodynamic behavior of independent light quanta.
Planck's 1906 first edition then takes equal annular areas in the
canonical resonator plane, fixing their area to $h_P$ so the energy
element is again $h_P f$. The area is an input to the count.
[Planck, December 1900, printed pp. 239–240](https://www.ub.edu/hcub/hfq/sites/default/files/planck-energieverteilung.pdf)
and [the held 1901 German version](../docs/classics/Planck_Energieverteilung_1901_de_wikisource.md),
[Einstein, 1905, §§4 and 6, printed pp. 139–144](https://annus-mirabilis.com/papers/pdfs/ap-17-132.pdf)
and [Planck, 1906, §§149–150, printed pp. 153–156](https://archive.org/details/uberdietheoewarm00planrich)
(primary passages).

Nernst's 1906 Eq. (8) proposes vanishing temperature derivatives
of the free-energy and heat differences for reactions of pure
condensed bodies at zero temperature. Einstein's 1907 paper uses
quantum oscillator energy in the specific heat of solids and uses
Weber's diamond data. Nernst's Nobel lecture later discusses the
Einstein and Debye explanations.
The rotating-sector extension in condition 2 is a separate
physical premise.
[Nernst, 1906, Eq. (8)](https://academicweb.nd.edu/~powers/ame.20231/nernst1906.pdf#page=5)
(original passage),
[Einstein, 1907, pp. 188–190](https://archive.org/details/sim_annalen-der-physik_1907_22_1)
(original passage), and
[Nernst, Nobel lecture, pp. 358–360](https://www.nobelprize.org/uploads/2017/03/nernst-lecture2.pdf#page=6)
(passages on the heat theorem and specific heat).

Tetrode used mercury vapour pressure and thermal data to test the
phase-cell scale in 1912 and revised that calculation in his
correction. Sackur used the action constant to predict the chemical
constant and compare the resulting mercury vapour pressure to data
in the paper received in October 1912 and printed in the 1913
journal volume. The direction of the comparison differs between
those two passages.
[Tetrode, 1912, original article](https://archive.org/details/sim_annalen-der-physik_1912_38_7)
and [correction, pp. 255–256](https://archive.org/details/sim_annalen-der-physik_1912_39_11),
and [Sackur, 1913, §3 and receipt line on p. 86](https://archive.org/details/sim_annalen-der-physik_1913_40_1)
(primary passages).

## What a quarter-period change forces on every Newtonian law

**Theorem.** At fixed $\theta,\omega,J>0$, condition 1 forces the
Newtonian energy to have law $E_0+X$, with $E_0=\omega J$ and $X$
exponential of mean $\theta$. For every $c>1$ it forces

$$
 F(\theta,c\omega)-F(\theta,\omega)=(c-1)E_0+\theta\log c.       \tag{1}
$$

No density relative to phase volume is required. A hidden label may
affect the initial law arbitrarily if the projected motion and work
still have the specified mechanical values.

**Proof.** On a stationary orbit put $E=K+V$ and $D=V-K$.
The pair $(D,\omega{\bf q}\cdot{\bf p})$ rotates at $2\omega$
and has squared radius $E^2-E_0^2$. This follows from the harmonic
equations and the planar Gram determinant $J^2$. Stationarity gives
$\mathbb E[D\mid E]=0$ and
$\mathbb E[D^2\mid E]=(E^2-E_0^2)/2$, including the circle.
The orbit's orientation need never be specified.

Between the initial and final strengths, use frequency
$\omega_p=\sqrt c\,\omega e^{s/2}$ for its quarter-period
$\pi/(2\omega_p)$. Its exact map is
$({\bf q},{\bf p})\mapsto({\bf p}/(m\omega_p),-m\omega_p{\bf q})$.
The final energy at frequency $c\omega$ is

$$
 E_f=c(e^s V+e^{-s}K)=c(E\cosh s+D\sinh s).                    \tag{2}
$$

These switches are legitimate limits of the smooth finite forces in
condition 1. For $|s|<\log c$ one has $E_f\ge ce^{-|s|}E>E$.
Smoothing each switch over a shrinking time changes the linear
fundamental matrix continuously, so the same strict quadratic-form
bound, with a smaller margin, holds for sufficiently narrow ramps.
Dominated convergence applies to $e^{-(E_f-E)/\theta}$, bounded by
one. Inserting times into a fixed smooth motion composes its exact maps.
Convergent Newton polygons give the same fundamental matrix at fixed
duration. [Finite-force polygon limit](balaban-ode-lesson.md).

Condition 1 makes this work average independent of $s$.
Differentiate twice at $s=0$. On any smaller neighborhood of zero
the integrands and both derivatives are bounded by a polynomial in $E$
times a decreasing exponential, even for an initial law with heavy
tails. With $t=(c-1)/\theta>0$ and $L(t)=\mathbb E[e^{-tE}]$,
the conditional moments above give

$$
 L''(t)+\frac{2}{t+1/\theta}L'(t)-E_0^2 L(t)=0.                 \tag{3}
$$

Indeed the averaged second derivative has the two factors
$-cE/\theta$ and $c^2(E^2-E_0^2)/(2\theta^2)$.
Set $u=t+1/\theta$. Then $(uL)''=E_0^2(uL)$. The bound
$0<L(t)\le e^{-tE_0}$ removes the growing solution since $J>0$.
Normalization at zero gives

$$
 L(t)=\frac{e^{-tE_0}}{1+\theta t}.
$$

Uniqueness of the Laplace transform gives the stated law. At $s=0$
we have $W=(c-1)E$, and the work identity gives (1).
Differentiating (1) in temperature gives
$(S(\theta,\omega)-S(\theta,c\omega))/k_B=\log c$. Taking $c=2$
contradicts condition 2. The familiar classical oscillator entropy
already has this dependence. The converse above is what prevents a
different positive distribution of Newtonian moving orbits from repairing
it while keeping the source work. [Boyer, oscillator thermodynamics,
§§III and VI](https://arxiv.org/pdf/physics/0210128) (passages).

## An action scale from two finite work averages

Set $G(\theta,\omega)=F(\theta,2\omega)-F(\theta,\omega)$.
Compare the same compression at two positive temperatures using

$$
 B(\theta,\omega)=
 \frac{G(\theta,\omega)-G(\theta/2,\omega)}{\theta/2}.
                                                                    \tag{4}
$$

This is the average of the isothermal entropy loss in units of $k_B$
over the interval $[\theta/2,\theta]$ (or its value at an intermediate
temperature by the mean value theorem). It uses only two finite work
averages. An additive temperature-independent endpoint energy cancels.
For Newtonian motion (1) gives $B=\log 2$. Nernst gives $B\to0$,
so there is already a strict separation at a *fixed positive*
temperature. Fix this temperature before refining the mechanical time
mesh or comparing trial actions.

To define an action directly from thermodynamics, keep the usual
mechanical source conjugacy $F_\omega=m\omega\langle r^2\rangle=U/\omega$
in equilibrium, with $U=F-\theta F_\theta$. The last mechanical
equality is the harmonic virial law at fixed $J$. Under precisely this
work law oscillator entropy has Wien's scaling form, a function of
$\theta/\omega$ at fixed body and sector. Thus (4) is a continuous
function of $x=\theta/(2\omega)$, which has action units.
[Boyer, equations (1), (8) and (13)](https://arxiv.org/pdf/physics/0210128)
(passages). Assume classical thermal correspondence
$B(x)\to\log 2$ at large $x$. For existence of the scale it suffices
that $B$ exceed $\log(3/2)$ at one finite $x$. Then

$$
 A_*=\inf\{x>0:B(x)\ge\log(3/2)\},\qquad 0<A_*<\infty .          \tag{5}
$$

Indeed there is an entire neighborhood of zero below this threshold,
and the defining set is nonempty. Continuity gives a first crossing
even if the response elsewhere is nonmonotone. The choice $3/2$ is
the midpoint of the two endpoint ratios $e^B=1,2$. Other intermediate
thresholds define other finite positive scales. No action-valued cell
size or absolute entropy enters (4) or (5).

### The reduced action in the regular canonical theory

For a spinless regular planar oscillator with trial reduced action
$a>0$ and $J=ka$, $k$ a positive integer, the exact radial
energies are $E_n=\omega[J+(2n+1)a]$, $n\ge0$, each simple at
fixed $k$. The Helmholtz difference follows from this equally spaced
spectrum. [Mazhar et al., p. 9, Eq. (56)](https://mdpi-res.com/d_attachment/symmetry/symmetry-16-00297/article_deploy/symmetry-16-00297-v2.pdf#page=9)
(passage, $E=\hbar\omega(2n+|m_{\rm ang}|+1)$ with integer angular
index) and [radial period and action](rivero-1998-conjecture-central-forces.md#5-hooke-and-kepler-radial-actions-and-maslov-phases).
Writing $z=2a\omega/\theta=a/x$ gives

$$
 \begin{aligned}
 G_a(\theta,\omega)&=\omega(J+a)+\theta\log(1+e^{-z}),\\
 e^{B_a}&=\frac{(1+e^{-z})^2}{1+e^{-2z}}=1+\operatorname{sech}z .
 \end{aligned}                                                       \tag{6}
$$

Thus any observed $B\le b<\log 2$, $0<b$, implies

$$
 a\ \ge\ \frac{\theta}{2\omega}
       \operatorname{arcosh}\!\left(\frac1{e^b-1}\right)>0.
                                                                    \tag{7}
$$

Equality in the measured response determines one trial action through
(6), subject to $J/a$ integral. In this theory $a=A_*\operatorname{arcosh}2$.
The vanishing-temperature and vanishing-action limits in (6) give
different answers in opposite orders. Each positive $a=J/k$ separately
obeys Nernst. What excludes an entire sequence $a\downarrow0$ for
*one* preparation is the shared finite-temperature value (4).

For example take $\theta=J\omega/\log 2$. At $a=J$ and $a=J/2$,
respectively, $B=\log(25/17)$ and $\log(9/5)$. Both trials use the
same angular momentum, two source strengths, two temperatures and work
rule. Even a single-temperature bounded reading separates them. For
the $s=0,c=2$ quarter-period change, $W=E$ also holds for the two
quantum energy readings. The harmonic evolution interchanges position
and momentum as in (2), giving $U_p^\dagger H_{2\omega}U_p=2H_\omega$.
On the initial thermal state the mean of $e^{-(W-E_0)/\theta}$ is
$1/[2\cosh(a\omega/\theta)]$. The two means are $2/5$ and
$\sqrt2/3$, compared with $1/2$ for the Newtonian work law.
Rounding $W-E_0$ down in bins of width $\theta/256$ and giving the
reading zero at energies above $8\theta$ changes each mean by at most
$e^{1/256}-1+e^{-8}<1/128$. All three intervals are disjoint.

An exactly smooth compression with the same endpoint relation is also
available. Take a smooth scale factor $b(t)$ constant at 1 initially
and $1/\sqrt2$ finally. Use the standard harmonic dilation with
$\Omega^2=\omega^2/b^4-\ddot b/b$. A sufficiently long finite
duration keeps $\Omega^2>0$. The construction acts identically on
both Cartesian coordinates and preserves $J$. The endpoint energies
scale by two. The same profile works for both trial actions. Initial
and final energy readings can lie anywhere in fixed time windows on
the constant plateaus. [Chen et al., Ermakov equation and endpoint
conditions](https://arxiv.org/pdf/0910.0709) (passage, reversed compression).

The dimensional inputs here are $m$, the prepared angular momentum
$J$, the source frequencies and their durations in physical time, and
the thermal energies $\theta,\theta/2$. $k_B$ converts temperature to
energy. One may equivalently fix independent length and time units
$L,\tau$ and set $J=mL^2/\tau,\ \omega=1/\tau$. The finite energy
bins and plateau windows can then be fixed in those same units before
choosing $a$. The response $B$ and its threshold $\log(3/2)$ are
dimensionless. The first-crossing value $A_*$ has units of action.
With the mechanical reference $S_0=J$, the dimensionless trial is
$\epsilon=a/J$. The physical trial $a$ tends to zero with $\epsilon$
at fixed $J$. The time mesh is a separate regulator. In the canonical
identification $a=\hbar$ the ordinary Planck action is $h_P=2\pi a$.

**A bounded radial observable.** Take those same
independent $L,\tau$ and the same thermal preparation at
$\theta=J\omega/\log2$. Stationarity gives
the same radial law at every time in $[\tau,2\tau]$. To compare the
laws by a bounded function, fix $\rho=L/1024$ and set
$f(r)=\min\{64L,\rho\lfloor r/\rho\rfloor\}^2$. The equilibrium
virial relation gives $\langle r^2\rangle=U/(m\omega^2)$. The
two geometric level populations give $U/(J\omega)=8/3,5/2$ at
$a=J,J/2$, respectively. Their energy second moments in units of
$(J\omega)^2$ are $80/9,33/4$.

For each regular oscillator eigenfunction $\psi$, integration by
parts gives
$2\operatorname{Re}\langle K\psi,V\psi\rangle \ge -a^2\omega^2\Vert \psi\Vert ^2$, since $\Delta V=2m\omega^2$ in
the plane and the remaining integral is
$(a^2/m)\int V|\nabla\psi|^2$. Thus
$\langle V^2\rangle\le\langle H_\omega^2\rangle+a^2\omega^2$
also in the thermal mixtures. Both have
$\langle r^4\rangle\le40L^4$ and $\langle r\rangle\lt 2L$. The
loss from rounding and saturation is at most
$2\rho\langle r\rangle+\langle r^4\rangle/(64L)^2\lt L^2/64$.
The intervals for $\langle f\rangle/L^2$ therefore lie within
$[8/3-1/64,8/3]$ and $[5/2-1/64,5/2]$, respectively.
The action changes the thermal populations and their position laws.
The same finite spatial bins and the same time window act on both.

## Why positive angular momentum matters

**A classical exception at zero angular momentum.** In the invariant
diameter of the same central force take the common reference measure
$dq\,dp/(2\pi b_0)+\delta_{(0,0)}$, where $b_0>0$ has action units.
Every change of spring strength preserves area and fixes the origin.
The Gibbs weights on this measure therefore obey the work identity
by change of variables, for the full mechanical work. Its partition
function is $1+\theta/(b_0\omega)$. Its entropy tends to the same
value at both strengths as $\theta\downarrow0$. Its high-temperature
loss tends to $k_B\log2$. It has continuous Newtonian trajectories
and no quantum phase. The extra weight gives a thermal scale $b_0$.
Here (3) admits a constant term in $L$, the mass at the fixed point.
The strictly rotating sector removed exactly that possibility. Also,
an entropy difference is insensitive to temperature-independent shifts
of level energies. An absolute zero-point energy requires further input.
With $y=\theta/(b_0\omega)$ the entropy in units of $k_B$ is
$\log(1+y)+y/(1+y)$, from $F=-\theta\log(1+y)$.
The atom dominates as $\theta\downarrow0$ even though the continuum
contains positive energies arbitrarily close to zero. In the Gibbs
law its continuous energy component is a positive multiple of
$e^{-E/\theta}dE$ for every $E>0$.

## Two short force changes on a Kepler orbit

Take two Kepler strengths $\mu_2>\mu_1>0$. With $v=\dot r$, write
$H_\mu=mv^2/2+U_\mu(r)$, where

$$
 V(r)=-m/r,\qquad U_\mu(r)=\frac{J^2}{2mr^2}+\mu V(r),\qquad
 R_\mu=\frac{J^2}{m^2\mu},\qquad \nu_\mu=\frac{m^3\mu^2}{J^3}.
$$

$R_\mu,\nu_\mu$ are the circular radius and its radial frequency.
The unconfined Kepler canonical partition function diverges at large
radius. Use the same two fixed elastic walls $0<r_-<r_+$ for all
strengths in an open interval containing $\mu_1,\mu_2$, with every
$R_\mu$ strictly inside. The walls perform zero work. The effective
radial force points into the annulus at each wall, so a stationary
Newtonian law spends zero probability at the endpoints, including
turning points with zero speed. Assume finite mean kinetic energy.
[Kepler actions and circular limit](self-sufficiency-contrast.md#passivity-under-cyclic-changes-of-the-attraction)
and [elastic and Dirichlet walls](dirichlet-wall-impulse.md).

**Theorem.** For this source, condition 1 and stationarity determine both
the radial probability $P_\mu$ and the conditional mean square radial speed.

$$
 P_\mu(dr)=\frac{e^{-U_\mu(r)/\theta}}{I_\mu(\theta)}\,dr,\qquad
 \mathbb E_\mu[v^2\mid r]=\theta/m,\qquad
 I_\mu(\theta)=\int_{r_-}^{r_+} e^{-U_\mu(r)/\theta}\,dr .           \tag{8}
$$

Only the scalar source work and the motion enter the proof. In
particular it also applies after marginalizing any hidden state
that leaves this source work and equation of motion intact. The
established work-weighted endpoint formula starts with a Gibbs ensemble.
Here two strength changes and their short-time motion determine the
radius marginal of an initially unspecified stationary law.
[Hummer and Szabo, equation (4)](https://doi.org/10.1073/pnas.071034098)
(passage, forward identity).

**Proof.** Change $\mu$ to $\lambda=\mu+\delta$, let the orbit move
for a time $t$, then change to $\alpha$. Its work is
$\delta V(r_0)+(\alpha-\lambda)V(r_t)$. Comparing this route with
$t=0$ in condition 1 shows that under the tilted initial measure
$h_\delta(r_0)d\rho_\mu$, where $h_\delta=e^{-\delta V/\theta}$
and $\rho_\mu$ is the whole stationary law, $V(r_t)$ and $V(r_0)$
have identical Laplace transforms as $\alpha$ ranges near $\lambda$.
These variables are bounded. Equality on an interval determines their
laws, and $V$ is one-to-one. Thus the *radius marginal* of the tilted
measure is stationary under evolution at $\lambda$.

The switches can be obtained with smooth ramps. The work throughout
is bounded by the total variation of the strength times $\sup|V|$.
For an initial point in the interior the intermediate energy equals
the potential at either wall for at most two values of $\lambda$,
since $V(r_0)\ne V(r_\pm)$. By Fubini, for almost every intermediate
strength these grazing energies have zero initial probability.
For those strengths the limiting position flow is continuous through
transverse wall impacts. Bounded convergence therefore gives the stated
work comparison. Two distinct nonzero shifts from this full-measure
set suffice below.

Let $\Pi(dr)=\mathbb E_\mu[v^2{\bf1} _{\lbrace r\in dr\rbrace }]$, a finite
measure. For a smooth test $f$ supported in the interior, stationarity
of $vf(r)$ at the original strength gives
$\int f'\thinspace d\Pi=m^{-1}\int f U_\mu'\thinspace dP_\mu$.
For the tilted measure differentiate its constant mean of $f(r_t)$
twice at zero, using Newton's short-time acceleration at strength
$\lambda$. This gives

$$
 0=\int h_\delta f''\,d\Pi
    -\frac1m\int h_\delta f'(U_\mu'+\delta V')\,dP_\mu.             \tag{9}
$$

The compact support removes the wall impulse from both identities.
The second derivative along the flow is bounded by a constant times
$1+v_0^2$, since the potentials are bounded on the annulus. Subtract
the original identity tested with $h_\delta f'$. It follows that
$h_\delta V'(\Pi-\theta P_\mu/m)$ has zero distributional derivative
and hence is constant times Lebesgue measure on the connected interior.
Two distinct shifts have a nonconstant ratio of tilts. Both constants
must vanish. Since $V'>0$, $\Pi=\theta P_\mu/m$. The original identity
now reads $P_\mu'=-(U_\mu'/\theta)P_\mu$. Multiplication by
$e^{U_\mu/\theta}$ and normalization give (8).

An immediate strength change then gives
$G_K(\theta)=F(\theta,\mu_2)-F(\theta,\mu_1) =-\theta\log(I_{\mu_2}/I_{\mu_1})$. Near each circle $U_{\mu_i}$ has
a unique nondegenerate minimum $E_{c,i}$ of curvature $m\nu_i^2$,
where $\nu_i=\nu_{\mu_i}$. The leading Laplace formula gives
$I_{\mu_i}\sim e^{-E_{c,i}/\theta}\sqrt{2\pi\theta/m}/\nu_i$.
In consequence,

$$
 G_K(\theta)=E_{c,2}-E_{c,1}+\theta\Lambda+o(\theta),\qquad
 B_K(\theta):=\frac{G_K(\theta)-G_K(\theta/2)}{\theta/2}
       \longrightarrow \Lambda=\log(\nu_2/\nu_1)>0 .              \tag{10}
$$

The ordinary entropy loss has the same limit in units of $k_B$ because
the weighted Laplace asymptotic gives
$\langle U_{\mu_i}-E_{c,i}\rangle/\theta\to1/2$ at both minima.
No wall length or phase-volume normalization enters $\Lambda$.
Condition 2 for these two strengths requires $B_K\to0$. The conflict
comes from the local acceleration in (9) and the source work.
[DLMF §2.3(iii), applied on each side of the minimum](https://dlmf.nist.gov/2.3.iii)
(passage).

### A finite Kepler lower bound

For explicit dimensional choices take the earlier $m,L,\tau$ and
$J=mL^2/\tau$. Use $\mu_1=L^3/\tau^2,\ \mu_2=\sqrt2\,\mu_1$,
$r_-=L/2$ and $r_+=2L$. Then $\nu_1=1/\tau$, $\nu_2=2/\tau$ and
$\Lambda=\log2$. Fix a positive $\theta$ low enough that the Newtonian
value in (10) exceeds $3\Lambda/4$ and the physical preparation obeying
Nernst has $|B_K|<\Lambda/4$. Existence follows from the two limits.
A regular canonical realization at each fixed admissible $a>0$ is
consistent with Nernst. The Dirichlet radial operator on this finite
interval has a simple ground and positive excitation gap in the fixed
angular sector. The selected temperature belongs to the preparation.

Here is a computable lower bound at that fixed $\theta$.
In flat radial measure, at $a=J/k$ the two Dirichlet Hamiltonians
have kinetic part $-a^2\partial_r^2/(2m)$ and potentials
$U_{\mu_i}-a^2/(8mr^2)$. Put
$M=\max_i\sup|U_{\mu_i}'|$ on the annulus,
$\eta=\min\{\Lambda/12,1/2\}$. For the comparison take
$N=\max\{1,\lceil 6M(r_+-r_-)/(\eta\theta)\rceil\}$ and
$d=(r_+-r_-)/N\le\eta\theta/(6M)$.
Every matching canonical trial must satisfy

$$
 a>a_0,\qquad
 a_0=\min\left\{
 r_-\sqrt{\frac{4\eta m\theta}{3}},
 \ \frac{\eta d}{6}\sqrt{\frac{m\theta}{4\pi}}\right\}>0 .         \tag{11}
$$

To see this, denote the canonical partition function by $Z_{a,i}(u)$
at thermal energy $u$. Write $\ell_u=a\sqrt{2\pi/(m\,u)}$ and
$Q=a^2/(8mr_-^2)$. Dirichlet–Neumann bracketing on cells of length
$d$, with the extrema of the potential on each cell, gives

$$
 e^{-Md/u}(1-\ell_u/d)
 \ \le\ \frac{\ell_u Z_{a,i}(u)}{I_{\mu_i}(u)}
 \ \le\ e^{(Md+Q)/u}(1+\ell_u/d).
$$

Indeed the constant-potential cell kinetic sums are bounded below by
$d/\ell_u-1$ for Dirichlet and above by $d/\ell_u+1$ for Neumann,
by the integral bounds for the decreasing Gaussian. If $a\le a_0$,
at both $u=\theta,\theta/2$ the logarithm of the middle ratio is bounded
in magnitude by $(Md+Q)/u+2\ell_u/d\le\eta$.
The two strengths give error at most $2u\eta$ in their free-energy
difference. The two temperatures give error at most $6\eta\le\Lambda/2$
in $B_K$. This is too small to span the stipulated strict separation.
The partition here bounds a trace. Its cell length $d$ can be chosen
once and is independent of the time subdivision in Newton's construction.
[Frank, Laptev and Weidl, Dirichlet–Neumann bracketing](https://doi.org/10.1017/9781009218436.007)
(chapter summary) and [regular planar radial operator](self-sufficiency-contrast.md#passivity-under-cyclic-changes-of-the-attraction).

## Entropy of the three oscillator comparisons

Use the same $J>0$ oscillator as in (1)–(7) and the [radial Jacobi
calculation](newton-neighbouring-motions.md#the-radial-jacobi-field-and-one-exact-elimination).
The oscillator formulas and the confined-Kepler derivation through
(11) received two internal reviews in November. The Kepler work
comparison uses the short-time acceleration of (9) with the two
distinct source tilts and fixed walls. Its leading entropy loss in
(10) is the logarithm of the ratio of the near-circular radial
Jacobi frequencies.
The classical oscillator entropy law is established thermodynamics.
The reviewed contributions here are the converse for arbitrary
stationary oscillator laws, the short-time Kepler converse, and their
compatibility with time subdivision under the stated motion hypotheses.
Literature priority for these converses remains open.
[November review record](../research/note-index.json).

**Neighbouring orbits and their measure.** At fixed $J$ the classical
action-angle coordinates $(I_r,\phi)$ carry $dr\,dp_r=dI_r\,d\phi$,
with $\phi$ of period $2\pi$. The circle is the zero-action endpoint.
At excess at most $e$, the cylindrical phase volume of the radial
states divided by an arbitrary reference cell $2\pi b_{\rm cl}$ is
$e/(\nu b_{\rm cl})$, because $e=\nu I_r$ and $\nu=2\omega$.
The Liouville count halves if the physical frequency doubles with
$J,e$ fixed. With a Gibbs weight it gives

$$
 Z_{\rm cl}(\theta,\omega)
    =e^{-\omega J/\theta}\int_0^\infty e^{-\nu I_r/\theta}
       \frac{dI_r}{b_{\rm cl}}
    =e^{-\omega J/\theta}\frac{\theta}{\nu b_{\rm cl}}.
$$

Consequently $F_{\rm cl}(\theta,2\omega)-F_{\rm cl}(\theta,\omega) =\omega J+\theta\log2$. Differentiation gives one bit in the sense
of an entropy loss $k_B\log2$. The reference cell cancels from this
difference. The converse (1) recovers the same loss from the work
identity without positing Liouville counting for every candidate law.

**Neighbouring discretizations.** Decimation changes the mesh of a
fixed timed orbit and preserves its $I_r$. In the noncaustic
two-endpoint problem one exact insertion has a single deterministic
value. Elimination and reinsertion are inverse on these exact
sampled histories. A probability on the fine histories therefore
pushes forward with the same probability for each corresponding
event. Integrating the midpoint fluctuation with a supplied $a$
gives a measure-dependent determinant factor as computed in the
Jacobi note. The heat-kernel normalization absorbs this factor
under one elimination at fixed total Euclidean length and fixed source.
There is zero change in the normalized trace or its free energy.

**Thermal compression.** At fixed $\ell=a/\theta$, the Euclidean
trace factor of that same radial frequency is
$[2\sinh(\nu\ell/2)]^{-1}$. It counts the regular sharp-$J$ ladder
states with one state per $n\ge0$. For $u=\nu\ell/2$ the change of
physical source at fixed $J,\theta,a$ gives

$$
 \frac{Z_a(\theta,\omega)}{Z_a(\theta,2\omega)}
  =e^{\omega J/\theta}\frac{\sinh(2u)}{\sinh u}
  =e^{\omega J/\theta}\,2\cosh u .
$$

Thus the free-energy increment is
$\omega J+\theta\log(2\cosh u) =\omega(J+a)+\theta\log(1+e^{-2u})$.
At small $u$ the loss tends to $k_B\log2$. At large $u$ the
energy shift tends to $\omega(J+a)$ and its entropy contribution
vanishes with the bound after condition 2. Subtracting the work
increments at $\theta$ and $\theta/2$ cancels that constant and gives
(6). The thermal count assumes the stated Gibbs weights and ladder.
The Jacobi Wronskian test allows arbitrarily small nonzero pairings
at fixed $J$. It leaves the mechanical normalization premise open.

The ladder also occurs for a degenerate pair of cavity oscillators
with equal frequency and opposite helicities. If $n_+-n_-=J/a=k$,
then $a\omega(n_++n_-+1)=\omega[J+(2n_-+1)a]$. This is an
identification of a restricted spectrum. An entire photon gas
under box scaling includes modes of arbitrarily small frequency in
the large-box limit. Its work and entropy are computed below.

## Two interacting oscillators and a common action

**Equilibrium and cyclic work allow unequal positive actions.**
Take two exact rotating oscillators with $J_i=k_i a_i>0$, $k_i$ positive
integers, and $a_1\ne a_2$. Write $H_i=E_{g,i}+\Delta_i N_i$,
where $E_{g,i}=\omega_i(J_i+a_i)$, $\Delta_i=2a_i\omega_i$ and
$N_i$ has eigenvalues $0,1,\ldots$. Choose $\omega_i>0$ so that
$\nu_i=2\omega_i$ are distinct and $\Delta_i$ are distinct.
The isolated energy and common-clock generator are
$H_0=H_1+H_2$ and $K_0=H_1/a_1+H_2/a_2$.

Allow a controlled bounded exchange of one radial excitation.
On the span of $|1,0\rangle,|0,1\rangle$ let $V_s$ be the real rotation
of angle $s$, with first column $(\cos s,\sin s)^{\mathsf T}$, and extend
it by the identity. Define the allowed interaction by
$H_s=V_s H_0 V_s^\dagger$ and $K_s=V_s K_0 V_s^\dagger$.
Both differ from their isolated operators by bounded finite-rank
terms and preserve the two angular sectors. In the two-state block the
off-diagonal energy matrix element is
$(\Delta_1-\Delta_2)\sin s\cos s$. This contact allows joint
controls of energy and the time generator, with the given isolated
clock recovered at $s=0$. At fixed $s$, $[H_s,K_s]=0$, so
$\rho_s=e^{-\beta H_s}/Z_s$ with $\beta=1/\theta$ is stationary.
Both bodies use the same $\theta$. They gain and lose excitations:
under $e^{-itK_s}$ the transfer amplitude between the two bare states
is $\sin s\cos s$ times the difference of the two isolated phases.
The probability is
$\sin^2(2s)\sin^2((\nu_1-\nu_2)t/2)$.

Use the inclusive work observable from two measurements of total
energy. For any driven $s(t)$, let $U$ be its unitary propagator.
For initial energy $E_i$ and final energy $E' _j$ the Gibbs weight
times transition probability is
$Z_{\rm initial}^{-1}e^{-\beta E_i}|\langle j'|U|i\rangle|^2$,
and $W=E' _j-E_i$. Multiplication by $e^{-\beta W}$ cancels the
initial energy in the weight. Summing over $i$ gives one in each
final row by unitarity. Hence

$$
 \mathbb E(e^{-\beta W})=Z_{\rm final}/Z_{\rm initial}.
$$

For example, switch from $0$ to $s=\pi/4$, wait for
$t=\pi/|\nu_1-\nu_2|$, then switch back. The two bare states
exchange with probability one and all other energy readouts are
unchanged. For $d=\Delta_2-\Delta_1$ this cycle has work $d$ and
$-d$ on the two states. Their initial probabilities $p_{10},p_{01}$
satisfy $p_{10}e^{-\beta d}=p_{01}$, giving the cyclic exponential
average one. The mean work is $d(p_{10}-p_{01})>0$. The steps are
limits of smooth switching since the varying part of the generator
is bounded. The exact work identity holds for smooth cycles as well.
The spectrum of $H_s$ is the product spectrum at every $s$, so it
has a simple ground and a vanishing entropy as $\theta\downarrow0$.
This provides a two-body countermodel even with exchange and a
nontrivial cyclic work observable.

**The stronger mechanical contact condition.** Let $r_i$ be the
constituent radial position and $p_i=-ia_i\partial_{r_i}$ in flat
radial measure on an interior common test domain. Suppose the
interacting time evolution is a product-preserving derivation $D$
on an invariant algebra containing these mechanical observables,
with $Dp_i=-\partial_i(U_1+U_2+V)$ for one reciprocal position
potential $V(r_1,r_2)$. Here $U_i$ includes any one-body radial
terms. Preserve the constituent commutators, in particular
$[p_1,p_2]=0$. The product rule gives

$$
 0=D[p_1,p_2]=[-\partial_1 V,p_2]+[p_1,-\partial_2 V]
   =i(a_1-a_2)\partial_1\partial_2 V .
$$

For example, $V=\lambda f_1(r_1)f_2(r_2)$ with smooth bounded
nonconstant $f_i$ and $\lambda\ne0$ tests a nonzero mixed force
derivative on the interior. This reciprocal force premise implies
$a_1=a_2$. A common positive constant realizes those forces by
ordinary commutator evolution with a common Hamiltonian on the
stated core. Common zero also passes the algebraic identity in
classical mechanics. The exchange countermodel permits a different
coupling and requires only a stationary Gibbs state and unitary work
cycles. The [mechanical composition theorem](rotation-composition-universality.md#central-interactions-and-conservation)
gives the broader conditional comparison.

**Where equal-temperature matching enters.** For one body,
$a=J/k\downarrow0$ gives $B_a(\theta,\omega)\to\log2$ at each fixed
$\theta,\omega>0$, even though every fixed $k$ obeys Nernst. The
gapless $J=0$ control above also obeys Nernst. A common temperature
and the work identity do not supply a shared finite-temperature
response. If one physically requires the two bodies to have the
same $B$ at the same $\theta,\theta/2$ and matched $\omega$,
strict monotonicity of (6) in $a$ forces equality. A shared ceiling
$B\le b<\log2$ at those temperatures yields the lower bound (7)
for each matching action. A weak spring at equal frequency supplies a law
that identifies the responses across contacts, under the premises of
[Newton or equal quanta](newton-or-equal-quanta.md#3-the-number-is-common).
An independent reason to impose the reciprocal force premise on every
relevant pair remains open.

### What Kirchhoff and the mixing papers assume

Kirchhoff compares spectral emission and absorption with a common
radiation channel at fixed temperature. The equality of the
emissive-to-absorptive ratio uses the same wavelength and
polarization in both directions and a perfectly absorbing
reference. The proof treats thermal emission and conversion of
absorbed rays to heat. Its analogue here would have to identify
a common mechanical response such as $B$ at matched inputs.
[Kirchhoff, 1860, pp. 1–3 in Guthrie's translation](https://upload.wikimedia.org/wikipedia/commons/5/5a/London%2C_Edinburgh_and_Dublin_Philosophical_Magazine_and_Journal_of_Science_%28IA_londonedinburghd20lond%29.pdf)
(passage), and [the radiation theorem with universality (K)](necessity-unit-and-indeterminacy.md#a-normalized-radiation-action-unit).

Salcedo's §2 assumes a unital associative observable algebra, an
automorphism evolution and mutually commuting constituent sectors
with fixed canonical constants either zero or a common nonzero
value. The commuting variables generate the centre in the stated
canonical product, which is preserved by every automorphism.
This is the premise of the classical backreaction obstruction.
The operator-force example after (3) explicitly treats the two
constants as free parameters and gives the unequal-constant
contradiction used above. The stronger §3 result assumes a Lie
bracket generating all canonical transformations, a product rule
and the same normalized symplectic matrix for the canonical
brackets of the generators. Under those assumptions the commutator
matrix is proportional to that single symplectic matrix.
[Salcedo, arXiv:hep-th/9509089v1, §§2–4](https://arxiv.org/pdf/hep-th/9509089)
(full read).

Caro and Salcedo's Theorem 1 assumes a universal Lie bracket on
the entire tensor position-momentum algebra, with its action on
arbitrary mixed observables against any single-sector Hamiltonian
equal to that sector's Poisson bracket or normalized commutator.
These are their stronger conditions (17)/(19), beyond agreement
on pure-sector observables (18). Theorem 2 uses a positive
Hamiltonian above a nondegenerate ground to infer zero dispersion
from the vanishing ground expectation of the velocity commutator.
Theorem 3 additionally uses quadratic, translation-invariant,
reflection-positive relativistic scalar fields of zero mean, one
with a vanishing equal-time field-velocity commutator.
[Caro and Salcedo, arXiv:quant-ph/9812046v2, §§III–IV and Appendix A](https://arxiv.org/pdf/quant-ph/9812046v2)
(full read).

There is an explicit unequal-positive test in their §IV, equations
(39)–(50). It assumes a particular Langevin prescription with
unequal diagonal noise strengths $D=\operatorname{diag}(a_1,a_2)$.
In momentum space let the drift be $k^2 I+M$ with positive
$M=\left(\begin{smallmatrix}m_1^2&g\cr g&m_2^2\end{smallmatrix}\right)$.
The stationary covariance solves the Lyapunov equation with right
side $2D$. In the eigenspaces of $M$, of eigenvalues $\lambda_\pm$,
its projected entries have denominators
$k^2+(\lambda_i+\lambda_j)/2$. For $g\ne0$ the residue of the
middle pole is $P_+DP_-+P_-DP_+$, where $P_\pm$ are the eigenprojections.
The off-diagonal entry of $D$ in that basis has magnitude
$|a_1-a_2|\thinspace |g|/\sqrt{(m_1^2-m_2^2)^2+4g^2}$, by the rotation that
diagonalizes $M$. Thus the middle residue has eigenvalues of
opposite signs for unequal strengths, including two positive ones.
Its pole is distinct, and reflection positivity requires positive
semidefinite spectral residues. This obstruction uses that specific
covariance and relativistic spectral positivity. The oscillator
contact above uses a different dynamics and a positive trace-class
Gibbs law.

## The four-dimensional trace test

Use a periodic spatial cube of physical side $L=N_s\delta$, with
lattice spacing $\delta$ and continuous time. For $SU(3)$ take the
Kogut–Susskind Hamiltonian $H_{\delta,L}$ on the Gauss-law Hilbert
space of square-integrable link wavefunctions. In the linked
convention it is $(\hbar c/\delta)(g^2K+g^{-2}V)$, where
$K=-\tfrac12\sum_\ell\Delta_\ell$ and $V$ is the dimensionless
magnetic plaquette potential. Energy has units $\hbar c/\delta$.
At inverse thermal energy $\beta=1/\theta$ the physical Euclidean
time length is $\hbar\beta$. The finite-box ratio is

$$
 Z_{\delta,L}(\beta)=\operatorname{Tr}_{\rm phys}e^{-\beta H_{\delta,L}},
 \qquad R_{\delta,L}(\beta)=
   \frac{Z_{\delta,L}(2\beta)}{Z_{\delta,L}(\beta)^2}
   =\operatorname{Tr}_{\rm phys}\rho_\beta^2.
$$

A scalar energy shift produces the same factor in numerator and
denominator and cancels. The trace is finite for $\beta>0$ by compact
link heat kernels and the bounded finite-volume magnetic potential.
For a simple finite-box vacuum, let $\Delta_{\delta,L}>0$ denote
the first *physical* excitation energy and $d_1$ its multiplicity.
After subtracting $E_0$, write $Z^\circ=1+Q(\beta)$. The discrete
spectrum gives $Q(\beta)\sim d_1 e^{-\beta\Delta_{\delta,L}}$.
Indeed after removing the $d_1$ terms and multiplying by
$e^{\beta\Delta_{\delta,L}}$, every remaining term tends to zero
and the sum is dominated by the trace at any fixed positive inverse
temperature with this same shift. Expanding the ratio gives

$$
 1-R_{\delta,L}(\beta)
   =\frac{2Q(\beta)+Q(\beta)^2-Q(2\beta)}{(1+Q(\beta))^2}
   \sim 2d_1 e^{-\beta\Delta_{\delta,L}} .
$$

Thus $-\beta^{-1}\log(1-R_{\delta,L})$ recovers that finite-box
energy as $\beta\to\infty$. The corresponding rate in seconds is
$\Delta_{\delta,L}/\hbar$. For the thermodynamic density diagnostic
take $N_s\to\infty$ first at fixed $\delta,g,\beta$, then
$\delta\downarrow0$ along a fixed physical scale trajectory
$g=g(\delta)$, and only then $\beta\to\infty$. Use
$-L^{-3}\log R_{\delta,L}$ for this order. Existence of those limits
in the target theory and transfer of the spectrum to the continuum
vacuum remain separate obligations.
[Finite-lattice Hamiltonian, vacuum and limiting obligations](mass-gap-obligations-lattice.md).

**Free Maxwell control.** On the periodic spatial torus take the
transverse photon Fock space in the trivial static flux sector,
omitting the harmonic zero mode. The vacuum energy is set to zero.
Label modes by $\mathbf n\in\mathbb Z^3\setminus\{0\}$ and two
polarizations. Their energies are
$\epsilon_{\mathbf n}=(2\pi\hbar c/L)|\mathbf n|$ per photon.
A change of side to $\lambda L$ multiplies all these energies by
$\lambda^{-1}$ in the same occupation basis. For a drive that
keeps those labels, the inclusive work is the endpoint energy
difference on each occupation state. Its exponential average
from the Gibbs law is exactly $Z_{\lambda L}(\beta)/Z_L(\beta)$.
Successive such changes telescope on every history. More
generally the same equilibrium identity follows for unitary
drives in the common Fock space by the two-energy derivation above.

The finite-box gap is $2\pi\hbar c/L$, with multiplicity $12$
from the six shortest momenta and two polarizations. The formula
for $1-R_L$ therefore holds at every fixed $L$, and its rate tends
to zero as $L\to\infty$. The volume-first order can also be
evaluated exactly. Summing geometric weights for the modes and
passing to a Riemann integral gives

$$
 \lim_{L\to\infty}L^{-3}\log Z_L(\beta)
 = \frac{1}{\pi^2}\int_0^\infty
      k^2[-\log(1-e^{-\beta\hbar ck})]\,dk
 = \frac{\pi^2}{45}(\beta\hbar c)^{-3}.
$$

The mode-density prefactor is $2(4\pi)/(2\pi)^3$. For a momentum
mesh of width $\Delta k=2\pi/L$, a shell $v/2<k\le v$ contains at
most $(2v/\Delta k+1)^3$ grid points and is empty if $v<\Delta k$.
Near zero the logarithm on the shell is bounded by a constant
times $1+|\log v|$. Summing dyadic shells inside radius $r$ bounds
their contribution to the density by $O(r^3(1+|\log r|))$ uniformly
in the mesh. The exponential tail allows the same passage at
infinity, and ordinary Riemann convergence applies between the
two regions. Expanding the logarithm in a positive series and
substituting $x=\beta\hbar ck$ gives
$\int_0^\infty x^2e^{-nx}dx=2/n^3$ by two integrations by parts.
The resulting sum is $2\zeta(4)=\pi^4/45$. In particular,

$$
 \lim_{L\to\infty}-L^{-3}\log R_L(\beta)
    =\frac{\pi^2}{24}(\beta\hbar c)^{-3},\qquad
 \lim_{L\to\infty}\frac{S_L(\beta)}{k_B L^3}
    =\frac{4\pi^2}{45}(\beta\hbar c)^{-3},
$$

where the ordinary entropy uses $(1-\beta\partial_\beta)\log Z_L$.
Both densities vanish on cooling by a power law. The same mode
integral differentiated in $\beta$ gives energy density $3p$,
with $p=\theta\lim L^{-3}\log Z_L$ for this gas. The heat theorem,
the box work identity and a vanishing thermal trace anomaly
therefore allow a zero spectral edge. Compact lattice $U(1)$
also has a weak-coupling massless phase in the setting of
Fröhlich and Spencer. This phase result concerns their
Euclidean model. The trace calculation here uses free Maxwell
photons. [Fröhlich–Spencer, 1982](https://doi.org/10.1007/BF01213610)
(abstract) and [the compact $U(1)$ comparison in §4d](mass-gap-obligations-lattice.md).

Even an exponentially small thermal density needs spectral
visibility to bound the lowest energy. For an abstract box family
tensor any gapped system with a two-level spectator of spacing
$\hbar c/L$. Its addition to $-\log R_L$ is
$2\log(1+x)-\log(1+x^2)$ with $x=e^{-\beta\hbar c/L}$. This is
between $0$ and $\log 2$, because $(1+x)^2\le2(1+x^2)$.
The density is unchanged in the volume limit while the first
excitation goes to zero. This example tests the information in a
trace density. The physical sector and locality of the gauge
limit must be controlled separately.

**A remaining non-Abelian estimate.** A sufficient spectral
obligation for a spatial blocking route can be stated in the
ground-state measure. Let $\psi_0$ be the positive normalized
physical lattice vacuum, $d\mu=|\psi_0|^2dU$ and $X_{\ell A}$
the left-invariant link derivatives. For smooth gauge-invariant
$f$, integration by parts using $(H_{\delta,L}-E_0)\psi_0=0$
cancels the terms without derivatives of $f$ and yields

$$
 \mathcal E_{\delta,L}(f)
   =\langle \psi_0 f,(H_{\delta,L}-E_0)\psi_0 f\rangle
   =\frac{\hbar c\,g^2}{2\delta}
       \sum_{\ell,A}\int |X_{\ell A}f|^2\,d\mu .
$$

At a block side $b$ fixed in physical length, take the retained
variables to be the coarse link products modulo gauge
transformations, including winding data for the periodic box.
Take compatible boxes and lattices with $b/\delta,L/b$ integral.
Let $P$ be conditional expectation onto their sigma algebra,
and set $\mathcal E_{\rm eff}(u)=\inf_{Pf=u}\mathcal E_{\delta,L}(f)$
over the physical form domain. The two estimates would be

$$
 \|f-Pf\|_{L^2(\mu)}^2
       \le\frac{\mathcal E_{\delta,L}(f)}{M_{\rm short}},\qquad
 \operatorname{Var}_\mu(u)
       \le\frac{\mathcal E_{\rm eff}(u)}{M_{\rm long}}
       \quad(u=Pf).
$$

The positive constants would have to be in energy
units, uniform in $L$ and along the weak-coupling trajectory.
The law of total variance and the defining infimum give
$\operatorname{Var} _\mu(f)\le (M_{\rm short}^{-1}+M_{\rm long}^{-1})\mathcal E_{\delta,L}(f)$.
By the ground-state transform this would bound the physical
gap below by $(M_{\rm short}^{-1}+M_{\rm long}^{-1})^{-1}$.
The second estimate requires control of the normalized
$SU(3)$ distribution of the retained long-wavelength modes, in
particular of commuting, flat holonomies on which the bare
commutator potential vanishes. A bound from the local Hessian
around one background leaves those configurations accessible.
One would need a group-dependent estimate of the induced
long-wavelength form across them and the other admitted coarse
configurations. For a Maxwell mode projection that retains a real
coordinate $q$ of lowest frequency $\omega_{\min}=2\pi c/L$,
the vacuum variance is $\hbar/(2\omega_{\min})$ with unit
oscillator mass. The form on $q$ is $\hbar^2/2$, by the Gaussian
ground-state transform with derivative $\partial_q q=1$.
Using $q$ as its own lift, the ratio of the effective form to
the variance is at most $\hbar\omega_{\min}$. Thus the analogous
retained-mode bound in Maxwell vanishes with increasing $L$.
The partition ratio alone supplies neither of the two bounds.
[Periodic holonomy obstruction](torus-valley-potential.md#4-saturation-and-central-holonomies)
and [physical vacuum measure](ground-state-measure-transfer.md).

For a continuum gap, the lower bound would also have to pass
to a nontrivial continuum vacuum representation. For example,
the bound gives decay by $e^{-\tau M/\hbar}$ for every centered
physical lattice state in Euclidean time $\tau$ if the bound is
$M$ in energy units, corresponding to mass $M/c^2$.
Convergence of the subtracted matrix elements on a dense
vacuum-generated physical space would preserve the bound by
the spectral theorem. Controlling one thermal density or one
observable channel supplies no such all-state transfer. The
long-wavelength bound and the continuum construction and transfer
are open.

## Consequence for STATE

At sharp $J>0$ the finite-time work identity forces even a singular
stationary Newtonian ensemble in Proposition X's force to have entropy
loss $k_B\log 2$. In the comparison with the regular canonical family,
imposing Nernst selects $a>0$. At each fixed temperature the sequence
$a=J/k\downarrow0$ still has $B_a\to\log2$. A numerical lower bound
uses a common work response strictly separated from that value. The thermal action (5) is
positive under virial scaling and thermal correspondence. On a confined
Kepler orbit (9) gives the exclusion directly from the short-time
acceleration. Inequalities (7) and (11) bound the reduced action of
a regular canonical realization at fixed physical inputs.
The exchange interaction leaves unequal positive actions compatible
with equilibrium and cyclic work. Equality follows for a reciprocal
force on the constituent product algebra, or under an imposed shared
finite-temperature response at matched inputs. The conjecture
that physical contacts enforce such a response remains open,
as does phase-scale selection from the bare trajectory limit.
The Maxwell ratio has a positive finite-box rate and a gapless
volume limit. A four-dimensional physical gap via this comparison
would require a non-Abelian long-wavelength bound and transfer
to the continuum spectrum.
