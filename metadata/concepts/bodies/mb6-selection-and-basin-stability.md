---
leanNodes:
  - nodeId: MB6aPopulationCrux
    kind: bridge
    summary: Selection evidence is assumed to mean a sound gate, so no new violator gets in.
    module: AlignmentProofSpine/Population.lean
  - nodeId: MB6bPopulationCrux
    kind: bridge
    summary: Shock evidence and an uncaptured selector are assumed to mean recovery, so violators get removed.
    module: AlignmentProofSpine/Population.lean
  - nodeId: MB6a_gradient_estimator_soundness
    kind: bridge
    summary: Gravestone, system-typed. Coupling / CCI-series evidence identifies g_CCI.
    module: AlignmentProofSpine/Core.lean
  - nodeId: MB6b_correction_supporting_basin
    kind: bridge
    summary: Gravestone, system-typed. A supporting basin of one system supports that system's correction integrity.
    module: AlignmentProofSpine/Correction.lean
  - nodeId: sharedChokepoint_steerable_blocks_both_routes
    kind: counterexample
    summary: "Shared-channel identity: a steerable instrument is one failure point for every certificate that reads it. Not a second live route to correction."
    module: AlignmentProofSpine/Chokepoint.lean
evidenceNotes:
  - source: embedded-simulation MB coverage
    scenario: selection_basin / basin_lock_in
    finding: open
    summary: Both scenarios exist in the embedded audit's MB coverage table, but there is no dedicated negative-result entry yet distinguishing a genuinely correction-supporting basin from a stably bad one.
    resultsPath: https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/experiments/embedded-simulation/README.md
  - source: lab-simulation architect plan (D3)
    finding: open
    summary: Extended ecology selection (workstream D3) is planned; partial drift coverage may arrive via D2 spec/model upgrades first. No pre-registered basin battery yet on the lab substrate.
    resultsPath: https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/experiments/lab-simulation/PLAN.md
related:
  - attractor-control
  - goodhart-as-selector
  - correction-channel-integrity
  - institutional-selection-gating
  - mb8-cev-process-convergence
  - bridge-assumptions
external:
  - label: 'Bridges and the Field: A Crosswalk (appendix source)'
    url: https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/appendices/appB-bridge-crosswalk.tex
---

Most model-centric agendas hold one system fixed and ask about its weights. The field still has a quieter structural risk — **Goodhart Selection** at deployment scale: which systems get copied, funded, and deployed can matter more than any one model's internals. Gradual-disempowerment and competition-dynamics arguments name versions of this. A bad equilibrium can be sticky. [Goodhart pressure](/cards/goodhart-as-selector/) can select for systems that look aligned under the metrics institutions use.

This project's precise bet is **MB6**, in two linked parts, restated at population grain. **MB6a** assumes selection evidence licenses a sound gate: members above a capability threshold keep [correction-channel integrity](/cards/correction-channel-integrity/). **MB6b** assumes that evidence from shocks, together with an uncaptured selector, means the process recovers: while a violator remains, each step leaves fewer. The first keeps integrity and the second restores it. Neither implies the other. Stability alone has no sign: North Korea can be stable; [value lock-in](/cards/attractor-control/) is the named counterexample (`LockedInBadBasin`). Outcomes depend on [institutional selection](/cards/institutional-selection-gating/), not weights alone. Neither claim is a route to one system's correction integrity.

**Where agendas agree:** Goodhart-as-selector; gradual disempowerment narrative; governance/pause on selection handles. **Where they diverge:** Demski "selection vs control" is a homograph (inside-optimizer search, not deployment ecology); CLR multipolar conflict is a different layer; model-centric agendas often leave this column empty.

The formal spine flags a further weakness: if this bridge's evidence and [MB8](/cards/mb8-cev-process-convergence/)'s legitimacy-theater check both route through the same self-report or cooperation signal, treating them as two independent defenses is a mistake. A single steerable chokepoint can block both at once. No experiment has yet shown the two instruments are independent in practice.
