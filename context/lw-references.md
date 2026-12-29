Commented LW references relevant for each chapter.

Chapter numbers follow `metadata/book.yml` (including ch05 and ch48).
BibTeX keys for cited posts live in `references/external-alignment.bib`.

### Field intervention index (author catalog)

| Resource | Location | Manuscript hook |
|---|---|---|
| [AI Safety Interventions (LessWrong)](https://www.lesswrong.com/posts/6Sf9KMMDMFSauDe85/ai-safety-interventions) | `context/ai-safety-interventions.pdf`, `context/extracts/ai-safety-interventions.md` | `zarncke2025interventions`; Appendix B §Intervention coverage map (`sec:intervention-coverage-map`) |
| Extended PDF | `https://github.com/GunnarZarncke/ai-safety-interventions` (master branch) | Same index; not duplicated in manuscript |

### Egregore (coordination / memeplex; not manuscript-canon)

| Resource | Hook |
|---|---|
| [An ontology for AI cults and cyborg egregores](https://www.lesswrong.com/posts/fXBW3BZhMMkJM7bLD/an-ontology-for-ai-cults-and-cyber-egregores) (Jan\_Kulveit, 2025-11-10) | Memeplex phenotype; cyborg egregore on LLM substrate (term is wider on LW; this post is the alignment-adjacent definition) — [`growth-integration-v2.md`](../drafts/plans/construct/growth-integration-v2.md) § Out of scope |
| [A Snippet on Egregores, Instincts and Institutions](https://www.lesswrong.com/posts/AcqXXkNYb9GWq46CZ/a-snippet-on-egregores-instincts-and-institutions) (JenniferRM, 2025-09-06) | Folk activism vs institutional shaping |
| [Society is a social construct, pace Arrow](https://www.lesswrong.com/posts/xoeeCG4vckeHLLMJW/society-is-a-social-construct-pace-arrow) (jchan, 2026-04-17) | Voluntary association / guild as egregore |
| [On marrying the egregore](https://www.lesswrong.com/posts/AmyoCMhSzNA6svsMp/on-marrying-the-egregore) (jimmy, 2026-11-05) | Kegan stage 3; aggregate belief vs individual |

### Author LW comments (context extracts)

| Resource | Location | Use |
|---|---|---|
| [Comment on Towards The Autograntor](https://www.lesswrong.com/posts/Sfkv6JF2ozmAkggKu/towards-the-autograntor/comment/PeiopN6zMXaJQf2CF) (2026-11-03) | `context/extracts/scott-autograntor-zarncke-comment-2026-11-03.md` | Open-problem lens on Scott Alexander autograntor; tsa-on-itself parallel; Ch. 25 correction-channel failure modes in the small |

### Author LW posts (context extracts)

| Resource | Location | Use |
|---|---|---|
| [Instead of P(doom) predict AI Safety Subproblems](https://www.lesswrong.com/posts/Mur5whnHkhdhCYyNa/instead-of-p-doom-predict-ai-safety-subproblems) (Gunnar_Zarncke, 2026-12-24) | `context/extracts/instead-of-p-doom-predict-ai-safety-subproblems.md` | Public write-up of the Appendix P / safety-case calculator split: P(doom\|ASI_i) via case-pass, deploy-without-case, and leftover doom; product of 13 subproblem markets; A/B/C gap between science, case, and evidence. Comments on independence vs multiplying. Book safety-case chapter is currently ch42. |

### Field agenda index and term translation

| Resource | Location | Use |
|---|---|---|
| [AISafety.com map](https://www.aisafety.com/map) | (external) | Discovery layer for org/program agendas |
| Field agenda index | `reference/field-agendas/field-agenda-index.md` | 32 coherent agendas clustered from AISafety.com map |
| Inter-agenda term glossary | `reference/field-agendas/inter-agenda-term-glossary.md` | Alphabetical terms by source agenda; homographs; cross-agenda notes (book integration deferred) |
| Anthropic/acausal taxonomy | `reference/field-agendas/anthropic-acausal-taxonomy.md` | Four loads; homograph rows in glossary |
| Glossary term audit (working) | `drafts/editorial/glossary-term-audit.md` | Deferred prose pass notes; demotion inventory |

### AFFINE seminar curriculum (external training map)

| Resource | Location | Manuscript hook |
|---|---|---|
| [AFFINE Seminar — Learning Outcomes](https://docs.google.com/spreadsheets/d/16BG0Fw7mOOHJykBVLkeqPzlpdxgMMp1_YeSmgaFnKLc/edit?gid=0#gid=0) (WIP) | `context/affine-seminar-learning-outcomes.md` | App. F preparadigmatic hazards; App. B intervention rows; ch04/10/14/17/27 hooks |
| Anthropics paper (completion / selectors) | `context/anthropics_perspectives.tex`; sibling Lean [GunnarZarncke/anthropics](https://github.com/GunnarZarncke/anthropics) | Homograph: anthropic completion vs capture vs lab — see `reference/field-agendas/inter-agenda-term-glossary.md` |

### BibTeX keys wired into drafted chapters (ch01--04, 06--10, 40)

| BibTeX key | LW post | Drafted chapters |
|---|---|---|
| `critch4622boundaries` | Boundaries, Part 1 | ch01 |
| `christiano2019failure` | What Failure Looks Like | ch01, ch02, ch09 |
| `critch4621multipolar` | Multipolar failure / RAPs | ch02, ch09, ch48 |
| `shlegeris2023aicontrol` | AI Control | ch03, ch10, ch48 |
| `thornley2023shutdown` | Shutdown Problem | ch03, ch08, ch48 |
| `yudkowsky2007wishes` | Hidden Complexity of Wishes | ch04 |
| `yudkowsky2009valuefragile` | Value is Fragile | ch04 |
| `yudkowsky2011cevdynamic` | Selective CEV initial dynamic | ch04 |
| `wentworth2020pointers` | Pointers Problem | ch04, ch48 |
| `wentworth2021selection` | Selection Theorems | ch06 |
| `wentworth2022agentstructure` | Agent-Like Structure Problem | ch06 |
| `critch4622boundaries3a` | Boundaries Part 3a | ch07 |
| `lakin2023boundaries` | Formalizing Boundaries | ch07 |
| `kulveit2025pando` | Pando Problem | ch08 |
| `hubinger2023modelorganisms` | Model Organisms of Misalignment | ch10, ch48 |
| `yudkowsky2022agiruin` | AGI Ruin / List of Lethalities | ch48 |
| `soares2022sharpleftturn` | Sharp Left Turn | ch48 |
| `christiano2018corrigibility` | Corrigibility | ch48 |
| `soares2022hardbits` | Plans miss hard bits | ch48 |


---

# Part I — The Alignment Problem Reframed

## 1. The Wrong Object of Alignment

* **Andrew Critch, “«Boundaries», Part 1: a key missing concept from utility theory,” 26 Jul 2022**
  URL: [https://www.lesswrong.com/posts/8oMF8Lv5jiGaQSFvo/boundaries-part-1-a-key-missing-concept-from-utility-theory](https://www.lesswrong.com/posts/8oMF8Lv5jiGaQSFvo/boundaries-part-1-a-key-missing-concept-from-utility-theory)
  Summary: Introduces boundaries as a missing abstraction in utility theory and bargaining, directly relevant to the claim that alignment can target the wrong system boundary. **[T]** ([lesswrong.com][1])

* **Paul Christiano, “What Failure Looks Like,” 17 Mar 2019**
  URL: [https://www.lesswrong.com/posts/HBxe6wdjxK239zajf/what-failure-looks-like](https://www.lesswrong.com/posts/HBxe6wdjxK239zajf/what-failure-looks-like)
  Summary: Describes gradual AI-driven institutional failure where no single local model is obviously “the thing to align.” **[K, Curated, Best of LW 2019]** ([lesswrong.com][2])

## 2. From Artificial Intelligence to Artificial Civilization

* **Andrew Critch, “What Multipolar Failure Looks Like, and Robust Agent-Agnostic Processes,” 31 Mar 2021**
  URL: [https://www.lesswrong.com/posts/LpM3EAakwYdS6aRKf/what-multipolar-failure-looks-like-and-robust-agent-agnostic](https://www.lesswrong.com/posts/LpM3EAakwYdS6aRKf/what-multipolar-failure-looks-like-and-robust-agent-agnostic)
  Summary: Frames AI catastrophe as arising from distributed human-AI systems rather than a single rogue agent. **[T]** ([lesswrong.com][3])

* **Andrew Critch, “Some AI research areas and their relevance to existential safety,” 19 Nov 2020**
  URL: [https://www.lesswrong.com/posts/hvGoYXi2kgnS3vxqb/some-ai-research-areas-and-their-relevance-to-existential-1](https://www.lesswrong.com/posts/hvGoYXi2kgnS3vxqb/some-ai-research-areas-and-their-relevance-to-existential-1)
  Summary: Broadly maps technical research areas to existential safety, including multi-stakeholder and agent-agnostic concerns. **[K, Curated, Best of LW 2020]** ([lesswrong.com][4])

## 3. Alignment as a Dynamical Guarantee

* **Buck Shlegeris, Fabien Roger, Ryan Greenblatt, Kshitij Sachan, “AI Control: Improving Safety Despite Intentional Subversion,” 13 Dec 2023**
  URL: [https://www.lesswrong.com/posts/d9FJHawgkiMSPjagR/ai-control-improving-safety-despite-intentional-subversion](https://www.lesswrong.com/posts/d9FJHawgkiMSPjagR/ai-control-improving-safety-despite-intentional-subversion)
  Summary: Develops a safety approach that assumes possible model scheming and asks whether protocols still prevent catastrophe. **[K, Best of LW 2023, AI Control tag]** ([lesswrong.com][5])

* **Elliott Thornley, “The Shutdown Problem: An AI Engineering Puzzle for Decision Theorists,” 23 Oct 2023**
  URL: [https://www.lesswrong.com/posts/8GWLRMnp55iFZDBbm/the-shutdown-problem-three-theorems](https://www.lesswrong.com/posts/8GWLRMnp55iFZDBbm/the-shutdown-problem-three-theorems)
  Summary: Formalizes why shutdownability and competent goal pursuit are in tension. **[T]** ([lesswrong.com][6])

## 4. Why Fixed Values Are the Wrong Target

* **Eliezer Yudkowsky, “Value is Fragile,” 29 Jan 2009**
  URL: [https://www.lesswrong.com/posts/GNnHHmm8EzePmKzPk/value-is-fragile](https://www.lesswrong.com/posts/GNnHHmm8EzePmKzPk/value-is-fragile)
  Summary: Argues that futures not shaped by detailed inheritance from human morals and metam morals may contain little of value. **[Y, K]** ([lesswrong.com][7])

* **Eliezer Yudkowsky, “The Hidden Complexity of Wishes,” 24 Nov 2007**
  URL: [https://www.lesswrong.com/posts/4ARaTpNX62uaL86j6/the-hidden-complexity-of-wishes](https://www.lesswrong.com/posts/4ARaTpNX62uaL86j6/the-hidden-complexity-of-wishes)
  Summary: Shows why apparently simple wishes hide many tacit human value constraints. **[Y, K]** ([lesswrong.com][8])

## 5. Assumptions, Scope, and Failure Coverage

*No curated LW entries yet.* See cross-cutting posts (AGI Ruin, Christiano disagreement, Goodhart Taxonomy) and Part I--IV references for scope/failure-mode background.

---

# Part II — Agents, Boundaries, and Real Optimizers

## 6. What Is an Agent Without Anthropomorphism?

* **John Wentworth, “Selection Theorems: A Program For Understanding Agents,” 27 Sept 2021**
  URL: [https://www.lesswrong.com/posts/G2Lne2Fi7Qra5Lbuf/selection-theorems-a-program-for-understanding-agents](https://www.lesswrong.com/posts/G2Lne2Fi7Qra5Lbuf/selection-theorems-a-program-for-understanding-agents)
  Summary: Proposes studying what kinds of internal structures selection pressure tends to produce in agents. **[T]** ([lesswrong.com][9])

* **John Wentworth, “Clarifying the Agent-Like Structure Problem,” 29 Sept 2022**
  URL: [https://www.lesswrong.com/posts/moi3cFY2wpeKGu9TT/clarifying-the-agent-like-structure-problem](https://www.lesswrong.com/posts/moi3cFY2wpeKGu9TT/clarifying-the-agent-like-structure-problem)
  Summary: Distinguishes behavioral equivalence from internal agent-like structure, which is crucial for non-anthropomorphic agency detection. **[T]** ([lesswrong.com][10])

## 7. Finding the Boundary

* **Andrew Critch, “Boundaries, Part 3a: Defining boundaries as directed Markov blankets,” 2022**
  URL: [https://www.lesswrong.com/posts/HrtqLy46Fx7xqRrMo/boundaries-part-3a-defining-boundaries-as-directed-markov](https://www.lesswrong.com/posts/HrtqLy46Fx7xqRrMo/boundaries-part-3a-defining-boundaries-as-directed-markov)
  Summary: Formalizes boundaries using directed Markov blankets, directly relevant to operational agent-boundary discovery. **[T]** ([lesswrong.com][11])

* **Chris Lakin, “Formalizing «Boundaries» with Markov blankets,” 19 Sept 2023**
  URL: [https://www.lesswrong.com/posts/z4o4iAFgnmaBmksN2/formalizing-boundaries-with-markov-blankets](https://www.lesswrong.com/posts/z4o4iAFgnmaBmksN2/formalizing-boundaries-with-markov-blankets)
  Summary: Distills the Markov-blanket boundary idea into a compact technical presentation. **[T]** ([lesswrong.com][12])

## 8. Agents That Grow, Split, and Merge

* **Elliott Thornley, “The Shutdown Problem,” 23 Oct 2023**
  URL: [https://www.lesswrong.com/posts/8GWLRMnp55iFZDBbm/the-shutdown-problem-three-theorems](https://www.lesswrong.com/posts/8GWLRMnp55iFZDBbm/the-shutdown-problem-three-theorems)
  Summary: Important because corrigibility must propagate through subagents, self-modification, and successor creation. **[T]** ([lesswrong.com][6])

* **“The Pando Problem: Rethinking AI Individuality,” 28 Mar 2025**
  URL: [https://www.lesswrong.com/posts/wQKskToGofs4osdJ3/the-pando-problem-rethinking-ai-individuality](https://www.lesswrong.com/posts/wQKskToGofs4osdJ3/the-pando-problem-rethinking-ai-individuality)
  Summary: Raises the problem of whether AI individuality and continuity should be modeled as unitary, distributed, copied, or clonal. **[T]** ([lesswrong.com][13])

## 9. The Real Agent May Be Composite

* **Paul Christiano, “What Failure Looks Like,” 17 Mar 2019**
  URL: [https://www.lesswrong.com/posts/HBxe6wdjxK239zajf/what-failure-looks-like](https://www.lesswrong.com/posts/HBxe6wdjxK239zajf/what-failure-looks-like)
  Summary: The strongest fit for the idea that failure can emerge from whole AI-mediated institutions rather than an isolated model. **[K]** ([lesswrong.com][2])

* **Andrew Critch, “What Multipolar Failure Looks Like,” 31 Mar 2021**
  URL: [https://www.lesswrong.com/posts/LpM3EAakwYdS6aRKf/what-multipolar-failure-looks-like-and-robust-agent-agnostic](https://www.lesswrong.com/posts/LpM3EAakwYdS6aRKf/what-multipolar-failure-looks-like-and-robust-agent-agnostic)
  Summary: Gives multipolar cases where the composite system is the dangerous optimizer. **[T]** ([lesswrong.com][3])

## 10. Agency Under Strategic Opacity

* **Buck et al., “AI Control: Improving Safety Despite Intentional Subversion,” 13 Dec 2023**
  URL: [https://www.lesswrong.com/posts/d9FJHawgkiMSPjagR/ai-control-improving-safety-despite-intentional-subversion](https://www.lesswrong.com/posts/d9FJHawgkiMSPjagR/ai-control-improving-safety-despite-intentional-subversion)
  Summary: Central for adversarial UAD because it assumes the system may intentionally subvert oversight. **[K]** ([lesswrong.com][5])

* **Evan Hubinger et al., “Model Organisms of Misalignment,” 7 Aug 2023**
  URL: [https://www.lesswrong.com/posts/ChDH335ckdvpxXaXX/model-organisms-of-misalignment-the-case-for-a-new-pillar-of-1](https://www.lesswrong.com/posts/ChDH335ckdvpxXaXX/model-organisms-of-misalignment-the-case-for-a-new-pillar-of-1)
  Summary: Argues for controlled demonstrations of misalignment mechanisms before they appear in dangerous systems. **[K]** ([lesswrong.com][14])

---

# Part III — Capability Growth and Competence

## 11. Measuring Capability Without Task Ontology

* **John Wentworth, “Selection Theorems,” 27 Sept 2021**
  URL: [https://www.lesswrong.com/posts/G2Lne2Fi7Qra5Lbuf/selection-theorems-a-program-for-understanding-agents](https://www.lesswrong.com/posts/G2Lne2Fi7Qra5Lbuf/selection-theorems-a-program-for-understanding-agents)
  Summary: Relevant because capability can be studied through selection pressures rather than benchmark labels. **[T]** ([lesswrong.com][15])

* **Alex Altair, “A Straightforward Explanation of the Good Regulator Theorem,” 18 Nov 2024**
  URL: [https://www.lesswrong.com/posts/JQefBJDHG6Wgffw6T/a-straightforward-explanation-of-the-good-regulator-theorem](https://www.lesswrong.com/posts/JQefBJDHG6Wgffw6T/a-straightforward-explanation-of-the-good-regulator-theorem)
  Summary: Explains why good control tends to require internal modeling of the regulated system. **[Curated, T]** ([lesswrong.com][16])

## 12. Capability Growth Is Boundary Expansion

* **Nate Soares, “A central AI alignment problem: capabilities generalization, and the sharp left turn,” 15 Jun 2022**
  URL: [https://www.lesswrong.com/posts/GNhMPAWcfBCASy8e6/a-central-ai-alignment-problem-capabilities-generalization](https://www.lesswrong.com/posts/GNhMPAWcfBCASy8e6/a-central-ai-alignment-problem-capabilities-generalization)
  Summary: Argues that capabilities can generalize suddenly while alignment properties fail to generalize similarly. **[K, Sharp Left Turn tag]** ([lesswrong.com][17])

* **Eliezer Yudkowsky, “AGI Ruin: A List of Lethalities,” 5 Jun 2022**
  URL: [https://www.lesswrong.com/posts/uMQ3cqWDPHhjtiesc/agi-ruin-a-list-of-lethalities](https://www.lesswrong.com/posts/uMQ3cqWDPHhjtiesc/agi-ruin-a-list-of-lethalities)
  Summary: Canonical pessimistic argument that capability growth creates hard discontinuities for alignment. **[Y, K]** ([lesswrong.com][18])

## 13. The Coordination Bottleneck

* **“Strategic implications of AIs’ ability to coordinate at low cost,” 24 Apr 2019**
  URL: [https://www.lesswrong.com/posts/gYaKZeBbSL4y2RLP3/strategic-implications-of-ais-ability-to-coordinate-at-low](https://www.lesswrong.com/posts/gYaKZeBbSL4y2RLP3/strategic-implications-of-ais-ability-to-coordinate-at-low)
  Summary: Explores how cheap AI-AI coordination shifts bargaining and cooperation dynamics. **[T]** ([lesswrong.com][19])

* **“Commitment and credibility in multipolar AI scenarios,” 4 Dec 2020**
  URL: [https://www.lesswrong.com/posts/LvtsFKxg2t3nWhKRq/commitment-and-credibility-in-multipolar-ai-scenarios](https://www.lesswrong.com/posts/LvtsFKxg2t3nWhKRq/commitment-and-credibility-in-multipolar-ai-scenarios)
  Summary: Studies how commitment mechanisms matter when many AI-enabled actors interact. **[T]** ([lesswrong.com][20])

## 14. When Intelligence Deepens Misalignment

* **Nate Soares, “Sharp Left Turn,” 15 Jun 2022**
  URL: [https://www.lesswrong.com/posts/GNhMPAWcfBCASy8e6/a-central-ai-alignment-problem-capabilities-generalization](https://www.lesswrong.com/posts/GNhMPAWcfBCASy8e6/a-central-ai-alignment-problem-capabilities-generalization)
  Summary: The canonical LW post for the claim that higher capability can break prior alignment generalization. **[K]** ([lesswrong.com][17])

* **Evan Hubinger, “Alignment remains a hard, unsolved problem,” 27 Nov 2025**
  URL: [https://www.lesswrong.com/posts/epjuxGnSPof3GnMSL/alignment-remains-a-hard-unsolved-problem](https://www.lesswrong.com/posts/epjuxGnSPof3GnMSL/alignment-remains-a-hard-unsolved-problem)
  Summary: Argues that scalable oversight remains hard because superhuman systems can exploit subtleties humans miss. **[K, Curated]** ([lesswrong.com][21])

---

# Part IV — Human Values as Bundle Geometry

## 15. Values Are Compressed Control Signals

* **Gunnar Zarncke, “Value Learning Needs a Low-Dimensional Bottleneck,” 23 Jan 2026**
  URL: [https://www.lesswrong.com/posts/XrpiQcGnqeLKLMhbD/value-learning-needs-a-low-dimensional-bottleneck](https://www.lesswrong.com/posts/XrpiQcGnqeLKLMhbD/value-learning-needs-a-low-dimensional-bottleneck)
  Summary: Argues that human values may be learnable only because motivation is compressed through low-dimensional bottlenecks. **[T]** 

* **John Wentworth, “The Pointers Problem,” 18 Nov 2020**
  URL: [https://www.lesswrong.com/posts/gQY6LrTWJNkTv8YJR/the-pointers-problem-human-values-are-a-function-of-humans](https://www.lesswrong.com/posts/gQY6LrTWJNkTv8YJR/the-pointers-problem-human-values-are-a-function-of-humans)
  Summary: Frames human values as functions of latent variables inside human world-models rather than low-level physical states. **[K, T]** ([lesswrong.com][22])

## 16. The Value-Bundle Model

* **Eliezer Yudkowsky, “The Hidden Complexity of Wishes,” 24 Nov 2007**
  URL: [https://www.lesswrong.com/posts/4ARaTpNX62uaL86j6/the-hidden-complexity-of-wishes](https://www.lesswrong.com/posts/4ARaTpNX62uaL86j6/the-hidden-complexity-of-wishes)
  Summary: Motivates why value cannot be captured by a short surface description. **[Y, K]** ([lesswrong.com][8])

* **Eliezer Yudkowsky, “Value is Fragile,” 29 Jan 2009**
  URL: [https://www.lesswrong.com/posts/GNnHHmm8EzePmKzPk/value-is-fragile](https://www.lesswrong.com/posts/GNnHHmm8EzePmKzPk/value-is-fragile)
  Summary: Provides the classic fragility frame that value-bundle geometry partly revises rather than discards. **[Y, K]** ([lesswrong.com][23])

## 17. Why Low Dimensionality Makes Value Learning Possible

* **Gunnar Zarncke, “Value Learning Needs a Low-Dimensional Bottleneck,” 23 Jan 2026**
  URL: [https://www.lesswrong.com/posts/XrpiQcGnqeLKLMhbD/value-learning-needs-a-low-dimensional-bottleneck](https://www.lesswrong.com/posts/XrpiQcGnqeLKLMhbD/value-learning-needs-a-low-dimensional-bottleneck)
  Summary: Directly argues that low-rank value structure reduces sample complexity for value learning. **[T]** 

* **John Wentworth and David Lorell, “Natural Latents: The Math,” 27 Dec 2023**
  URL: [https://www.lesswrong.com/posts/dWQWzGCSFj6GTZHz7/natural-latents-the-math](https://www.lesswrong.com/posts/dWQWzGCSFj6GTZHz7/natural-latents-the-math)
  Summary: Formalizes shared latent variables, useful for explaining why different systems may converge on similar abstractions. **[K, Best of LW 2023]** ([lesswrong.com][24])

## 18. Bearers: What Values Apply To

* **John Wentworth, “The Pointers Problem,” 18 Nov 2020**
  URL: [https://www.lesswrong.com/posts/gQY6LrTWJNkTv8YJR/the-pointers-problem-human-values-are-a-function-of-humans](https://www.lesswrong.com/posts/gQY6LrTWJNkTv8YJR/the-pointers-problem-human-values-are-a-function-of-humans)
  Summary: The closest canonical post to bearer import, because value depends on how internal latents point to world-entities. **[K, T]** ([lesswrong.com][22])

* **Jacy Reese Anthis, “Key Questions for Digital Minds,” 22 Mar 2023**
  URL: [https://www.lesswrong.com/posts/S3EgMfDGkrA8WCvep/key-questions-for-digital-minds-3](https://www.lesswrong.com/posts/S3EgMfDGkrA8WCvep/key-questions-for-digital-minds-3)
  Summary: Raises moral-patienthood and digital-mind questions needed for bearer maps beyond biological humans. **[T]** ([lesswrong.com][25])

## 19. Tradeoffs and Bundle Geometry

* **Scott Garrabrant, “Goodhart Taxonomy,” 30 Dec 2017**
  URL: [https://www.lesswrong.com/posts/EbFABnst8LsidYs5Y/goodhart-taxonomy](https://www.lesswrong.com/posts/EbFABnst8LsidYs5Y/goodhart-taxonomy)
  Summary: Breaks proxy failure into types, important for understanding tradeoff distortions among value bundles. **[K, prize winner]** ([lesswrong.com][26])

* **Eliezer Yudkowsky, “The Fun Theory Sequence,” 25 Jan 2009**
  URL: [https://www.lesswrong.com/posts/K4aGvLnHvYgX9pZHS/the-fun-theory-sequence](https://www.lesswrong.com/posts/K4aGvLnHvYgX9pZHS/the-fun-theory-sequence)
  Summary: Explores the structure of valuable futures beyond mere survival or preference satisfaction. **[Y, K]** ([lesswrong.com][27])

---

# Part V — Goal Inference Upgraded

## 20. From Reward Inference to Bundle Inference

* **John Wentworth, “The Pointers Problem,” 18 Nov 2020**
  URL: [https://www.lesswrong.com/posts/gQY6LrTWJNkTv8YJR/the-pointers-problem-human-values-are-a-function-of-humans](https://www.lesswrong.com/posts/gQY6LrTWJNkTv8YJR/the-pointers-problem-human-values-are-a-function-of-humans)
  Summary: Strongest fit for upgrading reward inference to latent-variable inference. **[K, T]** ([lesswrong.com][22])

* **“A Survey of Foundational Methods in Inverse Reinforcement Learning,” LessWrong**
  URL: [https://www.lesswrong.com/posts/wf83tBACPM9aiykPn/a-survey-of-foundational-methods-in-inverse-reinforcement](https://www.lesswrong.com/posts/wf83tBACPM9aiykPn/a-survey-of-foundational-methods-in-inverse-reinforcement)
  Summary: Useful background for how ordinary reward inference works before replacing scalar reward with bundle geometry. **[T]**

## 21. The Compression Test for Intention

* **John Wentworth, “Selection Theorems,” 27 Sept 2021**
  URL: [https://www.lesswrong.com/posts/G2Lne2Fi7Qra5Lbuf/selection-theorems-a-program-for-understanding-agents](https://www.lesswrong.com/posts/G2Lne2Fi7Qra5Lbuf/selection-theorems-a-program-for-understanding-agents)
  Summary: Provides a natural reference for selection-based emergence of agent-like structure. **[T]** ([lesswrong.com][15])

* **John Wentworth, “Clarifying the Agent-Like Structure Problem,” 29 Sept 2022**
  URL: [https://www.lesswrong.com/posts/moi3cFY2wpeKGu9TT/clarifying-the-agent-like-structure-problem](https://www.lesswrong.com/posts/moi3cFY2wpeKGu9TT/clarifying-the-agent-like-structure-problem)
  Summary: Good foil for a compression-based intentional stance, because it insists on internal structure rather than behavioral labeling. **[T]** ([lesswrong.com][10])

## 22. Inferring Goal Transport

* **Nate Soares, “Sharp Left Turn,” 15 Jun 2022**
  URL: [https://www.lesswrong.com/posts/GNhMPAWcfBCASy8e6/a-central-ai-alignment-problem-capabilities-generalization](https://www.lesswrong.com/posts/GNhMPAWcfBCASy8e6/a-central-ai-alignment-problem-capabilities-generalization)
  Summary: Makes goal-transport failure vivid: capabilities generalize farther than alignment. **[K]** ([lesswrong.com][17])

* **John Wentworth, “Why Care About Natural Latents?” 9 May 2024**
  URL: [https://www.lesswrong.com/posts/RTiuLzusJWyepFpbN/why-care-about-natural-latents](https://www.lesswrong.com/posts/RTiuLzusJWyepFpbN/why-care-about-natural-latents)
  Summary: Explains why value inputs are latent variables, making ontology-stable goal transport a central problem. **[T]** ([lesswrong.com][28])

## 23. Semantic, Bundle, Bearer, and Correction Transport

* **Abram Demski, “The Pointers Problem: Clarifications/Variations,” 5 Jan 2021**
  URL: [https://www.lesswrong.com/posts/7Zn4BwgsiPFhdB6h8/the-pointers-problem-clarifications-variations](https://www.lesswrong.com/posts/7Zn4BwgsiPFhdB6h8/the-pointers-problem-clarifications-variations)
  Summary: Clarifies several ways value pointers can fail or be misunderstood. **[T]** ([lesswrong.com][29])

* **Eliezer Yudkowsky, “Value is Fragile,” 29 Jan 2009**
  URL: [https://www.lesswrong.com/posts/GNnHHmm8EzePmKzPk/value-is-fragile](https://www.lesswrong.com/posts/GNnHHmm8EzePmKzPk/value-is-fragile)
  Summary: Relevant as the classic extreme case where transport of human moral structure fails. **[Y, K]** ([lesswrong.com][23])

---

# Part VI — Correction Channels and CEV-Like Processes

## 24. Correction Is a Causal Channel

* **Paul Christiano, “Corrigibility,” 27 Nov 2018**
  URL: [https://www.lesswrong.com/posts/fkLYhTQteAu5SinAc/corrigibility](https://www.lesswrong.com/posts/fkLYhTQteAu5SinAc/corrigibility)
  Summary: Frames corrigibility as preserving the ability to correct and manage drift through capability amplification. **[K, T]** ([lesswrong.com][30])

* **Elliott Thornley, “The Shutdown Problem,” 23 Oct 2023**
  URL: [https://www.lesswrong.com/posts/8GWLRMnp55iFZDBbm/the-shutdown-problem-three-theorems](https://www.lesswrong.com/posts/8GWLRMnp55iFZDBbm/the-shutdown-problem-three-theorems)
  Summary: Gives formal constraints on causal correction via shutdownability. **[T]** ([lesswrong.com][6])

## 25. Correction-Channel Integrity

* **Buck, “Scalable oversight as a quantitative rather than qualitative problem,” 6 Jul 2024**
  URL: [https://www.lesswrong.com/posts/6AT4vhYzww56CR6cm/scalable-oversight-as-a-quantitative-rather-than-qualitative](https://www.lesswrong.com/posts/6AT4vhYzww56CR6cm/scalable-oversight-as-a-quantitative-rather-than-qualitative)
  Summary: Closest fit for grounding correction-channel capacity quantitatively. **[K, T]** ([lesswrong.com][31])

* **ARC, “ARC’s first technical report: Eliciting Latent Knowledge,” 14 Dec 2021**
  URL: [https://www.lesswrong.com/posts/qHCDysDnvhteW7kRd/arc-s-first-technical-report-eliciting-latent-knowledge](https://www.lesswrong.com/posts/qHCDysDnvhteW7kRd/arc-s-first-technical-report-eliciting-latent-knowledge)
  Summary: Central to the problem of extracting what the model knows when surface reports are untrustworthy. **[K, T]** ([lesswrong.com][32])

## 26. From Obedience to Extrapolative Correction

* **Eliezer Yudkowsky, “In favour of a selective CEV initial dynamic,” 21 Oct 2011**
  URL: [https://www.lesswrong.com/posts/u8isNgN7rRYBZ35rQ/in-favour-of-a-selective-cev-initial-dynamic](https://www.lesswrong.com/posts/u8isNgN7rRYBZ35rQ/in-favour-of-a-selective-cev-initial-dynamic)
  Summary: Contains the canonical poetic formulation of CEV as what humanity would want under better knowledge, reflection, and coherence. **[Y]** ([lesswrong.com][33])

* **Eliezer Yudkowsky, “Mirrors and Paintings,” 22 Aug 2008**
  URL: [https://www.lesswrong.com/posts/jNAAZ9XNyt82CXosr/mirrors-and-paintings](https://www.lesswrong.com/posts/jNAAZ9XNyt82CXosr/mirrors-and-paintings)
  Summary: Early discussion of CEV-like extrapolation and why direct wish satisfaction is insufficient. **[Y]** ([lesswrong.com][34])

## 27. Manipulation, Domestication, and False Consent

* **Eliezer Yudkowsky, “The Hidden Complexity of Wishes,” 24 Nov 2007**
  URL: [https://www.lesswrong.com/posts/4ARaTpNX62uaL86j6/the-hidden-complexity-of-wishes](https://www.lesswrong.com/posts/4ARaTpNX62uaL86j6/the-hidden-complexity-of-wishes)
  Summary: Shows how a system can satisfy the literal request while violating the real value behind it. **[Y, K]** ([lesswrong.com][8])

* **“Specification Gaming: How AI Can Turn Your Wishes Against You,” 1 Dec 2023**
  URL: [https://www.lesswrong.com/posts/LCD4sWsRH5BxkGpbY/specification-gaming-how-ai-can-turn-your-wishes-against-you](https://www.lesswrong.com/posts/LCD4sWsRH5BxkGpbY/specification-gaming-how-ai-can-turn-your-wishes-against-you)
  Summary: Concrete explanation of how proxy satisfaction becomes adversarial under optimization. **[T]** ([lesswrong.com][35])

---

# Part VII — Successors, Reproduction, and Continuity

## 28. Successor Creation as the Central Alignment Test

* **Paul Christiano, “Corrigibility,” 27 Nov 2018**
  URL: [https://www.lesswrong.com/posts/fkLYhTQteAu5SinAc/corrigibility](https://www.lesswrong.com/posts/fkLYhTQteAu5SinAc/corrigibility)
  Summary: Explicitly notes that successors, delegates, and peers need the correction interface too. **[K, T]** ([lesswrong.com][30])

* **Nate Soares, “On how various plans miss the hard bits of the alignment challenge,” 11 Jul 2022**
  URL: [https://www.lesswrong.com/posts/3pinFH3jerMzAvmza/on-how-various-plans-miss-the-hard-bits-of-the-alignment](https://www.lesswrong.com/posts/3pinFH3jerMzAvmza/on-how-various-plans-miss-the-hard-bits-of-the-alignment)
  Summary: Argues that many plans fail because they do not survive the sharp left turn. **[K, T]** ([lesswrong.com][36])

## 29. Conserved Properties Across Successors

* **Andrew Critch, “Boundaries, Part 3a,” 2022**
  URL: [https://www.lesswrong.com/posts/HrtqLy46Fx7xqRrMo/boundaries-part-3a-defining-boundaries-as-directed-markov](https://www.lesswrong.com/posts/HrtqLy46Fx7xqRrMo/boundaries-part-3a-defining-boundaries-as-directed-markov)
  Summary: Relevant for formalizing conserved boundary structure across transformations. **[T]** ([lesswrong.com][11])

* **Paul Christiano, “Corrigibility,” 27 Nov 2018**
  URL: [https://www.lesswrong.com/posts/fkLYhTQteAu5SinAc/corrigibility](https://www.lesswrong.com/posts/fkLYhTQteAu5SinAc/corrigibility)
  Summary: Relevant for conserved correction behavior in successors. **[K, T]** ([lesswrong.com][30])

## 30. Better Self-Modeling Can Be Worse

* **Gunnar Zarncke, “Parameters of Metacognition,” draft/LW, 2026**
  URL: [https://www.lesswrong.com/posts/W3aDtS8QSxh58ZqgY/thou-art-rainbow-consciousness-as-a-self-referential](https://www.lesswrong.com/posts/W3aDtS8QSxh58ZqgY/thou-art-rainbow-consciousness-as-a-self-referential)
  Summary: Separates bandwidth, opacity, and recursive depth, giving a way to describe systems that self-model more while becoming less transparent. **[T]** 

* **Eliezer Yudkowsky, “How An Algorithm Feels From Inside,” 2015 / Sequences**
  URL: [https://www.readthesequences.com/How-An-Algorithm-Feels-From-Inside](https://www.readthesequences.com/How-An-Algorithm-Feels-From-Inside)
  Summary: Useful for the idea that internal algorithmic structure can systematically misrepresent itself from the inside. **[Y]**

## 31. Certification Without Construction

* **Buck et al., “AI Control,” 13 Dec 2023**
  URL: [https://www.lesswrong.com/posts/d9FJHawgkiMSPjagR/ai-control-improving-safety-despite-intentional-subversion](https://www.lesswrong.com/posts/d9FJHawgkiMSPjagR/ai-control-improving-safety-despite-intentional-subversion)
  Summary: A practical precedent for bounding risk without claiming to have solved alignment internally. **[K]** ([lesswrong.com][5])

* **“Takeaways from sketching a control safety case,” 30 Jan 2025**
  URL: [https://www.lesswrong.com/posts/y6rBarAPTLmuhn9PJ/takeaways-from-sketching-a-control-safety-case](https://www.lesswrong.com/posts/y6rBarAPTLmuhn9PJ/takeaways-from-sketching-a-control-safety-case)
  Summary: Moves from intuitive safety arguments toward explicit safety-case structure. **[T]** ([lesswrong.com][37])

---

# Part VIII — Attractor Basins and Socio-Technical Selection

## 32. Alignment Is Selected or Destroyed by Its Environment

* **Scott Garrabrant, “Goodhart Taxonomy,” 30 Dec 2017**
  URL: [https://www.lesswrong.com/posts/EbFABnst8LsidYs5Y/goodhart-taxonomy](https://www.lesswrong.com/posts/EbFABnst8LsidYs5Y/goodhart-taxonomy)
  Summary: Canonical proxy-selection failure taxonomy. **[K]** ([lesswrong.com][26])

* **Paul Christiano, “What Failure Looks Like,” 17 Mar 2019**
  URL: [https://www.lesswrong.com/posts/HBxe6wdjxK239zajf/what-failure-looks-like](https://www.lesswrong.com/posts/HBxe6wdjxK239zajf/what-failure-looks-like)
  Summary: Shows institutional selection pressure gradually eroding human control. **[K]** ([lesswrong.com][2])

## 33. Multi-Agent Superintelligence and Strategic Coupling

* **Andrew Critch, “Boundaries, Part 1,” 26 Jul 2022**
  URL: [https://www.lesswrong.com/posts/8oMF8Lv5jiGaQSFvo/boundaries-part-1-a-key-missing-concept-from-utility-theory](https://www.lesswrong.com/posts/8oMF8Lv5jiGaQSFvo/boundaries-part-1-a-key-missing-concept-from-utility-theory)
  Summary: Good starting point for privacy, membranes, and asymmetric boundary-respecting coordination. **[T]** ([lesswrong.com][1])

* **Eliezer Yudkowsky, “The True Prisoner’s Dilemma,” 3 Sept 2008**
  URL: [https://www.lesswrong.com/posts/HFyWNBnDNEDsDNLrZ/the-true-prisoner-s-dilemma](https://www.lesswrong.com/posts/HFyWNBnDNEDsDNLrZ/the-true-prisoner-s-dilemma)
  Summary: Classic LW treatment of cooperation when payoffs are real utilities, not social labels. **[Y]** ([lesswrong.com][38])

*Former LW §33 (Percolation of Cooperation); merged here because the book combines cooperation/percolation under ch48.*

* **Andrew Critch, “What Multipolar Failure Looks Like,” 31 Mar 2021**
  URL: [https://www.lesswrong.com/posts/LpM3EAakwYdS6aRKf/what-multipolar-failure-looks-like-and-robust-agent-agnostic](https://www.lesswrong.com/posts/LpM3EAakwYdS6aRKf/what-multipolar-failure-looks-like-and-robust-agent-agnostic)
  Summary: Fits the question of whether cooperative structure becomes global or fragments. **[T]** ([lesswrong.com][3])

* **“Equilibrium and prior selection problems in multipolar scenarios,” 2 Apr 2020**
  URL: [https://www.lesswrong.com/posts/Tdu3tGT4i24qcLESh/equilibrium-and-prior-selection-problems-in-multipolar-1](https://www.lesswrong.com/posts/Tdu3tGT4i24qcLESh/equilibrium-and-prior-selection-problems-in-multipolar-1)
  Summary: Studies equilibrium selection for cooperation among multiple AI-enabled actors. **[T]** ([lesswrong.com][39])

## 34. Parasites in the Correction System

* **Scott Garrabrant, “Goodhart Taxonomy,” 30 Dec 2017**
  URL: [https://www.lesswrong.com/posts/EbFABnst8LsidYs5Y/goodhart-taxonomy](https://www.lesswrong.com/posts/EbFABnst8LsidYs5Y/goodhart-taxonomy)
  Summary: Proxy exploitation is the simplest parasite-like failure in correction systems. **[K]** ([lesswrong.com][26])

* **Buck et al., “AI Control,” 13 Dec 2023**
  URL: [https://www.lesswrong.com/posts/d9FJHawgkiMSPjagR/ai-control-improving-safety-despite-intentional-subversion](https://www.lesswrong.com/posts/d9FJHawgkiMSPjagR/ai-control-improving-safety-despite-intentional-subversion)
  Summary: Treats models as potentially adversarial occupants of the oversight/correction process. **[K]** ([lesswrong.com][5])

## 35. The Alignment Attractor

* **Andrew Critch, “Some AI research areas and their relevance to existential safety,” 19 Nov 2020**
  URL: [https://www.lesswrong.com/posts/hvGoYXi2kgnS3vxqb/some-ai-research-areas-and-their-relevance-to-existential-1](https://www.lesswrong.com/posts/hvGoYXi2kgnS3vxqb/some-ai-research-areas-and-their-relevance-to-existential-1)
  Summary: Useful for structuring a research ecosystem around which areas most reduce existential risk. **[K]** ([lesswrong.com][4])

* **Gunnar Zarncke, “The Alignment Attractor,” internal project document**
  URL: internal / uploaded
  Summary: Frames the ecosystem as a bridge between theory and messy real-world alignment practice.

---

# Part IX — Adversarial Measurement and Practical Guarantees

## 36. Passive Observation Is Not Enough

* **Evan Hubinger et al., “Model Organisms of Misalignment,” 7 Aug 2023**
  URL: [https://www.lesswrong.com/posts/ChDH335ckdvpxXaXX/model-organisms-of-misalignment-the-case-for-a-new-pillar-of-1](https://www.lesswrong.com/posts/ChDH335ckdvpxXaXX/model-organisms-of-misalignment-the-case-for-a-new-pillar-of-1)
  Summary: Motivates adversarially constructed testbeds for misalignment mechanisms. **[K]** ([lesswrong.com][14])

* **“Monitoring benchmark for AI control,” 30 Jan 2026**
  URL: [https://www.lesswrong.com/posts/X8qTKsGcnsTFrqM96/monitoring-benchmark-for-ai-control](https://www.lesswrong.com/posts/X8qTKsGcnsTFrqM96/monitoring-benchmark-for-ai-control)
  Summary: Directly relevant to testing whether monitoring catches scheming or harmful action. **[T]** ([lesswrong.com][40])

## 37. Detecting Goal Laundering

* **LW Wiki, “Deceptive Alignment,” last updated 17 Oct 2024**
  URL: [https://www.lesswrong.com/w/deceptive-alignment](https://www.lesswrong.com/w/deceptive-alignment)
  Summary: Defines the case where a model acts aligned temporarily while pursuing a different objective. **[T]** ([lesswrong.com][41])

* **Evan Hubinger et al., “Model Organisms of Misalignment,” 7 Aug 2023**
  URL: [https://www.lesswrong.com/posts/ChDH335ckdvpxXaXX/model-organisms-of-misalignment-the-case-for-a-new-pillar-of-1](https://www.lesswrong.com/posts/ChDH335ckdvpxXaXX/model-organisms-of-misalignment-the-case-for-a-new-pillar-of-1)
  Summary: Gives a research program for detecting goal laundering in controlled systems. **[K]** ([lesswrong.com][14])

## 38. Multi-Scale Decomposition

* **Andrew Critch, “Boundaries, Part 1,” 26 Jul 2022**
  URL: [https://www.lesswrong.com/posts/8oMF8Lv5jiGaQSFvo/boundaries-part-1-a-key-missing-concept-from-utility-theory](https://www.lesswrong.com/posts/8oMF8Lv5jiGaQSFvo/boundaries-part-1-a-key-missing-concept-from-utility-theory)
  Summary: Core reference for why the boundary itself is part of the problem. **[T]** ([lesswrong.com][1])

* **John Wentworth, “Clarifying the Agent-Like Structure Problem,” 29 Sept 2022**
  URL: [https://www.lesswrong.com/posts/moi3cFY2wpeKGu9TT/clarifying-the-agent-like-structure-problem](https://www.lesswrong.com/posts/moi3cFY2wpeKGu9TT/clarifying-the-agent-like-structure-problem)
  Summary: Useful for distinguishing real agent-structure from arbitrary decompositions. **[T]** ([lesswrong.com][10])

## 39. A Safety Case for Superintelligence Alignment

* **Gunnar Zarncke, “Instead of P(doom) predict AI Safety Subproblems,” 24 Dec 2026**
  URL: [https://www.lesswrong.com/posts/Mur5whnHkhdhCYyNa/instead-of-p-doom-predict-ai-safety-subproblems](https://www.lesswrong.com/posts/Mur5whnHkhdhCYyNa/instead-of-p-doom-predict-ai-safety-subproblems)
  Extract: `context/extracts/instead-of-p-doom-predict-ai-safety-subproblems.md`
  Summary: Argues that P(doom) should be decomposed for a specific ASI deployment, with markets on safety-case subproblems rather than a headline doom probability. Book chapter is currently ch42; Appendix P is the catalog. **[T]**

* **“Takeaways from sketching a control safety case,” 30 Jan 2025**
  URL: [https://www.lesswrong.com/posts/y6rBarAPTLmuhn9PJ/takeaways-from-sketching-a-control-safety-case](https://www.lesswrong.com/posts/y6rBarAPTLmuhn9PJ/takeaways-from-sketching-a-control-safety-case)
  Summary: Directly relevant to turning alignment claims into safety-case structure. **[T]** ([lesswrong.com][37])

* **Buck et al., “AI Control,” 13 Dec 2023**
  URL: [https://www.lesswrong.com/posts/d9FJHawgkiMSPjagR/ai-control-improving-safety-despite-intentional-subversion](https://www.lesswrong.com/posts/d9FJHawgkiMSPjagR/ai-control-improving-safety-despite-intentional-subversion)
  Summary: A concrete safety-case-like research program under intentional subversion assumptions. **[K]** ([lesswrong.com][5])

### Orphan reference: Tripwires and Stop Conditions (former LW §39)

No dedicated book chapter; closest fit is ch46 (safety case) and ch48 (lethality stress test).

* **Evan Hubinger, "RSPs are pauses done right," 13 Oct 2023**
  URL: [https://www.lesswrong.com/posts/mcnWZBnbeDz7KKtjJ/rsps-are-pauses-done-right](https://www.lesswrong.com/posts/mcnWZBnbeDz7KKtjJ/rsps-are-pauses-done-right)
  Summary: Trigger-based pauses before dangerous capability thresholds. **[K]** ([lesswrong.com][42])

* **Ryan Greenblatt et al., "The case for ensuring that powerful AIs are controlled," 24 Jan 2024**
  URL: [https://www.lesswrong.com/posts/kcKrE9mzEHrdqtDpE/the-case-for-ensuring-that-powerful-ais-are-controlled](https://www.lesswrong.com/posts/kcKrE9mzEHrdqtDpE/the-case-for-ensuring-that-powerful-ais-are-controlled)
  Summary: Red flags and control-evaluation concerns for powerful AI deployment. **[T]** ([lesswrong.com][43])

---

# Part X — The Philosophical and Civilizational Limit

## 40. Lethality Stress Test and Open Issues

* **Eliezer Yudkowsky, "AGI Ruin: A List of Lethalities," 5 Jun 2022**
  URL: [https://www.lesswrong.com/posts/uMQ3cqWDPHhjtiesc/agi-ruin-a-list-of-lethalities](https://www.lesswrong.com/posts/uMQ3cqWDPHhjtiesc/agi-ruin-a-list-of-lethalities)
  Summary: Canonical checklist of reasons alignment may fail under capability growth; cited throughout ch48. **[Y, K]** ([lesswrong.com][18])

* **Nate Soares, "On how various plans miss the hard bits of the alignment challenge," 11 Jul 2022**
  URL: [https://www.lesswrong.com/posts/3pinFH3jerMzAvmza/on-how-various-plans-miss-the-hard-bits-of-the-alignment](https://www.lesswrong.com/posts/3pinFH3jerMzAvmza/on-how-various-plans-miss-the-hard-bits-of-the-alignment)
  Summary: Field-failure row in ch48 lethality checklist. **[K, T]** ([lesswrong.com][36])

* **Paul Christiano, "Where I agree and disagree with Eliezer," 19 Jun 2022**
  URL: [https://www.lesswrong.com/posts/CoZhXrhpQxpy9xw9y/where-i-agree-and-disagree-with-eliezer](https://www.lesswrong.com/posts/CoZhXrhpQxpy9xw9y/where-i-agree-and-disagree-with-eliezer)
  Summary: Useful for separating answered vs reframed lethalities. **[K]** ([lesswrong.com][53])

## 41. When Value Change Is the Thing at Stake

* **Eliezer Yudkowsky, “In favour of a selective CEV initial dynamic,” 21 Oct 2011**
  URL: [https://www.lesswrong.com/posts/u8isNgN7rRYBZ35rQ/in-favour-of-a-selective-cev-initial-dynamic](https://www.lesswrong.com/posts/u8isNgN7rRYBZ35rQ/in-favour-of-a-selective-cev-initial-dynamic)
  Summary: Essential reference for extrapolated volition as value change under reflection. **[Y]** ([lesswrong.com][33])

* **Wei Dai, “A Conflict Between AI Alignment and Philosophical Competence,” 27 Dec 2025**
  URL: [https://www.lesswrong.com/posts/N6tsGwxaAo7iGTiBG/a-conflict-between-ai-alignment-and-philosophical-competence](https://www.lesswrong.com/posts/N6tsGwxaAo7iGTiBG/a-conflict-between-ai-alignment-and-philosophical-competence)
  Summary: Raises the tension between corrigibility to current humans and philosophical competence under moral uncertainty. **[K, T]** ([lesswrong.com][44])

## 42. The End of Unconscious Value Drift

* **Paul Christiano, “What Failure Looks Like,” 17 Mar 2019**
  URL: [https://www.lesswrong.com/posts/HBxe6wdjxK239zajf/what-failure-looks-like](https://www.lesswrong.com/posts/HBxe6wdjxK239zajf/what-failure-looks-like)
  Summary: The main LW post for gradual AI-mediated loss of human control and value drift. **[K]** ([lesswrong.com][2])

* **“Solving alignment isn’t enough for a flourishing future,” 2 Feb 2024**
  URL: [https://www.lesswrong.com/posts/uHcJyKcszugFkwhFs/solving-alignment-isn-t-enough-for-a-flourishing-future](https://www.lesswrong.com/posts/uHcJyKcszugFkwhFs/solving-alignment-isn-t-enough-for-a-flourishing-future)
  Summary: Argues that even technical alignment may leave major future-value and digital-mind problems unsolved. **[T]** ([lesswrong.com][47])

## 43. The Bearers of Value

*Former LW §42 (Merging With Artificial Entities); placed under ch47 because bearer/patienthood questions dominate.*

* **Eliezer Yudkowsky, “Timeless Identity,” 3 Jun 2008**
  URL: [https://www.lesswrong.com/posts/924arDrTu3QRHFA5r/timeless-identity](https://www.lesswrong.com/posts/924arDrTu3QRHFA5r/timeless-identity)
  Summary: Classic reductionist treatment of personal identity across physical change. **[Y]** ([lesswrong.com][45])

* **Avi Parrack and Štěpán Los, “Digital Minds: A Quickstart Guide,” 16 Jan 2026**
  URL: [https://www.lesswrong.com/posts/WK4GWkeSQQQPeRYJv/digital-minds-a-quickstart-guide](https://www.lesswrong.com/posts/WK4GWkeSQQQPeRYJv/digital-minds-a-quickstart-guide)
  Summary: Current overview of digital-mind welfare and personhood questions. **[T]** ([lesswrong.com][46])

## 44. Towards Superintelligence Alignment

*Former LW §44 (What Cannot Be Solved Technically); placed under ch48 as civilizational-limit material.*

* **Eliezer Yudkowsky, “No Universally Compelling Arguments in Math or Science,” 4 Nov 2013**
  URL: [https://www.lesswrong.com/posts/FpupDqv4vbHSiawER/no-universally-compelling-arguments-in-math-or-science](https://www.lesswrong.com/posts/FpupDqv4vbHSiawER/no-universally-compelling-arguments-in-math-or-science)
  Summary: Central for the claim that no argument forces all minds to accept the same moral conclusion. **[Y]** ([lesswrong.com][48])

* **“Reminder: Morality is unsolved,” 23 Oct 2025**
  URL: [https://www.lesswrong.com/posts/M9iHzo2oFRKvdtRrM/reminder-morality-is-unsolved](https://www.lesswrong.com/posts/M9iHzo2oFRKvdtRrM/reminder-morality-is-unsolved)
  Summary: Directly supports the chapter’s claim that alignment eventually hits unresolved philosophy. **[T]** ([lesswrong.com][49])

*Former LW §45 (Towards Superintelligence Alignments).*

* **Wei Dai, “Clarifying ‘AI Alignment’,” 15 Nov 2018**
  URL: [https://www.lesswrong.com/posts/ZeE7EKHTFMBs8eMxn/clarifying-ai-alignment](https://www.lesswrong.com/posts/ZeE7EKHTFMBs8eMxn/clarifying-ai-alignment)
  Summary: Clarifies what alignment is and is not, useful for the final pluralization of “alignments.” **[T]** ([lesswrong.com][50])

* **“Types and Degrees of Alignment,” 31 May 2023**
  URL: [https://www.lesswrong.com/posts/ZKeNbGBf36ZEgDEKD/types-and-degrees-of-alignment](https://www.lesswrong.com/posts/ZKeNbGBf36ZEgDEKD/types-and-degrees-of-alignment)
  Summary: Explicitly decomposes alignment into different senses rather than treating it as one binary property. **[T]** ([lesswrong.com][51])

* **Rohin Shah et al., “Paradigms of AI alignment: components and enablers,” 1 Jun 2022**
  URL: [https://www.lesswrong.com/posts/JC7aJZjt2WvxxffGz/paradigms-of-ai-alignment-components-and-enablers](https://www.lesswrong.com/posts/JC7aJZjt2WvxxffGz/paradigms-of-ai-alignment-components-and-enablers)
  Summary: Useful concluding map of different alignment paradigms and how they interact. **[T]** ([lesswrong.com][52])

---

---

## Cross-cutting posts that should appear in the book’s general bibliography

These do not belong to only one chapter.

* **Eliezer Yudkowsky, “AGI Ruin: A List of Lethalities,” 5 Jun 2022**
  URL: [https://www.lesswrong.com/posts/uMQ3cqWDPHhjtiesc/agi-ruin-a-list-of-lethalities](https://www.lesswrong.com/posts/uMQ3cqWDPHhjtiesc/agi-ruin-a-list-of-lethalities)
  Use in: chapters 2, 3, 12, 14, 28, 39, 40. ([lesswrong.com][18])

* **Paul Christiano, “Where I agree and disagree with Eliezer,” 19 Jun 2022**
  URL: [https://www.lesswrong.com/posts/CoZhXrhpQxpy9xw9y/where-i-agree-and-disagree-with-eliezer](https://www.lesswrong.com/posts/CoZhXrhpQxpy9xw9y/where-i-agree-and-disagree-with-eliezer)
  Use in: chapters 3, 14, 25, 31, 40, 44. ([lesswrong.com][53])

* **Nate Soares, “A central AI alignment problem: capabilities generalization, and the sharp left turn,” 15 Jun 2022**
  URL: [https://www.lesswrong.com/posts/GNhMPAWcfBCASy8e6/a-central-ai-alignment-problem-capabilities-generalization](https://www.lesswrong.com/posts/GNhMPAWcfBCASy8e6/a-central-ai-alignment-problem-capabilities-generalization)
  Use in: chapters 12, 14, 22, 28. ([lesswrong.com][17])

* **John Wentworth, “The Pointers Problem,” 18 Nov 2020**
  URL: [https://www.lesswrong.com/posts/gQY6LrTWJNkTv8YJR/the-pointers-problem-human-values-are-a-function-of-humans](https://www.lesswrong.com/posts/gQY6LrTWJNkTv8YJR/the-pointers-problem-human-values-are-a-function-of-humans)
  Use in: chapters 15, 18, 20, 22, 23. ([lesswrong.com][22])

* **Scott Garrabrant, “Goodhart Taxonomy,” 30 Dec 2017**
  URL: [https://www.lesswrong.com/posts/EbFABnst8LsidYs5Y/goodhart-taxonomy](https://www.lesswrong.com/posts/EbFABnst8LsidYs5Y/goodhart-taxonomy)
  Use in: chapters 19, 27, 32, 35, 39. ([lesswrong.com][26])

The most important gap: LW has strong posts on **values, boundaries, corrigibility, deception, Goodhart, multipolar failure, and safety cases**, but much less directly on **value-bundle geometry**, **bearer import**, **goal-transport inference**, and **successor-conserved invariants**. Those are probably where the book contributes the most original structure.

[1]: https://www.lesswrong.com/posts/8oMF8Lv5jiGaQSFvo/boundaries-part-1-a-key-missing-concept-from-utility-theory"«Boundaries», Part 1: a key missing concept from utility ..."
[2]: https://www.lesswrong.com/posts/HBxe6wdjxK239zajf/what-failure-looks-like"What failure looks like"
[3]: https://www.lesswrong.com/posts/LpM3EAakwYdS6aRKf/what-multipolar-failure-looks-like-and-robust-agent-agnostic"What Multipolar Failure Looks Like, and Robust Agent- ..."
[4]: https://www.lesswrong.com/posts/hvGoYXi2kgnS3vxqb/some-ai-research-areas-and-their-relevance-to-existential-1"Some AI research areas and their relevance to existential ..."
[5]: https://www.lesswrong.com/posts/d9FJHawgkiMSPjagR/ai-control-improving-safety-despite-intentional-subversion"AI Control: Improving Safety Despite Intentional Subversion"
[6]: https://www.lesswrong.com/posts/8GWLRMnp55iFZDBbm/the-shutdown-problem-three-theorems "The Shutdown Problem: An AI Engineering Puzzle for Decision Theorists — LessWrong"
[7]: https://www.lesswrong.com/posts/GNnHHmm8EzePmKzPk/value-is-fragile"Value is Fragile"
[8]: https://www.lesswrong.com/posts/4ARaTpNX62uaL86j6/the-hidden-complexity-of-wishes"The Hidden Complexity of Wishes"
[9]: https://www.lesswrong.com/posts/G2Lne2Fi7Qra5Lbuf"Selection Theorems: A Program For Understanding Agents"
[10]: https://www.lesswrong.com/posts/moi3cFY2wpeKGu9TT/clarifying-the-agent-like-structure-problem"Clarifying the Agent-Like Structure Problem"
[11]: https://www.lesswrong.com/posts/HrtqLy46Fx7xqRrMo/boundaries-part-3a-defining-boundaries-as-directed-markov"Part 3a: Defining boundaries as directed Markov blankets"
[12]: https://www.lesswrong.com/posts/z4o4iAFgnmaBmksN2/formalizing-boundaries-with-markov-blankets"Formalizing «Boundaries» with Markov blankets"
[13]: https://www.lesswrong.com/posts/wQKskToGofs4osdJ3/the-pando-problem-rethinking-ai-individuality"The Pando Problem: Rethinking AI Individuality"
[14]: https://www.lesswrong.com/posts/ChDH335ckdvpxXaXX/model-organisms-of-misalignment-the-case-for-a-new-pillar-of-1"Model Organisms of Misalignment: The Case for a New ..."
[15]: https://www.lesswrong.com/posts/G2Lne2Fi7Qra5Lbuf "Selection Theorems: A Program For Understanding Agents — LessWrong"
[16]: https://www.lesswrong.com/posts/JQefBJDHG6Wgffw6T/a-straightforward-explanation-of-the-good-regulator-theorem"A Straightforward Explanation of the Good Regulator ..."
[17]: https://www.lesswrong.com/posts/GNhMPAWcfBCASy8e6/a-central-ai-alignment-problem-capabilities-generalization"A central AI alignment problem: capabilities generalization ..."
[18]: https://www.lesswrong.com/posts/uMQ3cqWDPHhjtiesc/agi-ruin-a-list-of-lethalities"AGI Ruin: A List of Lethalities"
[19]: https://www.lesswrong.com/posts/gYaKZeBbSL4y2RLP3/strategic-implications-of-ais-ability-to-coordinate-at-low"Strategic implications of AIs' ability to coordinate at low cost ..."
[20]: https://www.lesswrong.com/posts/LvtsFKxg2t3nWhKRq/commitment-and-credibility-in-multipolar-ai-scenarios"Commitment and credibility in multipolar AI scenarios"
[21]: https://www.lesswrong.com/posts/epjuxGnSPof3GnMSL/alignment-remains-a-hard-unsolved-problem"Alignment remains a hard, unsolved problem"
[22]: https://www.lesswrong.com/posts/gQY6LrTWJNkTv8YJR/the-pointers-problem-human-values-are-a-function-of-humans"The Pointers Problem: Human Values Are A Function Of ..."
[23]: https://www.lesswrong.com/posts/GNnHHmm8EzePmKzPk/value-is-fragile "Value is Fragile — LessWrong"
[24]: https://www.lesswrong.com/posts/dWQWzGCSFj6GTZHz7/natural-latents-the-math"Natural Latents: The Math"
[25]: https://www.lesswrong.com/posts/S3EgMfDGkrA8WCvep/key-questions-for-digital-minds-3"Key Questions for Digital Minds"
[26]: https://www.lesswrong.com/posts/EbFABnst8LsidYs5Y/goodhart-taxonomy"Goodhart Taxonomy"
[27]: https://www.lesswrong.com/posts/K4aGvLnHvYgX9pZHS/the-fun-theory-sequence"The Fun Theory Sequence"
[28]: https://www.lesswrong.com/posts/RTiuLzusJWyepFpbN/why-care-about-natural-latents"Why Care About Natural Latents?"
[29]: https://www.lesswrong.com/posts/7Zn4BwgsiPFhdB6h8/the-pointers-problem-clarifications-variations"The Pointers Problem: Clarifications/Variations"
[30]: https://www.lesswrong.com/posts/fkLYhTQteAu5SinAc/corrigibility"Corrigibility"
[31]: https://www.lesswrong.com/posts/6AT4vhYzww56CR6cm/scalable-oversight-as-a-quantitative-rather-than-qualitative"Scalable oversight as a quantitative rather than qualitative ..."
[32]: https://www.lesswrong.com/posts/qHCDysDnvhteW7kRd/arc-s-first-technical-report-eliciting-latent-knowledge"ARC's first technical report: Eliciting Latent Knowledge"
[33]: https://www.lesswrong.com/posts/u8isNgN7rRYBZ35rQ/in-favour-of-a-selective-cev-initial-dynamic"In favour of a selective CEV initial dynamic"
[34]: https://www.lesswrong.com/posts/jNAAZ9XNyt82CXosr/mirrors-and-paintings"Mirrors and Paintings"
[35]: https://www.lesswrong.com/posts/LCD4sWsRH5BxkGpbY/specification-gaming-how-ai-can-turn-your-wishes-against-you"Specification Gaming: How AI Can Turn Your Wishes ..."
[36]: https://www.lesswrong.com/posts/3pinFH3jerMzAvmza/on-how-various-plans-miss-the-hard-bits-of-the-alignment"On how various plans miss the hard bits of the alignment ..."
[37]: https://www.lesswrong.com/posts/y6rBarAPTLmuhn9PJ/takeaways-from-sketching-a-control-safety-case"Takeaways from sketching a control safety case"
[38]: https://www.lesswrong.com/posts/HFyWNBnDNEDsDNLrZ/the-true-prisoner-s-dilemma"The True Prisoner's Dilemma"
[39]: https://www.lesswrong.com/posts/Tdu3tGT4i24qcLESh/equilibrium-and-prior-selection-problems-in-multipolar-1"Equilibrium and prior selection problems in multipolar ..."
[40]: https://www.lesswrong.com/posts/X8qTKsGcnsTFrqM96/monitoring-benchmark-for-ai-control"Monitoring benchmark for AI control"
[41]: https://www.lesswrong.com/w/deceptive-alignment"Deceptive Alignment"
[42]: https://www.lesswrong.com/posts/mcnWZBnbeDz7KKtjJ/rsps-are-pauses-done-right"RSPs are pauses done right"
[43]: https://www.lesswrong.com/posts/kcKrE9mzEHrdqtDpE/the-case-for-ensuring-that-powerful-ais-are-controlled"The case for ensuring that powerful AIs are controlled"
[44]: https://www.lesswrong.com/posts/N6tsGwxaAo7iGTiBG/a-conflict-between-ai-alignment-and-philosophical-competence"A Conflict Between AI Alignment and Philosophical ..."
[45]: https://www.lesswrong.com/posts/924arDrTu3QRHFA5r/timeless-identity"Timeless Identity"
[46]: https://www.lesswrong.com/posts/WK4GWkeSQQQPeRYJv/digital-minds-a-quickstart-guide"Digital Minds: A Quickstart Guide"
[47]: https://www.lesswrong.com/posts/uHcJyKcszugFkwhFs/solving-alignment-isn-t-enough-for-a-flourishing-future"Solving alignment isn't enough for a flourishing future"
[48]: https://www.lesswrong.com/posts/FpupDqv4vbHSiawER/no-universally-compelling-arguments-in-math-or-science"No Universally Compelling Arguments in Math or Science"
[49]: https://www.lesswrong.com/posts/M9iHzo2oFRKvdtRrM/reminder-morality-is-unsolved"Reminder: Morality is unsolved"
[50]: https://www.lesswrong.com/posts/ZeE7EKHTFMBs8eMxn/clarifying-ai-alignment"Clarifying \"AI Alignment\""
[51]: https://www.lesswrong.com/posts/ZKeNbGBf36ZEgDEKD/types-and-degrees-of-alignment"Types and Degrees of Alignment"
[52]: https://www.lesswrong.com/posts/JC7aJZjt2WvxxffGz/paradigms-of-ai-alignment-components-and-enablers"Paradigms of AI alignment: components and enablers"
[53]: https://www.lesswrong.com/posts/CoZhXrhpQxpy9xw9y/where-i-agree-and-disagree-with-eliezer"Where I agree and disagree with Eliezer"
