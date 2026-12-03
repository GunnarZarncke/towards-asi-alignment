---
title: "Model-relative proof"
type: "lens"
status: "framework"
summary: "A verifier certificate relative to a world model and a specification — it does not choose the spec."
related:
  - "specify-gsai"
  - "lenses/control-protocol"
  - "lenses/safety-case"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/davidad-guaranteed-safe-ai-gsai"
  - "field-agendas/safeguarded-ai-aria-zeroth-heron"
external:
  - label: "LessWrong tag: Guaranteed Safe AI"
    url: "https://www.lesswrong.com/w/guaranteed-safe-ai"
---

**Role.** Protocol. Graph node `proof`.

### Model

**Given.** A world model, a specification, an artifact, and a candidate proof.

**Rule.** A checker accepts or rejects. Acceptance is a certificate that the artifact meets the specification relative to that world model. The checker does not choose the specification, does not show that the world model covers the real deployment, and does not turn "produce proofs" into the object being proved. The certificate is one leaf of a [safety case](/cards/lens/safety-case/).

**Leaves open.** The specification and the world model. Both are inputs to the checker.

> The verifier can produce an auditable certificate that the system satisfies the specification relative to the model. It does not choose the specification, establish world-model coverage, or turn proof generation into a target object.
>
> — Frames draft §4.9 (Dalrymple et al. 2024, GSAI)

Proof-carrying code already splits policy, artifact, proof, and checker. Formal proof does not choose what should be proved. On the graph this is a warrant leaf into the [safety case](/cards/lens/safety-case/).
