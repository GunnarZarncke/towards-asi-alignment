# Papers

Spin-out papers with their LaTeX sources, frozen PDFs, and build scripts.

| Paper | Source | PDF | Build |
|-------|--------|-----|-------|
| Graded-affordance audit of a secret loyalty | [et4-hackathon-submission.tex](et4-secret-loyalties/et4-hackathon-submission.tex) | [PDF](et4-secret-loyalties/et4-hackathon-submission.pdf) | `et4-secret-loyalties/build.sh` |
| When Optimization Outruns Feedback | [feedback-horizon-gap.tex](feedback-horizon-gap/feedback-horizon-gap.tex) | [PDF](feedback-horizon-gap/feedback-horizon-gap.pdf) | `feedback-horizon-gap/build.sh` |
| Verifier Construction | [verifier-construction.tex](verifier-construction/verifier-construction.tex) | [PDF](verifier-construction/verifier-construction.pdf) | `verifier-construction/build.sh` |
| Alignment Under Selection | [alignment-under-selection.tex](alignment-under-selection/alignment-under-selection.tex) | [PDF](alignment-under-selection/alignment-under-selection.pdf) | `alignment-under-selection/build.sh` |
| Constructing Alignment Attractors | [constructing-alignment-attractors.tex](constructing-alignment-attractors/constructing-alignment-attractors.tex) | [PDF](constructing-alignment-attractors/constructing-alignment-attractors.pdf) | `constructing-alignment-attractors/build.sh` |
| Path Construction | [path-construction.tex](path-construction/path-construction.tex) | [PDF](path-construction/path-construction.pdf) | `path-construction/build.sh` |
| Combining Alignment Criteria (draft) | [alignment-criteria.tex](alignment-criteria/alignment-criteria.tex) | [PDF](alignment-criteria/alignment-criteria.pdf) | `alignment-criteria/build.sh` |
| Captured Agreement Is Not Correction (draft) | [anti-capture-validity.tex](anti-capture-validity/anti-capture-validity.tex) | [PDF](anti-capture-validity/anti-capture-validity.pdf) | `anti-capture-validity/build.sh` |
| The Information-Limited Gain of Adaptive AI Control (draft) | [limited-information-gain.tex](limited-information-gain/limited-information-gain.tex) | [PDF](limited-information-gain/limited-information-gain.pdf) | `limited-information-gain/build.sh` |
| Constructing Alignment: Christianity as a Case Study (draft) | [constructing_alignment_christianity.tex](institutions-and-construction/constructing_alignment_christianity.tex) | — (no frozen PDF; draft with feedback notes) | — |

Paper dates are frozen in the source files; rebuilding is for verification and does not update them. Papers are spin-outs and are not part of the manuscript PDF.

*When Optimization Outruns Feedback* and *Verifier Construction* are companion papers: the first defines the horizon gap `K`; the second treats verifier construction and the cross-domain map.

*Alignment Under Selection* and *Constructing Alignment Attractors* are companion papers: the first evaluates attractors given \((Q,f,\theta,E)\); the second treats explicit symmetry breaking as construction of that geometry.

*Captured Agreement Is Not Correction* extracts the anti-capture validity condition on correction measures (ch26 `ValidRef`, ch29 No-Bypass and certified boundary separation, Lean `MB4a` / `CompositePathBypass`, backtests W-1 and W-4) as a standalone note; it ends on the Certification-Under-Manipulation problem rather than claiming a certificate.

*Path Construction* sits next to that pair on a different object: destination realizability (\(\exists A\) realizing frozen \(P\)) is not path realizability (an \(\mathcal{E}\)-legal sequence of partial controller–system pairs from a described start). Briefing for Construct 2.0 Family E; not a v1 chapter.

*Combining Alignment Criteria* types alignment criteria by standing, object, assessment, quantifiers, and warrant, relates them on the relations map (rendered from `drafts/alignment-frames-relations.dot`), sorts their incompatibilities into four classes, and derives which design orderings for combining them are forced. Its appendix of Lean statement extracts is generated from `formal/` by `alignment-criteria/scripts/lean_extracts.py` (links pinned to a pushed commit); the build uses LuaLaTeX for the Unicode in the extracts.
