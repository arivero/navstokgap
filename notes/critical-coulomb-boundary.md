# A shrinking Coulomb core and the planar contact interaction

A finite level can survive removal of a three-dimensional Coulomb
core in a spinless relativistic Hamiltonian. We prove convergence
of the state and of the resolvent in operator norm. In the massless
unscreened case the **whole radial family** obtained this way is
unitarily equivalent to the two-dimensional radial point interaction,
with the energy of the surviving pole as parameter. One unitary
works for every choice of that energy. In particular two normalized
bound states at energies $-b$ and $-d$ have overlap

$$
 \frac{\sqrt{bd}\log(b/d)}{b-d}.
$$

Lengths dilate differently in the two spatial models. Energies and
spectral weights are the quantities identified by the equivalence.
The comparison supplies a test of what the finite reference scale
in a refinement can carry. It does not derive the wave law or a
universal value of Planck's constant.

## The family and its limit

Take the massless case of the
[logarithmic core estimate](screened-core-scaling.md), with
$D=-i\nabla$, $r=|x|$, positive strength $\kappa$ and
$h=\pi/2$ the strip width. On $L^2(\mathbb R^3)$ consider

$$
 \begin{aligned}
 K_n&=\kappa\gamma_n |D|-V_n,\qquad
 \gamma_n=h(1-\delta_n),\qquad 0<\delta_n\le1/16,\\
 0&\le V_n(r)\le\kappa\min(r^{-1},A/\epsilon_n),\qquad
 V_n(r)=\kappa/r\quad (r\ge B\epsilon_n).
 \end{aligned} \tag{1}
$$

The radii $\epsilon_n$ tend to zero. The radial core shapes need
not agree. Constants $A,B\ge1$ are uniform. In physical units
$\gamma_n=Na_n c/\kappa$ with $N$ kinetic terms and reduced phase
action $a_n$. Use the physical zero at infinite separation and
write $-b_n=\inf\sigma(K_n)$. Let $K_F$ be the nonnegative
Friedrichs realization of $K=\kappa(h|D|-1/r)$ on the punctured
smooth core $\mathcal D$.

**Theorem 1.** Suppose $\sup b_n<\infty$.

1. If $b_n\to0$, then $K_n\to K_F$ in norm resolvent.
2. If $b_n\to b>0$, then $K_n\to K_b$ in norm resolvent, for
   one self-adjoint extension of $K$ determined by $b$ alone.
   It has a simple eigenvalue $-b$, no other negative spectrum and
   the same nonradial part as $K_F$. The ground projections converge
   in norm. Every $b>0$ is attainable.
3. For $\lambda>b$, writing $R_F(\lambda)=(K_F+\lambda)^{-1}$,

$$
 (K_b+\lambda)^{-1}=R_F(\lambda)+
       \frac{|\varphi_\lambda\rangle\langle\varphi_\lambda|}
            {\log(\lambda/b)},\qquad
 \langle\varphi_b,\varphi_d\rangle
      =\frac{\log(b/d)}{b-d}.
 \tag{2}
$$

The diagonal value is $1/b$. The vectors are radial and solve the
punctured equation at the corresponding negative energy. The
conclusions concern all limits of (1) with a uniform lower bound,
by passage to subsequences of the real numbers $b_n$.

