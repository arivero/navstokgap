# Newtonian explosions and superlinear escape in the semiclassical limit

OpenAI, family 391, paper V, 29 December 2026 edition, released 31 December.
[Original PDF](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Newtonian-explosions-and-superlinear-escape-in-the-semiclassical-limit-December-29-2026/paper.pdf) · [local PDF](semiclassical.pdf) ·
[Apache License 2.0](LICENSE). Retrieved unchanged on 1 January 2027 from
OpenAI/math at `a2bbc6fd79ca59f967fa6599169d1e688ca75185`.

Theorem 1.1, p. 3, transports initial Husimi probability through escape
for almost surely good launches on the specified interval. At fixed
time the escaped weight goes to infinity in both position and momentum.
Incident weight at a finite collision is a separate problem. Section 3
supplies the convex polyhedron, the freely transported packet windows and
the commutator estimate for forces tangent or transverse to a face.
The [recoil argument](../../notes/recoil-at-a-distance.md) uses a
special polyhedron from the subset method of paper I. It adapts
(3.2) and Lemma 3.4(i) to an extra coordinate with its
own kinetic energy and a varying core. The published propagation theorem
alone does not cover that Hamiltonian.

Theorem 12.3, pp. 84–86, concerns shared information and divergent
entanglement with at least six bodies and a strictly positive continuous
density on the specified laboratory volume. The
[two-body tidal calculation](../../notes/two-body-tidal-entropy.md)
starts with a limiting point mass in momentum and uses regular paths.
It does not weaken the particle count under the density hypothesis.

**Coverage.** PDF metadata and selected text via pdftotext -layout.
Passages in §§1–2, §§3.1–3.4 and §§4.1–4.3, the statements on
particle entanglement and detector sizes in §§12–13, and the
[Lean statement for the two limit orders](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/MathematicalPhysics/NewtonianGravity/Five/NewtonianSemiclassicalEscape.lean).
No independent compilation, visual formula check or full proof audit.
The remaining sections and the full proofs of the later applications
were not reviewed. The note writes out the operator estimates it changes.
