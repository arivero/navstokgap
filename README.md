# navstokgap: what survives refinement?

[Website](https://arivero.github.io/navstokgap/) ·
[Maintained arguments](notes/index.md) · [Live state](research/STATE.md) ·
[Manuscripts](research/pdf-audit.md) · [Primary sources](docs/README.md)

This is a mathematical physics repository. The two open goals are to
determine whether Newtonian trajectory refinement requires positive physical
action and to construct continuum pure $SU(3)$ Yang–Mills with a finite
positive mass gap. The [pion comparison](notes/three-continuum-limits.md) tests which
symmetries and spectral weights a proposed mechanism preserves. Classical
existence, conditional action floors, quantum structure and identification with
physical $\hbar$ remain different claims.

| Scientific question | Start here |
| --- | --- |
| How does refinement construct motion? | [Newton polygons](notes/balaban-ode-lesson.md), [quantum lift](notes/lipschitz-certificate-quantum-lift.md) |
| What do cuts, phases and records retain? | [Cut energy](notes/cut-measure-newton.md), [Gaussian marks](notes/mark-cost-and-statistical-floor.md), [general quantum resources](notes/record-distance-path-length.md) |
| Can classical completion or apparatus laws imply a floor? | [Cusp histories/floors](notes/newton-cusp-preparation-floor.md), [meter countermodel](notes/gaussian-meter-entropy-floor.md), [apparatus/calibration](notes/calibration-tolerance-recovery.md) |
| What is the role of the groupoid scale? | [Interacting scaling, state limits and normalized bridges](notes/groupoid-quantum-newton-states.md) |
| Which gauge bounds survive the physical limit? | [Spectral obligations](notes/mass-gap-obligations-lattice.md), [refinement atlas](notes/halving-atlas.md) |
| What do Newton and earlier sources actually support? | [Historical manuscript](notes/planck-gap-paper.md), [cut provenance](notes/ancient-cuts-provenance.md) |

The [dependency paths](research/dependencies.md) route the arguments;
[obstructions](research/obstructions.md) preserve countertests and exact failure
scopes. Former note URLs redirect to canonical sections. Internal model reviews
and retrieval priorities confer neither independent peer review nor novelty.
For the 18–19 November work, each note’s `proof_status` and catalog description distinguish the internal mathematical checks from the sampling of historical experimental sections. [Notes catalog](notes/index.md)
Completed work is recorded briefly in the existing catalog; retired handoffs,
status snapshots and internal score/review files remain in git history.

Read [AGENTS](AGENTS.md) and [LLM](LLM.md) before working. Consolidation is
complete; STATE selects the current bounded research question. Preserve unrelated
changes and use written
mathematical derivations. Build a changed scientific note with
`make paper NOTE=<slug>`, then `make site` and `make check` for document,
catalog, link and source-checksum integrity. Routine full paper builds and
numerical/symbolic verification scripts are prohibited. The landing diagrams
illustrate refinement; they are not simulations or proofs.

The [generated sitemap](https://arivero.github.io/navstokgap/sitemap.xml) follows
the site manifest; building sends no external notifications. Generated `docs/`
output is committed and published through the existing GitHub Pages configuration.
Run `make site` before committing source or navigation changes. The repository
contains primary-source companions, independently useful manuscripts and dated
research history. Their original claims and next-task wording do not override
maintained arguments or STATE. Commits/pushes are authorized; external submissions
and correspondence need separate direction.
