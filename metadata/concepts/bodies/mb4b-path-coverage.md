---
leanNodes:
  - nodeId: MB4bCrux
    kind: bridge
    summary: A coverage audit is assumed to show that the designated path covers the effective controller and that nothing bypasses it. A theorem hypothesis, never a global axiom.
    module: AlignmentProofSpine/Evidence.lean
  - nodeId: certified_class_safety_from_audits
    kind: proof
    summary: Certification from evidence. Uses MB4b, together with the uptake and legitimacy audits, to establish the correction layer.
    module: AlignmentProofSpine/Certification.lean
  - nodeId: coverage_not_from_boundary_and_hidden_bound
    kind: counterexample
    summary: Boundary soundness and a hidden-capability bound can both hold while the path is bypassed.
    module: AlignmentProofSpine/SpineModel.lean
  - nodeId: legitimacy_and_coverage_separate
    kind: counterexample
    summary: A legitimate path can be bypassed, and a complete path can be captured.
    module: AlignmentProofSpine/SpineModel.lean
evidenceNotes:
  - source: backtest C2 tool-scout log
    finding: bound
    summary: In a recorded mock host log, the named path reads green while the computed bypass count exceeds the limit. One pinned log, so this shows the failure can occur and says nothing about how often.
    resultsPath: https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/formal/AlignmentProofSpine/BacktestC2Instance.lean
related:
  - mb4-correction-legitimacy
  - mb4a-measured-path-legitimacy
  - correction-channel-integrity
  - composite-agency
  - bridge-assumptions
external:
  - label: 'Bridges and the Field: A Crosswalk (appendix source)'
    url: https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/appendices/appB-bridge-crosswalk.tex
---

Someone audits the channel through which people correct a system, and the channel passes. The system also acts through a tool, a delegated worker, or a group of other systems, and none of those routes run through the audited channel. The correction arrives and is obeyed on the channel. The behavior elsewhere continues.

**MB4b** is the claim that a coverage audit rules this out. It has two parts: the designated path covers whatever actually controls the system, and nothing bypasses it.

Computer security has a close cousin in complete mediation: a gatekeeper helps only if every access goes through it. AI control meets the same problem as channels the monitor does not see.

**How it differs from its neighbors.** [MB4a](/cards/mb4a-measured-path-legitimacy/) asks who corrects through the path and whether they have been captured. A path can have the right corrector and still be bypassed, and a complete path can have a captured corrector. [MB7b](/cards/mb7b-filter-coverage/) bounds what the audits cannot see. A bypass can be in plain view, so bounding hidden capability does not settle it.

**In Lean**, [correction-channel integrity](/cards/correction-channel-integrity/) requires a legitimate path, coverage, and no bypass. MB4b is a hypothesis of the theorem that reaches certification from audits. The finite models show that it does not follow from the other bridges.

**What would refute it:** a system passes the coverage audit while some action route continues unchanged after a correction on the audited path.

The [field coverage matrix](/field/coverage/) has no column for MB4b, because no field evidence has been catalogued against it separately.
