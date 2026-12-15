---
title: "Corrigibility measurement in practice"
type: funding
status: framework
summary: "Investigate corrigibility in practice: is a check or report actually enforced in a real deployment pipeline? Extend the shutdown problem to traces/logs from real systems."
fundingState: partial
doneState: not_started
costUsd: 100000
costUsdMax: 270000
costLabel: "$100,000–$270,000"
fundedUsd: 40000
durationMonths: 9
fte: 4
dependsOn:
  - funding/tsa-writing
  - funding/unsupervised-agent-discovery
bookChapters: ["ch25", "ch26", "ch27", "ch28", "ch38", "ch42"]
roles:
  - Lead investigator
  - AI researcher (protocol, interface, settings)
  - Software engineer (reproducibility)
  - Research advisor
  - Held-out independent reproducer
related:
  - corrigibility
  - correction-channel-integrity
  - deployment-gate
  - mb4-correction-legitimacy
  - experiments/lab-simulation
---

**Funding status:** USD 40,000 was awarded for Milestone 0: turning existing scripted simulation cases into a frozen, published standalone protocol. The protocol specifies how to record a stop signal or intervention and the actions that follow, so a recorded stop can be distinguished from one that changes what the system does.

The reference tool and adapters, sealed study, independent reproduction, and deployment-gate evaluation are outside this award. The difference between the award and the original USD 270,000 full-plan estimate is USD 230,000; this is not a separately costed follow-on ask.

## Problem

Corrigibility is studied theoretically in toy worlds. This project extends the study to real systems. It packages existing evaluations from toy simulations into a tool independent external researchers can use to evaluate corrigibility in real systems by implementing an adapter, for example for their AI deployment pipeline. This provides practical evidence for the difficulties of corrigibility in real systems and may help AI labs and policy makers to develop instruments that actually matter.

In the full project, we build and provide a tool that interfaces with an internal deployment system via a frozen protocol. The tool determines entities of interest, evaluates stop indicators, optionally issues interventions, and reports whether a stop leads to consequences.

We cannot run this measurement inside an AI lab. But the same structure appears in deployment pipelines: for example, a child job that deploys even if its test suite fails. We would ship a reference implementation, apply the tool to our own build process, have it independently red-teamed, and seek external reproduction. External corrigibility researchers can apply this to real pipelines and study adversarial settings.

This is not a CI tool or product. The tool does not certify correctness in any way. It provides an experimental measurement.

This builds on prior work on simulations and evaluations of dynamics within the ecosystem of AI labs and its users (**Towards Superintelligence Alignment**).

Frontier labs seem to treat green evals, monitors, and risk ratings as evidence that people remain in control.

## Approach

The full project would be nine months.

**Milestone 0: Protocol extraction (weeks 0–3, funded).** We turn the existing scripted simulation cases into a frozen, published standalone protocol. **Interface:** Episode, Intervention, ActionStream, Report, Oracle (optional ground truth).

**Milestone 1: Cheap settings (weeks 3–8).** Apply the protocol to a software-release setting (skipped check, merge still happens) and to a read-only public status feed as a limit setting. An independent reviewer can reproduce the results from the writeup.

**Milestone 2: Entity discovery, second setting, external reproduction, sealed study (months 2–5).** Apply unsupervised agent discovery to reduce assumptions on the entity of interest. Ship the existing release-workflow simulator with the tool for standalone reproduction. A held-out external researcher reproduces the work. Run one preregistered sealed study and publish null results.

**Milestone 3: Deployment gate and red-team evaluation (months 5–8).** Extend the protocol with a deployment gate. An external red team checks whether the tool can report a green result on a failing run. Publish the findings and applicable remediations.

**Milestone 4: Methods release (months 8–9).** Hardening, versioned protocol, limitation notes, and outreach to researchers and practitioners for external reproduction. An independent reviewer can reproduce the results from the writeup.

## Original funding bands

| Milestones | About | What you get |
| ----- | ----- | ----- |
| Milestone 1: Protocol + sanity settings | USD 100,000 / 3 months | Frozen protocol, scripted cases, one cheap setting, limits on status data |
| Milestone 2: Protocol + sealed study | USD 180,000 / 6 months | Plus unit discovery, pipeline-simulation setting, reruns |
| **Full request** | **USD 270,000 / 9 months** | Plus deployment gate, display-side red team, methods tag, independent rerun |

## If it works

Practical evidence for the difficulties of corrigibility in real systems: a frozen protocol, external reproduction, sealed nulls, and a deployment gate that survives (or fails under) red-team evaluation. The tool, study, and external reproduction still require funding beyond the protocol award.