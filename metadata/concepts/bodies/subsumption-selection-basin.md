---
formulas:
  - id: appi:eq:basin-forward
    latex: \text{GateSound}(\mathrm{step})\ \wedge\ \text{SelectorUncaptured}\ \Rightarrow\ \text{PopulationIntegrity}
    explanation: 'Forward population shape: a sound, uncaptured selection setup keeps population integrity (restated MB6b).'
    chapterId: ch35
  - id: appi:eq:basin-lock-in-separation
    latex: \text{BasinStable}(B_{\text{bad}})\ \wedge\ \neg\text{CorrectionIntegrity}
    explanation: 'Non-converse separation: a stable basin can be stably bad — lock-in without correction preservation.'
    chapterId: ch37
  - id: appi:eq:selection-against-safe
    latex: \text{SafeAgent}(A)\ \Rightarrow\ \text{SelectedAgainst}(A)
    explanation: 'Selection separation: deployment ecology can select against correction-preserving agents (P31).'
    chapterId: ch34
leanNodes:
  - nodeId: MB6b_defeater_toy_lock_in
    kind: counterexample
    summary: 'MB6b toy defeater: locked-in bad basin with stable selection against correction.'
    module: AlignmentProofSpine/Defeaters.lean
  - nodeId: P31_safe_agent_selected_against
    kind: counterexample
    summary: 'Finite separation: safe agents can be selected against under adversarial selection.'
    module: AlignmentProofSpine/Adversarial.lean
  - nodeId: MB6aPopulationCrux
    kind: bridge
    summary: 'Restated MB6a: selection evidence licenses a sound population gate.'
    module: AlignmentProofSpine/Population.lean
  - nodeId: MB6bPopulationCrux
    kind: bridge
    summary: 'Restated MB6b: a sound, uncaptured setup keeps population integrity.'
    module: AlignmentProofSpine/Population.lean
  - nodeId: stable_population_not_integral
    kind: counterexample
    summary: 'A stable population with a violator is not population-integral.'
    module: AlignmentProofSpine/Population.lean
citeKeys:
  - kulveit2025gradualdisempowerment
  - goodhart1984problems
---

Goodhart selection and gradual-disempowerment framings emphasize deployment ecology: which systems get copied, promoted, and resourced — not weights alone. This project's basin-stability layer asks whether socio-technical selection supports a basin that preserves correction rather than hollow it out.

Lean records restated MB6a/MB6b as population cruxes and proves finite defeaters: `stable_population_not_integral` witnesses that a stable population can keep a violator, `MB6b_defeater_toy_lock_in` remains the system-typed toy, and `P31_safe_agent_selected_against` shows correction-preserving agents can lose under selection pressure.

*What selection-focused agendas keep that this crosswalk does not replace:* institutional design cases, compute-governance levers, and empirical measurement of disempowerment trajectories. The projection clarifies claim strength; it does not replace field selection research.
