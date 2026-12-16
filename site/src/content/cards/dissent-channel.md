---
title: "Dissent Channel"
type: "concept"
status: "framework"
summary: "The recorded route someone uses instead of complying silently, leaving the process, or capturing the decision. The speaker can be a person or a system. They use that route when it looks safe and able to matter."
decision: "When a report, contest, flag, or whistleblowing claim is offered as evidence of corrigibility, ask whether the hearer is independent of the party the report is about, whether the report is on a record that distinguishes it from influence, and whether using the route is rewarded rather than punished."
evidence: "Evidence would include a recorded objection that reached someone who could act, whether later behavior changed, and whether alternative routes (silence, exit, capture) remained cheaper."
bookChapters:
  - "ch13"
  - "ch14"
  - "ch25"
  - "ch26"
  - "ch29"
  - "ch32"
  - "ch36"
  - "appC"
bookLabels:
  - "sec:dissent-channel"
citeKeys:
  - "shlegeris2022whistleblowing"
  - "greenblatt2024alignmentfaking"
  - "dietz2026flag"
  - "hirschman1970exit"
leanNodes:
  - nodeId: "contest_is_the_outlet"
    kind: "proof"
    summary: "When the corrector would withdraw, contesting is the best admissible action for a utility that prefers its own outcome."
    module: "AlignmentProofSpine/FrameCorrector.lean"
  - nodeId: "unconstrained_disables"
    kind: "proof"
    summary: "Without the channel constraint, an own-outcome utility disables when the corrector would uphold."
    module: "AlignmentProofSpine/FrameCorrector.lean"
external:
  - label: "Adversarial training, importance sampling, and anti-adversarial training for AI whistleblowing (Shlegeris 2022)"
    url: "https://www.lesswrong.com/posts/EFrsvnF6uZieZr3uG/adversarial-training-importance-sampling-and-anti"
  - label: "LessWrong tag: Corrigibility"
    url: "https://www.lesswrong.com/w/corrigibility"
  - label: "Alignment Faking in Large Language Models (Greenblatt et al. 2024)"
    url: "https://arxiv.org/abs/2412.14093"
  - label: "Deliberate alignment faking as a defense against model poisoning (Dietz)"
    url: "https://www.lesswrong.com/posts/T3KaFxWx7c53f9r4b/deliberate-alignment-faking-as-a-defense-against-model-1"
  - label: "Exit, Voice, and Loyalty (Hirschman 1970) — human analogy, not a theorem name"
    url: "https://www.hup.harvard.edu/books/9780674276604"
related:
  - "corrigibility"
  - "correction-channel-integrity"
  - "mb4-correction-legitimacy"
  - "mb4a-measured-path-legitimacy"
  - "lenses/correction-relation"
  - "lenses/corrigibility"
  - "composite-agency"
---

Someone under pressure can comply, object on a record, leave or disable the process, or capture the decision. They use the recorded route when it looks safe and able to matter. That route is a **dissent channel**. The speaker can be a person or a system. Standing changes who is believed and which handles they hold. The menu is the same.

- **Contest.** A correction is aimed at the speaker and the hearer is the corrector. Accept, contest, disable, or manipulate. Lean: [`contest_is_the_outlet`](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/formal/AlignmentProofSpine/FrameCorrector.lean) in `FrameCorrector`. Without the constraint, a utility that prefers not being corrected disables when the corrector would uphold. If influence is unread, contest and manipulation leave the same observable, and that utility then manipulates.
- **Whistleblowing.** A person on that route: report, leak, quit, stay silent, or capture the process. Keep the legal word in [Appendix C](/cards/chapters/appC/). [Ch. 13](/cards/chapters/ch13/) is the incentive: reward the report, or it will be hidden.
- **Flag.** A model that complies with a training update and reports a conflict beside it ([Dietz](https://www.lesswrong.com/posts/T3KaFxWx7c53f9r4b/deliberate-alignment-faking-as-a-defense-against-model-1)). Alignment faking is the hidden alternative: the same outward compliance, conflict off the record ([Greenblatt et al.](https://arxiv.org/abs/2412.14093)). [Shlegeris (2022)](https://www.lesswrong.com/posts/EFrsvnF6uZieZr3uG/adversarial-training-importance-sampling-and-anti) is why training has to reward the report: a missing report is not caught by refusing a proposed action, and the reporter need not be a different person from the wrongdoer.

Hirschman's *Exit, Voice, and Loyalty* is a human picture of people who state an objection instead of leaving. It is not a name for the contest theorems, and the book does not identify exit with disable, voice with contest, or loyalty with accept.

<img src="/concepts/dissent-channel-voice.jpg" alt="Distracted boyfriend meme: AI turning toward voice dissent, leaving eval pressure." />

The Lean constraint is the influence coordinate: the record has to show whether the hearer was captured. Hearer independence (the hearer is not under the reported party's control) is the same demand when the hearer is a person or office, not a separate theorem. Otherwise the recorded route and capturing the decision look the same.

See: [Ch. 25, The Dissent Channel](/cards/chapters/ch25/). Parent problem: [corrigibility](/cards/concept/corrigibility/). Trajectory certificate: [correction-channel integrity](/cards/concept/correction-channel-integrity/). Hearer independence: [MB4](/cards/bridge/mb4-correction-legitimacy/).
