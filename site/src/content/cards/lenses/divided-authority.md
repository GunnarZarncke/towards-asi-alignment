---
title: "Divided authority"
type: "lens"
status: "framework"
summary: "Allocate powers across roles and check what each coalition can reach, including through changes to its own authority."
related:
  - "lenses/robust-invariance"
  - "lenses/control-protocol"
  - "lenses/non-compensatory-constraint"
  - "lenses/correction-relation"
  - "lenses/selection-stability"
  - "lenses/lenses-and-frameworks"
external:
  - label: "Krier, Intelligence as a Resource (§§4.4–6)"
    url: "https://arxiv.org/abs/2612.04545"
  - label: "Lean AgoricAuthority"
    url: "https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/formal/AlignmentProofSpine/AgoricAuthority.lean"
---

**Role.** Construction framework. Graph node `dividedAuthority`.

### Model

**Given.** A protocol whose state includes the allocation of powers, a starting state, a coalition, and a forbidden outcome. Steps include execution, delegation, and rule changes available to the coalition.

**Rule.** Ask whether any finite path reaches the forbidden outcome. Lean’s `invariant_iff` shows that closure of a region under every modeled step is equivalent to closure under every finite path starting anywhere in that region. This is the fixed-protocol case of [robust invariance](/cards/lens/robust-invariance/).

**Leaves open.** Whether the step model covers effective authority, and which coalitions can force an outcome against an active defender. Closure does not forbid a correction that is not one of the coalition's steps. A correction that is a coalition step and aims outside the safe region cannot both take effect and leave the region closed.


Krier’s construction assigns powers to roles that can pursue different objectives. In the Lean example, both protocols require a reviewer for direct release from the initial state. Only the amendable protocol lets the proposer reach release alone, by granting itself authority first. The example isolates how control over amendment changes the guarantee even when initial permissions agree. On the criteria graph this node specializes [robust invariance](/cards/lens/robust-invariance/). A [non-compensatory ban](/cards/lens/non-compensatory-constraint/) composes as the forbidden set. [Correction](/cards/lens/correction-relation/) conflicts when the correcting step belongs to the coalition and aims outside the safe region.
