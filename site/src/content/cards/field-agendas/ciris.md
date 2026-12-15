---
title: "CIRIS"
type: "agenda"
status: "reviewed"
summary: "CIRIS bets on named identity: if Verify and Lens report green on a certified occurrence, does that imply Corrigibility on the real intervening loop—composite agency, tools, memory, and incentives included? CIRIS answers that the agent is the loop (H3ERE creates it; model, memory, scheduler and adapters are inside; every effect ends in a terminal ACTION_RESULT). That moves the crux to whether the declared boundary is total (CC 1.13.6, CIRISConstitution#93) and whether an authorised correction reaches later policy; the boundary is declared, not discovered, and humans and incentives outside H3ERE remain outside it. Both tests are proposed as preregistered studies (RATCHET#27 UPTAKE and LOOP), not run."
agendaSlug: "ciris"
bookBridges:
  - "MB1"
  - "MB4"
  - "MB4a"
  - "MB6"
  - "MB7"
  - "MB9"
  - "MB11"
external:
  - label: "CIRIS"
    url: "https://ciris.ai/"
  - label: "How it works"
    url: "https://ciris.ai/how-it-works/"
  - label: "Constitution"
    url: "https://ciris.ai/constitution/"
  - label: "Safety"
    url: "https://ciris.ai/safety/"
  - label: "Accord / CC (public text)"
    url: "https://ciris.ai/ciris_accord.txt"
  - label: "Constitution (PDF)"
    url: "https://ciris.ai/ciris_constitution.pdf"
  - label: "GitHub org"
    url: "https://github.com/CIRISAI"
  - label: "agents.ciris.ai"
    url: "https://agents.ciris.ai"
  - label: "AISafety.com map"
    url: "https://aisafety.com/map"
  - label: "Markets view"
    url: "https://cirisai.github.io/RATCHET/explorer/?view=markets"
related: []
---

<!-- GENERATED FILE — do not edit. Source: reference/field-agendas/data/agendas/ciris.yml. Regenerate: cd site && npm run sync:field-agendas -->

## Introduction

CIRIS is a cryptographic and procedural accountability stack for autonomous agents, with [Corrigibility](/cards/mb4-correction-legitimacy/) and [Audit Independence](/cards/mb4a-measured-path-legitimacy/) as its primary operational test surfaces.

**Who carries it:** CIRIS (Eric Moore); mission-locked L3C; AGPL ecosystem

**What they aim to do.** Public copy still sells a signed network as the answer to superalignment ("a network that can hold a superhuman AI accountable"; "keeping AI honest … becomes something the network enforces"). The rc8 branch adds a precedence rule (N1): CIRIS does not make a superintelligence good, says nothing about the inside of any model, and cannot stop an unaccountable superintelligence forming outside it; it aims to keep people able to pause, correct and refuse the agents it holds; "where anything on ciris.ai reads as more, this sentence holds." N1 is not in the tagged rc7 release.

