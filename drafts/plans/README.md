# Lane plans

Checklists for cross-cutting work lanes. **`metadata/TODO.md`** is the canonical work map; these files hold the detailed steps.

## Lanes (subfolders)

| Lane | Hub | Role |
|------|-----|------|
| **Backtest** | [`backtest/backtest.md`](backtest/backtest.md) | Empirical backtest program (W-1–W-17); v2 plan [`backtest/backtest-v2.md`](backtest/backtest-v2.md). Also: [`audit-telemetry.md`](backtest/audit-telemetry.md) (recording rec). Blinding instrument: [`scripts/sandboxed-agent-mcp/`](../../scripts/sandboxed-agent-mcp/) (closed plan [`attic/sandboxed-agent-mcp.md`](attic/sandboxed-agent-mcp.md)). Other files in `backtest/` are **frozen protocol records** — do not edit; amend by a new version |
| **Field** | [`field/field.md`](field/field.md) | Field-matrix homographs and crux divergence; grant plan [`field/alignment-crux-map.md`](field/alignment-crux-map.md) (funding-gated) |
| **Spine** | [`spine/spine.md`](spine/spine.md) | Lean ↔ manuscript alignment; CCI vector promotion [`spine/cci-vector-promotion.md`](spine/cci-vector-promotion.md); decision boundary and capability ceiling [`spine/decision-boundary-and-capability-ceiling.md`](spine/decision-boundary-and-capability-ceiling.md). Closed: bridge first-use + Turner/Soares → [`attic/`](attic/) |
| **Construct** | [`construct/construct.md`](construct/construct.md) | Constructibility / 2.0 families; [`construct/embedded-v2.md`](construct/embedded-v2.md); [`construct/growth-integration-v2.md`](construct/growth-integration-v2.md); [`construct/robotics-embodied-v2.md`](construct/robotics-embodied-v2.md); [`construct/correction-under-embedding.md`](construct/correction-under-embedding.md) (embedded corrector follow-up); [`construct/logical-induction-phase.md`](construct/logical-induction-phase.md) (P-LI) |
| **Claim-extract** | [`claim-extract/claim-extract.md`](claim-extract/claim-extract.md) | Sentence-level formal extracts of all chapters (`metadata/claim-extracts/`) |
| **Predictions** | [`predictions/bridge-prediction-markets.md`](predictions/bridge-prediction-markets.md) · [`predictions/prediction-interface.md`](predictions/prediction-interface.md) · [`predictions/assurance-risk-modelling.md`](predictions/assurance-risk-modelling.md) | 2027 bridge markets; PRA layer, Markets 19–20 (Phase 4 open) |
| **Last Safety** | [`last-safety/last-safety-review.md`](last-safety/last-safety-review.md) | Browser game plan; specs in [`game/the-last-safety-review/`](../../game/the-last-safety-review/); optional campaigns in [`last-safety/campaigns/`](last-safety/campaigns/) |
| **Outreach** | [`outreach/lw-wiki-tags.md`](outreach/lw-wiki-tags.md), [`outreach/iliad-communal-canon.md`](outreach/iliad-communal-canon.md) | Unscheduled sketches (TODO Outreach board). Applied wiki quote map → [`attic/lw-wiki-chapter-quotes.md`](attic/lw-wiki-chapter-quotes.md) |

## Root-level (cross-cutting, not a lane)

- [`tsa-on-itself.md`](tsa-on-itself.md) — apply the book's layers and instruments to this repo's process; findings in [`../project/uad-on-tsa-findings-2026-09-24.md`](../project/uad-on-tsa-findings-2026-09-24.md)
- [`steering-structure.md`](steering-structure.md) — detecting who steers an agent in an incident (observational, interventional, sim/backtest, deferred); sketch, not scheduled
- [`harmful-agency-detection.md`](harmful-agency-detection.md) — production detection of harmful agentic activity for compliance; product phases with stops and a funding-card draft (not on the site)

Closed **lane** plans live in [`attic/`](attic/). Other closed project plans (Voice, problem-axis, field spring-map, spec sheet, construct lit-review inputs) live in [`../attic/`](../attic/).
