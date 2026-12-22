# 2026-12-22 — Correction integrity grain plan

kind: notes
uptake: status

## Trigger
User asked why the safety-case calculator combines Markets 4, 5, and 16 under correction integrity with a dependence weight, then whether the Lean predicate mixes aspects that fail independently, and whether the basin is an input to integrity rather than a route to it. Chose: write a plan without edits.
Prompts: `920b6291-1809-43cb-91d0-a519549c96ef`, `6d6ac085-5543-47f0-84f0-4126889380ce`, `e50d3eb6-d474-4f6b-a090-0c7db2056cac`

## Done
- content: Plan [`drafts/plans/spine/correction-integrity-grain.md`](../plans/spine/correction-integrity-grain.md) — eight findings from the current Lean, a proposed grain split, author decisions D1–D6, phases P1–P4 with verification commands.
- bookkeeping: Pointer in `drafts/plans/spine/spine.md`; gap note in `metadata/TODO.md`; HANDOFF open-work line; INDEX row.
- bookkeeping: `make check` → `| markdown links | FAIL — 1 blocking broken link(s)` only: `metadata/TODO.md:130` links the plan, which "exists locally but is not git-tracked". All other rows pass. Clears when the plan is committed together with the TODO line.

## Decisions
- Author (follow-up prompt): defer market mapping, calculator, and gravestone instance (former D4–D6) until the model settles. Retired `MB*` get gravestones; theorems may be deprecated silently. Persistence and basin are to be treated as instances of one general schema ("1 or N, not 2"); plan D2 rewritten accordingly, D1 consequences spelled out.
- Author: no new axioms. D1 narrowed to a `def`. D2 replaced by the author's population model (system-level integrity plus population integrity under creation/change by agents and selection by incentives), grounded in *Alignment Under Selection*; fine-tuning is the transmission term, deployment and adoption choices are the selection term.
- Author, D2 open points: every member above a capability threshold must have correction integrity (conservative for now); weights count instances of a system; instance coordination needs a bound but is out of the first iteration; members are agents discovered under `MB1`, composites not special; grounding tracked as a separate property later.
- Weights removed: under the threshold rule only membership matters, so iteration 1 drops weights, the Price decomposition, and the selection gradient. Plan P1 now lists the concrete Lean change set (module order, bridges, removed axioms, changed signatures). `MB6b` stays only as a gravestone axiom (like `MB8`) so the deferred `Chokepoint` instance compiles.
- Basin claims move to the population, not away: iteration 1 is invariance under a sound gate; iteration 2 adds recovery (violation count decreases while positive). Until then Chapter 35's basin claims have no Lean counterpart. Correction to an earlier chat answer: per-system certification needs no basin input, but deployment into a population does.
- Minimal basin claims added to iteration 1 (author request): violator count \(V\); hypotheses `GateSound`, `SelectorUncaptured`, `RecoveryStep`; theorems invariance, recovery within \(k\) steps, bad-basin witness, deployment link. Recovery is by removal or rollback because the violator's own channel failed. Contraction with ongoing violators deferred (gives only a bound, conflicts with the threshold rule).
- Correction: MB6a and MB6b are restated at population grain, not retired. Markets 7 and 16 still price Goodhart Selection (MB6). The current Lean wording is what leaves the live path, because it concludes one system's correction integrity.
- Author: no change for coverage and no-bypass. Calculator question clarified: not an OR between methods, but whether correction uptake, auditor independence, and Goodhart Selection need separate adoption and transfer.
- Author agreed the calculator shape: correction integrity is a dependence-weighted AND of Markets 4 and 5 with shared adoption and transfer; Goodhart Selection is a separate scope-gated factor informed by Markets 7 and 16. Separate adoption and transfer for Goodhart Selection only once that factor is estimated rather than switched on. Plan decisions and P2 updated.
- Before author decisions: Proposal in the plan: path facets (reference legitimacy, uptake, path persistence, coverage and no-bypass) are conjuncts of `CorrectionIntegrity`; the basin is a population-level preservation premise that consumes integrity readings, not a source of integrity.

## Open / next
- Author settles D1 uptake depth (add conjunct or document), then P1 (Lean).
- Prose–spine gap (AGENTS chapter rule 4): Chapter 35's `\leanspine{bridge}{MB6b}` and the calculator's correction OR rest on `MB6b` and on the Market 4 adapter, which the plan flags as too strong (`toLayeredAligned` uses `correctionIntegrity_of_eval` alone).
- Stale comment in `Chokepoint.lean` `percolationGatedBridge` (claims integrity is a conjunct of `CorrectionSupportingBasin`); fix in P1.

## Key paths
- `drafts/plans/spine/correction-integrity-grain.md`
- `formal/AlignmentProofSpine/{Core,Correction,Evidence,Certification,Chokepoint,MB4CorrectionIntegrity}.lean`
- `metadata/safety-case-model.yml`, `site/src/lib/predictions/safety-case-demo.ts`

## Commits
- none