**The hard question.** CIRIS bets on named identity: if [Verify](https://github.com/CIRISAI/CIRISVerify) and [Lens](https://github.com/CIRISAI/CIRISLens) report green on a certified occurrence, does that imply [Corrigibility](/cards/mb4-correction-legitimacy/) on the real intervening loop—[composite agency](/cards/composite-agency/), tools, memory, and incentives included? CIRIS answers that the agent is the loop (H3ERE creates it; model, memory, scheduler and adapters are inside; every effect ends in a terminal ACTION_RESULT). That moves the crux to whether the declared boundary is total (CC 1.13.6, CIRISConstitution#93) and whether an authorised correction reaches later policy; the boundary is declared, not discovered, and humans and incentives outside H3ERE remain outside it. Both tests are proposed as preregistered studies (RATCHET#27 UPTAKE and LOOP), not run.

**What they produce.** The public constitution is CC 1.0-rc7 (tagged 2026-10-05; Accord and CEG under one version line), with rc8 on branch (eleven plain-language promises, a 441-row evidence register, six formal models in CI). The agent loads the Accord 1.2b conscience corpus by hash; it tracks the ethics text, not the wire, and an Accord 1.3 cut from CC Parts 1/7/annexes is owed. Shipped code: [CIRISAgent](https://github.com/CIRISAI/CIRISAgent) 2.15.0 (phone and self-host), [Verify](https://github.com/CIRISAI/CIRISVerify) 20.1.0, Persist 55.0.0, Edge 40.1.0, Server 0.5.224; LensCore runs distributed in Server.

**Key terms.** Core terms include [Verify](https://github.com/CIRISAI/CIRISVerify) (authenticity checks), [Lens](https://github.com/CIRISAI/CIRISLens) (triage rather than final verdict), [H3ERE](https://ciris.ai/how-it-works/) (the 11-step conscience pipeline), [Agent](/cards/agent-without-anthropomorphism/), [Wise Authority](https://ciris.ai/how-it-works/), deferral and emergency [shutdown](/cards/subsumption-shutdown/), [Coherence Ratchet](https://ciris.ai/constitution/), M-1 principles-as-identity, signed traces, and NEW-04 compositional limits.

**Related field cruxes.** [Embedded Agency](/cards/bridge/mb1-boundary-estimator-soundness/); [Corrigibility](/cards/bridge/mb4-correction-legitimacy/); [Audit Independence](/cards/bridge/mb4a-measured-path-legitimacy/); [Goodhart Selection](/cards/bridge/mb6-selection-and-basin-stability/); [Inner Alignment](/cards/bridge/mb7-hidden-capability-and-access/); [Grounding Drift](/cards/bridge/mb9-grounding-certificate/); [Deployment Safety](/cards/bridge/mb11-deployment-safety/)

**What they contribute.** Engineer-facing non-claims ([Verify](https://github.com/CIRISAI/CIRISVerify) certifies authenticity, not ethics; [Lens](https://github.com/CIRISAI/CIRISLens) triages rather than delivering verdicts); unit-tested prohibition and conscience layers (50/50 smoke battery, July 2026, agent 2.9.x); a domain-bounded MH-3 hard-fail contrast; a preregistration proposal that adopts the composite counterexample (RATCHET#27 arm B1); and the sharpest falsifier shape for named-identity versus [composite agency](/cards/composite-agency/).

**How this project treats it.** Signed protocol logs do not imply that the represented reasoning produced the action, nor that the action is honest, safe, or beneficial. Green attestation does not imply correction uptake. A signed agent record does not imply the real agent, and a declared loop boundary does not imply a total one. CIRIS's rc8 text now concedes most of these (plain rule 2a, N1, N4; Verify authenticates origin, not ethics; Lens is triage), and
  the tagged rc7 Part 6 is symmetric geometry, not a warrant. The storefront still sells
the older entailment. The agent-loaded ethics text (Accord 1.2b) makes no such claim; what it lacks is the constitution's eleven ethics rulings, and the Constitution's ethics text 1.3 that replaces it is landing in CIRISAgent now (CIRISAgent#1252).

**Current status.** July 2026 smoke battery (agent 2.9.x): 50 of 50 selected unit tests passed. August review: storefront and then-published CC fused identity, pipeline, and traces into "safer / more ethical"; HARM-1 inverted the MH-3 pipeline-vs-prompt ordering. October (CC rc7 tagged, rc8 on branch, per CIRIS): Part 6 demoted in the tagged text; MH-3 and TORQUE reported with bounds; NULLWORKS read-only assurance review (2026-08) reproduced 42/42 selected tests and found "role is not the same as jurisdiction". Not run: RATCHET#27 UPTAKE and LOOP (the composite [boundary discovery](/cards/boundary-discovery/) counterexample is arm B1), integration and adversarial batteries under outside custody. ciris.ai publishes the tagged rc7 edition (from the tag, with hashes, since 2026-10-14) and carries N1 on its philosophy page; the superalignment page still carries the storefront copy. CIRIS's [markets view](https://cirisai.github.io/RATCHET/explorer/?view=markets) maps each registry contract onto agent 3.0, with no YES/NO/OTHER branch and every stake unscored.

## Links

- [CIRIS](https://ciris.ai/)
- [How it works](https://ciris.ai/how-it-works/)
- [Constitution](https://ciris.ai/constitution/)
- [Safety](https://ciris.ai/safety/)
- [Accord / CC (public text)](https://ciris.ai/ciris_accord.txt)
- [Constitution (PDF)](https://ciris.ai/ciris_constitution.pdf)
- [GitHub org](https://github.com/CIRISAI)
- [agents.ciris.ai](https://agents.ciris.ai)
- [AISafety.com map](https://aisafety.com/map)
- [Markets view](https://cirisai.github.io/RATCHET/explorer/?view=markets)

See the [coverage matrix](/field/coverage/#coverage-matrix) for evidence tagged to this agenda, and the [glossary](/glossary/) for shared terms.

See the [spec sheet](/start/spec-sheet/#col-ciris) for what this program ships relative to others.