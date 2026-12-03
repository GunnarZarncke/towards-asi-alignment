---
title: "Open procedure (CEV)"
type: "lens"
status: "framework"
summary: "An unset output whose legitimacy may attach to the procedure, not only to a scored endpoint."
related:
  - "specify-cev"
  - "mb8-cev-process-convergence"
  - "static-target-trap"
  - "lenses/state-utility"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/miri"
external:
  - label: "LessWrong tag: CEV"
    url: "https://www.lesswrong.com/w/coherent-extrapolated-volition"
---

**Role.** Target. Graph node `cev`.

### Model

**Given.** A procedure that extrapolates and interprets, and that says how to extrapolate and interpret further, with no fixed output written down in advance.

**Rule.** Legitimacy can attach to running the procedure, not only to a scored end state. If a halt is forced and only the output at that step is scored, the score is a [state utility](/cards/lens/state-utility/) at the halt, and it is defined when the halted outputs agree with each other. If the output still depends on when the halt was called, there is no single state score. Scoring only the output drops the revisability of the procedure.

**Leaves open.** Whether the procedure is valued as a process or only as a way to produce a specification. Agreement of the outputs is not assumed.

> In poetic terms, our coherent extrapolated volition is our wish if we knew more, thought faster, were more the people we wished we were, had grown up farther together; where the extrapolation converges rather than diverges, where our wishes cohere rather than interfere; extrapolated as we wish that extrapolated, interpreted as we wish that interpreted.
>
> — Yudkowsky, Coherent Extrapolated Volition (2004)

CEV/CBV can be read as producing a specification or as valuing the procedure. Encoding “score only the output” drops revisability. The orange limit edge reads a forced halt as scoring the output at the halt step: a well-defined [state score](/cards/lens/state-utility/) only where the outputs converge (`forced_halt_converges`, `forced_halt_depends_on_time`). Lean treats CEV as an `AlignmentTarget` instance; live `MB8` is retired from the certification path.
