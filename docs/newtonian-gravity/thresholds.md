# Sharp phase-volume thresholds for Newtonian explosion and superhyperbolic escape

OpenAI, family 391, paper I, 29 December 2026 edition, released 31 December.
[Original PDF](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Sharp-phase-volume-thresholds-for-Newtonian-explosion-and-superhyperbolic-escape-December-29-2026/paper.pdf) · [local PDF](thresholds.pdf) ·
[Apache License 2.0](LICENSE). Retrieved unchanged on 1 January 2027 from
OpenAI/math at `a2bbc6fd79ca59f967fa6599169d1e688ca75185`.

Theorem 1.1(i), p. 1, gives almost-everywhere completeness through five
bodies and positive volume of finite-time escapes before any fixed
positive deadline from six on. The diameter tends to infinity on those
arcs. The statement includes arbitrary positive masses in space.
Section 1.1, pp. 2–3, includes centred Liouville volume. The threshold
in part (ii) concerns complete motion at infinite time. The probability
argument in [the recoil note](../../notes/recoil-at-a-distance.md) uses
part (i) of Theorem 1.1. Positive volume does not imply an open set.
The simple polyhedron in §3 of that note fixes the mass-squared term
in the projected subset construction of Theorem 2.1, pp. 10–11.

For the [horizon construction](../../notes/newtonian-horizon.md),
Theorem B(iii) and the realization in §27.6 allow a normal past
and a finite explosive end with log diameter asymptotic to an
inverse power of remaining time. The individual recession estimate
and the shrinking pair are important extra conclusions of Theorem
27.1, via Theorem 23.1. The diameter statement alone would allow
some masses to remain finite. The source stops ordinary solutions
at their first singularity. The rules for joining orbits are new
assumptions of the comparison.

**Coverage.** PDF metadata and selected passages via pdftotext -layout,
pp. 1–7, the projected subset argument on pp. 10–11 and the
discussion of anomalous ends on p. 12. Also §13.5, Proposition 13.4,
the statements of Theorems 23.1 and 27.1, (26.5) and the accompanying
recession discussion, §27.4 through (27.7) and the realization
paragraphs of §27.6. The
[Lean threshold declarations](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/MathematicalPhysics/NewtonianGravity/One/NewtonianEscapeThreshold.lean)
were read for the laboratory statement. No independent proof audit,
compilation or visual formula check. Pages beyond the passages above
were not reviewed. The authors identify the positive construction's
dependence on papers II and III and four computer checks in paper II.
The [source repository](https://github.com/openai/math/tree/a2bbc6fd79ca59f967fa6599169d1e688ca75185)
describes the collection as research material at varying levels of verification.
