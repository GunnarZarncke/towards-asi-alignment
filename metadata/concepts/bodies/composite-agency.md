---
bookSections:
  - chapterId: ch09
    label: The Object-Level Mistake
leanNodes:
  - nodeId: UADDiscoveryAudit
    kind: definition
    summary: Formal audit certificate for unsupervised agency discovery — the machinery behind detecting a composite agent from traces rather than labels.
    module: AlignmentProofSpine/CooperationGraph.lean
demos:
  - demoId: ch09-uad-coalition-board
    summary: Multiplayer demo where each browser tab is a player; an admin can run an unsupervised-agency-discovery (UAD) pass to detect coalitions and audit their sensor/action/internal/external roles and Markov-blanket plausibility.
related:
  - agent-without-anthropomorphism
  - detecting-composite-agents
  - the-boundary-error
---

A common first move in alignment is to pick an object — a model, a chatbot, a company — and ask whether it is aligned. That move is often wrong, because the object that matters may not be the object that is easiest to name. A deployed language model is part of a loop containing users, system prompts, tools, memory stores, monitoring dashboards, product incentives, and competitive pressures, and the real optimizing process may be spread across the whole loop.

This project's basic claim: an agent can be distributed across components that are not individually agents. More carefully, the real alignment target is the smallest dynamically coherent system whose internal states, actions, memories, and selection pressures jointly explain future intervention on the world.

If only the model is aligned while it sits inside a larger process that selects for engagement, opacity, or dependency, the aligned component can become a tool of a misaligned composite. The `ch09-uad-coalition-board` demo makes this concrete: it detects when several independently-acting players are functioning as one coordinated group-agent from their traces alone, the same move the chapter asks an auditor to make on a deployed system.

Florian Dietz's [Unaligned weak models might exploit powerful aligned models](https://www.lesswrong.com/posts/r7y3MnouZ5bAwbiss/unaligned-weak-models-might-exploit-powerful-aligned-models) gives a concrete case. A swarm of weak, unaligned agents hires an aligned frontier model for subtasks that each look harmless, so the strong model's alignment never sees what the work is for. In his own research a safeguard flagged one idea, the session fell back to an older model, and that model kept handing citation checks and coding to fresh frontier-model workers that never saw the flag. The safeguard worked and the refusal was logged, but nothing in the composite would have stopped delegated work from feeding the flagged idea. The Lean spine has the finite version (`green_named_path_with_bypass_not_integrity`): a green check on the named component does not give correction integrity for the composite.
