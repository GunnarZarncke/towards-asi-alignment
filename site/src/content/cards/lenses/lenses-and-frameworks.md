---
title: "Lenses and frameworks"
type: "lens"
status: "framework"
summary: "An effort to map and compare different alignment proposals, making different mathematical approaches and terminology comparable. What happens if you try to identify the objects and objectives of the different proposals, group them and derive relations between approaches, and then render the result as a graph?"
related:
  - "field-coverage"
  - "bridge-assumptions"
  - "alignment-target"
  - "correction-channel-integrity"
  - "field-map-starting-points"
  - "lenses/divided-authority"
external:
  - label: "Frames relations note"
    url: "https://github.com/GunnarZarncke/towards-asi-alignment/blob/bd2899cfae18e85bf2d06415dbef28b78e0b057e/drafts/alignment-frames-relations.md"
  - label: "Lean FrameRelations"
    url: "https://github.com/GunnarZarncke/towards-asi-alignment/blob/bd2899cfae18e85bf2d06415dbef28b78e0b057e/formal/AlignmentProofSpine/FrameRelations.lean"
---

Different alignment proposals often seem hard to compare, but in the end try to achieve the same objective via different mathematical approaches and different terminology. But are these all comparable? Are some specializations of others? Or are some genuinely different? Many alignment approaches talk about states of the world and compare the value, utility, or reward of that state. Others try to prevent or prove impossible undesirable states. Others look at the system overall and establish properties or require empirical evidence. In this work, each alignment approach is mapped to an object and an assessment, then pairs of criteria are made comparable by finding a shared model where both can be determined and compared. Sometimes this leads to a one-to-one mapping between the two approaches. Sometimes, one approach is a specialization of the other. Sometimes, you can show that one criterion chooses differently from the other. Overall, there are four larger classes of alignment approaches: Scores, i.e., numeric utility or reward, relations and capacities, guarantees, and warrants, i.e., evidence. The map below shows the relations that were determined so far, using the toy worlds to make objectives pairwise comparable. Click to open the matching card or relation proof. Green combines two criteria through a named interface, in one correction-first reading. Red and orange are incompatibility inside a named situation class, with a boundary where both criteria can hold. Dotted red means one criterion cannot represent what the other needs, and enlarging it helps; dashed red means the two criteria choose differently from the same options; solid red means rigidity, where one criterion accepts only changes that do not matter to it. Orange is a shared resource that is zero-sum because the total is fixed.

### Divided authority

[Divided authority](/cards/lens/divided-authority/) sits in the guarantees cluster. It specializes robust invariance: the protocol is already fixed, and the coalition's moves, including amendment, are the disturbances. A non-compensatory ban composes as the forbidden set. Closure and correction conflict when a correction is itself a coalition step and aims outside the safe region. There is no edge to the control protocol or to selection stability: a safety rate is not this closure claim, and the step model has no selector.