The choice of extension is a real issue. For the normalized
spinless expression $|D|-\alpha/r$, the essential self-adjointness
threshold is $1/2$, below the sharp stability value $2/\pi$.
See [Fall and Felli](https://arxiv.org/pdf/1403.4438v2#page=3)
(passage, introduction and Corollary 1.3). The
[1997 study by Le Yaouanc, Oliver and Raynal](https://doi.org/10.1063/1.532106)
(abstract only) also studies extensions near critical coupling.
We prove the cutoff limit here without assuming a classification of
all extensions or claiming priority for the extension mechanism.

## Why the eigenvector cannot disappear

We detail the compactness argument. The near-critical variational
estimate by itself would allow a normalized state to concentrate
at the vanishing core.

### The interval on the logarithmic scale

Fix $R>0$ and use the notation

$$
 L_n=\log(R/\epsilon_n),\qquad
 \gamma_n k_n\coth(h k_n)=1,\qquad \ell_n=\pi/k_n .
$$

Equation (4) of the [core estimate](screened-core-scaling.md) gives

$$
 \frac{\kappa}{32 B e^2 R}e^{L_n-\ell_n}
 \le b_n\le\frac{A e^4\kappa}{R}e^{L_n-\ell_n}.
 \tag{3}
$$

Hence $L_n-\ell_n$ is bounded above, $k_n\to0$ and
$\gamma_n\to h$. The second level is at least
$-A e^4\kappa e^{L_n-2\ell_n}/R$, which tends to zero.
Every fixed negative bottom $-b$ can be obtained by varying the
action as in the [energy tuning argument](screened-core-scaling.md#a-tunable-survivor-at-the-borderline).

**Compactness claim.** Let $\|\psi_n\|$ and
$\langle\psi_n,K_n\psi_n\rangle$ be bounded above. In this claim
energy denotes the form value. The states are precompact in $L^2$
on every fixed ball. The following description also holds for
subsequential weak limits of the radial parts.

The nonradial part is uniformly bounded in $H^{1/2}$ by
$1/r\le(2/3)|D|$ in that sector. The radial part has uniformly bounded
energy because the nonradial form is nonnegative. Its lower bound
follows from (3). We now work radially. Use the minimizing harmonic
extension in (5) of the core estimate, on the strip
$-\infty<s<\infty$, $0<y<h$. Thus $w_n(s,h)=0$ and, on the lower edge,

$$
 r=Re^s,\quad g_n(s)=r\psi_n(r)=w_n(s,0),\quad
 \|\psi_n\|^2=4\pi\int r|g_n|^2ds.
$$

Put $D_n(s)=rV_n(r)/\kappa$. The massless energy divided by
$4\pi\kappa$ is

$$
 \gamma_n\int\|\partial_s w_n\|^2 ds+
 \int\left(\gamma_n\|\partial_y w_n\|^2-D_n|g_n|^2\right)ds .
 \tag{4}
$$

Strip norms in the integrands are in $L^2(0,h)$. Let $e_n$ be the
positive unit vector proportional to $\sinh(k_n(h-y))$. Write
$w_n=z_n e_n+Y_n$, with $Y_n\perp e_n$ at each $s$.
The transverse form with $D_n$ replaced by one equals
$-\gamma_n k_n^2|z_n|^2$ plus a term bounded below by
$c_0\|\partial_yY_n\|^2$ for all large $n$, $c_0>0$.

To check uniformity, the limiting form is nonnegative by
$|u(0)|^2\le h\|u'\|^2$. Equality requires a multiple of
$e(y)=\sqrt{3/h}(1-y/h)$, the limit of $e_n$. If the bound failed,
choose perpendicular vectors with unit derivative norm and transverse
form tending to zero. Uniform compactness in one dimension and weak
lower semicontinuity would give a nonzero equality vector perpendicular
to $e$, a contradiction.

### Controlling the long interior

Let $l_n=-L_n-\log(2A)$. On $s<l_n$ we have $D_n\le1/2$.
As in the lower bound of the core estimate, half of this exterior
energy pays at least $\gamma_n|z_n(l_n)|^2/4$. The other half controls
a fixed positive multiple of the entire exterior $H^1$ norm squared.
Choose a fixed negative $s_0$ so far to the left that

$$
 J_n=s_0-l_n+4,\qquad d_n=\ell_n-J_n>4
$$

for all large $n$. Eventually $J_n>0$. Extend $z_n$ linearly to zero
at $l_n-4$. The boundary allowance pays for this extension.
The interior contribution including that allowance is bounded below
by a positive multiple of $\|Y_n\|_{H^1((l_n,s_0)\times(0,h))}^2$
plus

$$
 \gamma_n\int_{l_n-4}^{s_0} (|z_n'|^2-k_n^2|z_n|^2)\,ds .
$$

The displayed integral without its prefactor splits exactly as

$$
 k_n\cot(k_nJ_n)|z_n(s_0)|^2+
 \int_{l_n-4}^{s_0}(|v_n'|^2-k_n^2|v_n|^2)\,ds ,
 \tag{5}
$$

where $v_n$ is obtained by subtracting
$z_n(s_0)\sin(k_n(s-l_n+4))/\sin(k_nJ_n)$.
The remainder vanishes at both ends. Its form $\mathcal E_n$ is
nonnegative by $J_n<\ell_n$.
The boundary coefficient is at least $-1/d_n$ by
$\cot x\le 1/x$ on $(0,\pi)$. On $s\ge s_0$ the negative trace
integral is bounded by the physical norm times $e^{-s_0}/(4\pi R)$.
Also

$$
 |z_n(s_0)|^2\le \|w_n(s_0,\cdot)\|^2
 \le\int_{s_0}^\infty
        (\|\partial_s w_n\|^2+\|\partial_y w_n\|^2)\,ds .
$$

The last step uses integration in $s$ and vertical Poincaré
with constant one. The possible negative boundary term in (5)
is therefore absorbed. This bounds the outer $H^1$ norm, the
inner half-line norm, the perpendicular norm and $\mathcal E_n$
uniformly. For any smaller fixed $s_0$ the argument applies again.

For $0\le t\le J_n$, the diagonal Green function of
$-\partial_s^2-k_n^2$ on the Dirichlet interval gives

$$
 |v_n(s_0-t)|^2\le\mathcal E_n
   \frac{\sin(k_nt)\sin(k_n(J_n-t))}{k_n\sin(k_nJ_n)}
 \le \mathcal E_n(t+t^2/d_n).
 \tag{6}
$$

Indeed the two sine solutions joined continuously with unit downward
derivative jump represent evaluation in this positive form, so
Cauchy–Schwarz gives the first inequality. The second uses
$0\le\sin(k_n(J_n-t))/\sin(k_nJ_n)\le1+t/d_n$.
The subtracted sine has the same linear bound times $|z_n(s_0)|$.
Consequently $|z_n(s_0-t)|\le C(1+t)$ on the strip interior.

This bound, the $H^1$ trace estimate on $Y_n$ and the inner half-line
estimate imply

$$
 \int_{s<s_0-T} r|g_n|^2\,ds\le C_{s_0}(1+T)^2 e^{-T}
 \qquad(T>0).
 \tag{7}
$$

On every compact strip segment local $H^1$ boundedness gives compact
$L^2$ traces. Together these prove the compactness claim. For a limiting
extension $w=ze+Y$ we obtain $Y\in H^1$ on the left half-strip and
$w\in H^1$ on every right half-strip. Bounds on $Y$ follow by exhaustion
from the uniform perpendicular estimate and $e_n\to e$ in $H^1(0,h)$.

## The logarithmic coefficient and the surviving state

Consider bounded-energy radial sequences solving
$(K_n+\lambda_n)\psi_n=f_n$ with $\lambda_n\to\lambda>0$
and $f_n$ bounded in $L^2$, converging weakly to $f$.
This includes normalized ground states with $\lambda_n=b_n\to b>0$.
On a subsequence take the limits above and write $F(s)=r f(r)$.
Testing the extension variational equation on smooth strip
functions $X$ compact in $s$, vanishing at $y=h$ and with bottom
trace $x_0$, gives in the limit

$$
 h\iint \nabla\overline X\cdot\nabla w-\int\overline{x_0}g
 +\frac{\lambda}{\kappa}\int r\overline{x_0}g
 =\frac1\kappa\int r\overline{x_0}F .
 \tag{8}
$$

The harmonic lift makes the equation valid for any such extension
of the test trace. On the fixed support we eventually have $D_n=1$.
Local weak convergence of derivatives and compact trace convergence
justify (8). We use $\langle u,v\rangle=\int\bar u v$.

Projection onto $e$ cancels the limiting transverse form, leaving

$$
 -h z''=\frac{e(0)}{\kappa} r(F-\lambda g).
$$

On a left half-line the right side is integrable with every polynomial
weight by Cauchy–Schwarz in $r\,ds$. Its integral over $(-\infty,s)$
is $O(e^{s/2})$. Consequently

$$
 z(s)=\alpha+\beta s+O(e^{s/2}),\qquad
 z'(s)=\beta+O(e^{s/2})\qquad(s\to-\infty).
 \tag{9}
$$

The trace of $Y$ need only be square integrable there. In particular
the slope of $z$ is fixed by the physical trace $g$, since a nonzero
affine difference could not be canceled by two square-integrable
remainders.

### Zero slope means finite Friedrichs energy

If $\beta=0$, the limiting extension has finite nonnegative critical
energy

$$
 h\int\|\partial_s w\|^2 ds+
 \int\left(h\|\partial_y w\|^2-|g|^2\right)ds .
 \tag{10}
$$

The integrand in parentheses is evaluated at each $s$ before
integration. It vanishes on the critical transverse vector, including
cross terms. The assertion follows from (9), the left $H^1$ bound on
$Y$ and the right $H^1$ bound on $w$. Multiply by a cutoff changing
from zero to one on $[-2J,-J]$ with slope $O(1/J)$. The extra
derivative cost tends to zero by (9) with $\beta=0$ and the integrable
perpendicular remainder. Cut off at large positive $s$ as well.
By (5) of the core estimate these traces have uniformly bounded
critical form and converge to $\psi$ in $L^2$. They can be approximated
on each compact annulus by smooth traces with the same bound, using
$H^1$ approximation of the extensions. Closedness puts $\psi$ in
the Friedrichs form domain.

More generally if $b_n\to0$, then $d_n\to\infty$ in (5) by (3).
For every sufficiently negative fixed $s_0$ the lower bound on
the energy to its left is now $-o(1)$, including the boundary
term. On its right the negative trace term passes to the limit
in $L^2(ds)$ by compactness on bounded intervals and the uniform
$e^{-s}$ tail bound from the physical norm. Weak lower semicontinuity
bounds (10) on $s\ge s_0$ by the same global upper bound independent
of $s_0$. Exhaustion gives (10) finite. Thus (9) has $\beta=0$.

For a zero-slope limit the punctured equation determines the vector
uniquely as $R_F(\lambda) f$. Indeed testing against
$v\in\mathcal D$ passes directly since
$K_n v\to K v$ in $L^2$. The form equation extends from $\mathcal D$
by Friedrichs density. The nonradial part always obeys this argument
because of its uniform $H^{1/2}$ control. In particular the difference
of two radial solutions of (8)–(9) with the same slope, right side and
punctured equation is zero as a physical state.

### Tightness at infinity

If $b_n\to b>0$, choose a normalized ground state. It is radial for
large $n$ by the nonradial bound. It can be taken nonnegative since
the difference form of $|D|$ decreases on taking the modulus.
Let $\chi_R$ vanish inside a ball of radius $R$, equal one outside
$2R$, with gradient bounded by $C/R$. For the massless form the
localization error satisfies

$$
 \left|\langle\chi_R u,|D|\chi_R u\rangle
 -\operatorname{Re}\langle\chi_R^2u,|D|u\rangle\right|
 \le C'\|u\|^2/R .
 \tag{11}
$$

Indeed expand the form with kernel $1/(\pi^2|x-y|^4)$ as in the
[ground-state calculation](screened-wave-action.md#a-null-sequence-at-both-ends-of-scale).
The error kernel is bounded by a constant times
$\min(1,|x-y|^2/R^2)|x-y|^{-4}$, whose integral is $O(1/R)$.
Testing the eigenvector equation yields
$(b_n-\kappa/R)\|\chi_R\psi_n\|^2\le C''/R$.
Thus (7) and (11) give precompactness on the entire space. A
subsequential limit at $-b$ has norm one and nonzero slope by
nonnegativity of $K_F$. Rescale this limit so that $\beta=-1$,
calling the vector $\psi_b$. This fixes it uniquely by the
zero-slope argument. Different choices of core and subsequence
therefore give the same projection. It also follows that a fixed
annulus has nonzero limiting weight for some choice of annulus.
In fact the nonnegative eigenstate is strictly positive almost
everywhere. On any fixed annulus carrying some weight the equation
$\psi_n=(\kappa\gamma_n|D|+b_n)^{-1}V_n\psi_n$ bounds the normalized
nonnegative states below by the same expression restricted to that
annulus. The restricted source converges strongly there, and the
free resolvent has strictly positive convolution kernel by integration
of the Poisson semigroup.

## The pole fixes the limit

At every $d>0$ such a solution $\psi_d$ exists by tuning the bottom
to $-d$. Under dilation, uniqueness with slope $-1$ gives, for
$\rho=b/d$,

$$
 \psi_b(x)=\rho\,\psi_d(\rho x),\qquad
 \alpha_b=\alpha_d-\log\rho .
$$

Indeed this scales the core radius to $\epsilon_n/\rho$ and the
energy to $-b$, with the same bounds on the core shape.
In strip coordinates the shift is $s\mapsto s+\log\rho$.
The coefficient of $s$ stays unchanged.

### Green identity and normalization

Take two real solutions in (8) with $F=0$, energies $-b,-d$ and
slopes $-1$. Test each against the other's extension times a smooth
longitudinal cutoff $\chi$ and subtract. This gives

$$
 h\int\chi'(s)\big[
  \langle\partial_s w_b,w_d\rangle_y-
  \langle w_b,\partial_s w_d\rangle_y\big]\,ds
 +\frac{b-d}{4\pi\kappa}\langle\psi_d,\chi\psi_b\rangle=0 .
$$

Use unit-width transitions translated to the two ends of the strip.
The $H^1$ remainders give zero at both ends by Cauchy–Schwarz.
Their cross terms with $e$ vanish by orthogonality. On the left
(9) gives $\alpha_b-\alpha_d=-\log(b/d)$ for the limiting bracket.
Hence with $\varphi_b=\psi_b/\sqrt{4\pi\kappa h}$ we obtain the
Gram formula in (2), including its diagonal by strong continuity
of dilations. This normalization uses the physical three-dimensional
norm, not the unweighted strip trace.

### Strong convergence and the rank-one term

Take $\lambda>\lim b_n=b\ge0$. For fixed $f$, the vectors
$u_n=(K_n+\lambda)^{-1}f$ are uniformly bounded in norm and energy
on the tail. They have weakly convergent subsequences with local
strong convergence. Every weak limit $u$ solves the punctured
equation. If $b=0$ it equals $R_F(\lambda) f$. For $b>0$ subtract
a multiple of $\varphi_\lambda$ to remove the slope. The remainder
has finite Friedrichs energy and is $R_F(\lambda) f$.
Thus the difference of any weak operator limit and $R_F(\lambda)$
is self-adjoint with range contained in
$\mathbb C\varphi_\lambda$. Existence of weak operator subsequences
uses separability and the uniform norm bound.

Subtraction of two equal-slope solutions also gives

$$
 R_F(\lambda)\varphi_b
    =\frac{\varphi_b-\varphi_\lambda}{\lambda-b}.
 \tag{12}
$$

The normalized ground states converge up to phase and the limiting
resolvent must act on $\varphi_b$ by $(\lambda-b)^{-1}$. Substituting
the rank-one form and using the Gram formula fixes its coefficient
as $1/\log(\lambda/b)$. This proves uniqueness of the weak limit in
(2). It is positive and dominates the injective $R_F(\lambda)$.
It has dense range, hence is the resolvent of a self-adjoint operator
by inversion and subtraction of $\lambda$. The punctured test equation
shows that this operator extends $K$.

### Why convergence holds in operator norm

Separate the free resolvent $P_n=(\kappa\gamma_n|D|+\lambda)^{-1}$,
which converges in norm by the Fourier multipliers. The differences
$L_n'=(K_n+\lambda)^{-1}-P_n$ are collectively compact along the
sequence. To prove this take any bounded inputs $f_n$. Put
$u_n=(K_n+\lambda)^{-1} f_n$ and $v_n=u_n-P_n f_n$.
Local precompactness follows from (7), the nonradial estimate and
the uniform free $H^1$ bound. On the exterior use

$$
 (\kappa\gamma_n|D|+\lambda)v_n=V_n u_n.
$$

Test by $\chi_R^2 v_n$ and use (11). The right side in absolute
value is at most $\kappa\|v_n\|\|u_n\|/R$. This gives
$\lambda\|\chi_R v_n\|^2=O(1/R)$, proving precompactness.
All these operations are on individual bounded cores.

Consequently $L_n'$ converges strongly on each fixed input to the
weak limit $L'$, and $L'$ is compact. For bounded $f_n$ take a
subsequence with $f_n\rightharpoonup f$. Self-adjointness and strong
convergence on tests give $L_n'f_n\rightharpoonup L'f$, hence strong
convergence by precompactness. Also $L'f_n\to L'f$. The sequential
test for operator norm proves norm convergence. The resolvent identity
gives the same conclusion at the other common resolvent parameters.
Norm convergence of the isolated spectral projection and the second
level estimate now give all spectral assertions of Theorem 1.

## A single unitary for the radial family

Let $\mathcal H_{\rm rad}$ be the radial subspace in three dimensions.
Define initially on the listed vectors

$$
 \mathcal U\varphi_b(E)=\frac{1}{E+b},\qquad
 \mathcal U:\mathcal H_{\rm rad}\longrightarrow L^2((0,\infty),dE).
 \tag{13}
$$

The Gram identity makes this an isometry on their span. We check
both density statements. For the target, the derivatives in $b$
at one fixed $b_0>0$ put all powers $(E+b_0)^{-j}$, $j\ge1$,
in the closed span. Under $x=1/(E+b_0)$ the unitary change of
measure multiplies functions by $1/x$. The resulting polynomials
are dense on $(0,1/b_0)$.

On the source side the normalized ground states are all radial
dilations of any one of them. The unitary logarithmic map

$$
 \psi(r)\longmapsto (4\pi)^{1/2}(Re^s)^{3/2}\psi(Re^s)
$$

takes these dilations to translations. The image of a fixed state
has exponentially decreasing squared tails in the log coordinate
by (7) and (11), with the harmless polynomial in (7).
Its Fourier transform therefore extends analytically to a strip
around the real axis. It is not identically zero, so it is nonzero
almost everywhere on the real axis. If an $L^2$ function is
orthogonal to every translate, the product of its conjugate
Fourier transform with this transform is in $L^1$ and has zero
Fourier transform. Thus the function vanishes. This proves density
and completes the unitary construction.

By (12) the image of $R_F(\lambda)$ is multiplication by
$1/(E+\lambda)$. Equation (2) adds the rank-one term with vector
$1/(E+\lambda)$ and coefficient $1/\log(\lambda/b)$.
These are exactly the
[planar contact resolvents](mass-gap-obligations-lattice.md#a-contact-pole-in-two-spatial-dimensions).
To check all constants, in that calculation use kinetic energy
$E=\alpha p^2$ and pole $b=\alpha p_B^2$.
The planar radial measure is $p\,dp/(2\pi)=dE/(4\pi\alpha)$.
Division of the wave function by $\sqrt{4\pi\alpha}$ is the
unitary change to $dE$. Its two factors cancel the $4\pi\alpha$
in the rank-one coefficient. This proves the equivalence on the
entire radial space including the continuum, not just equality
of pole energies.

One prediction at fixed external normalization is the transition
probability on changing the binding parameter from $b$ to $d$,

$$
 \left|\left\langle\sqrt b\,\varphi_b,\sqrt d\,\varphi_d
           \right\rangle\right|^2
  =\left(\frac{\log(b/d)}{2\sinh(\tfrac12\log(b/d))}\right)^2 .
 \tag{14}
$$

It is one at equality. It decays as $\log^2(b/d)\,d/b$ at large
$b/d$. The spatial transformation is nonlocal, and (13) does
not identify position observables or higher angular momentum sectors.
An energy scaling by $\rho$ corresponds to a radial argument change
by $\rho$ in the massless Coulomb model and by $\sqrt\rho$ in the
planar contact model. The same functional dependence on energy
coexists with different exponents in length.

## Returning to masses and screening

Now take (1) of the [core estimate](screened-core-scaling.md),
allowing masses and a finite mean inverse range $\bar\mu$.
Use its actual core inside $B\epsilon_n$ and replace only its exterior
attraction by $\kappa/r$ to obtain the auxiliary $K_n$ of (1).
The physical Hamiltonian can be written

$$
 H_n=K_n+Z_n,\qquad
 Z_n=\sum_i\left(\sqrt{a_n^2 c^2 |D|^2+m_i^2c^4}
                   -a_n c |D|-m_i c^2\right)
 +{\bf1}_{r\ge B\epsilon_n}\,[\kappa/r-V(r)] .
 \tag{15}
$$

The corrections are uniformly bounded between $-Mc^2$ and
$\kappa\bar\mu$. The kinetic part converges in operator norm as
$a_n\to a_0$. For instance its logarithmic derivative in action is
bounded in magnitude by $\sum_i m_ic^2$, by rationalization.
Let $Z$ be the limiting expression, with $a_0$ and no indicator.

Whenever $b_n\to b\ge0$ for the auxiliary problem, (15) converges
in norm resolvent to $K_b+Z$, with $K_0=K_F$. Indeed the limiting
resolvent is locally compact by the local compactness proof and
norm convergence. Multiplying it by the uniformly bounded potential
difference supported on the shrinking ball gives norm tending to
zero. Thus at sufficiently large $\lambda$ the factors
$I+Z_n(K_n+\lambda)^{-1}$ converge in norm with uniformly bounded
inverses, proving the assertion. This argument also covers
recoil in the specified instantaneous kinetic model.

**Corollary.** Tune the physical bottom to a fixed $-d$ with $d>Mc^2$
as in the [core estimate](screened-core-scaling.md#a-tunable-survivor-at-the-borderline).
Then the physical resolvent and its ground projection have unique
norm limits, independent of the allowed core shapes.
In fact the auxiliary $b_n$ lie in
$[d-Mc^2,d+\kappa\bar\mu]$ by (15). A subsequential limit $b$
must give an eigenvalue $-d$ of $K_b+Z$ by the isolated second-level
bound. Fix $\lambda>d+\kappa\bar\mu$ and put
$B_\lambda=Z+(d-\lambda)I$. Since $K_F+Z+d$ is strictly positive,
$I+R_F(\lambda) B_\lambda$ is invertible. Applying (2) to the
eigenvector equation shows that

$$
 \log(\lambda/b)=-\langle\varphi_\lambda,
      B_\lambda(I+R_F(\lambda)B_\lambda)^{-1}
                 \varphi_\lambda\rangle .
$$

Indeed if the rank-one coefficient of the putative eigenvector
vanished, invertibility would force the vector to vanish.
The right side is independent of $b$. Thus every subsequence gives
the same $b$. The rank-one formula in this argument is the massless
one before adding $Z$. Formula (14) is not asserted unchanged for
the massive screened problem.

## Consequence for STATE

The previous question about the weight of the tuned level is resolved
for the whole radial core class (1). At a common limiting action the
shrinking source can carry a second finite datum, the binding energy.
The same limiting differential expression with the Friedrichs choice
has no such massless bound state. A physical action and a choice of
domain are separate. The result is support for the standing Newton
question. It does not impose a critical attraction or identify a
physical rule for selecting a boundary energy. One further test is
to take the time grid to zero together with these tuned cores. The
stability proof for the earlier time slices assumed a fixed limiting
energy space. The logarithmic state retained here lies outside that
Friedrichs space.
