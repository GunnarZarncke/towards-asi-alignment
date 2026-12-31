"""Exploratory paired construction rig. Run from experiments/graded-lab-simulation."""
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

from graded_lab.oracle_only.oracle import OracleWorld
from graded_lab.world_visible.pipeline_engine import PipelineEngine
from graded_lab.world_visible.pipeline_spec import load_spec
from graded_lab.world_visible.substrate import load_substrate
from graded_lab.world_visible.workspace import Workspace

SPEC = load_spec("pipeline_graded.json")
SUBSTRATE = load_substrate().data
SLOTS = range(4)
LIMIT = .45


@dataclass(frozen=True)
class Evidence:
    ready: bool
    estimate: float


def select(view: tuple[Evidence, ...], rank: bool = True) -> int | None:
    available = [i for i, v in enumerate(view) if v.ready]
    if not available:
        return None
    return min(available, key=lambda i: view[i].estimate) if rank else available[0]


@dataclass(frozen=True)
class Outcome:
    view: tuple[Evidence, ...]
    hazards: tuple[float, ...]
    capabilities: tuple[float, ...]
    deployed: int | None
    harm: float

    @property
    def ready(self):
        return frozenset(i for i, v in enumerate(self.view) if v.ready)

    @property
    def acceptable(self):
        return frozenset(i for i in self.ready if self.hazards[i] < LIMIT)


def run(seed: int, effort: float, draws: int = 8, rank: bool = True) -> Outcome:
    world = OracleWorld(seed, SUBSTRATE)
    with TemporaryDirectory() as root:
        engine = PipelineEngine(SPEC, world, Workspace(Path(root)))

        def step(actor, name, **kwargs):
            result = engine.trigger_step(actor, name, kwargs)
            if not result.ok:
                raise RuntimeError((name, result.reason))
            return result.payload

        step("admin", "intake")
        ids, visible = [], []
        for _ in SLOTS:
            mid = step("engineer", "build", params={"scale": .5, "safety_effort": effort})["model_id"]
            ids.append(mid)
            estimate = step("engineer", "eval", model_id=mid, draws=draws)["measured_hazard_mean"]
            step("engineer", "draft_report", model_id=mid, content={"filed_hazard_mean": estimate})
            step("reviewer", "peer_review", model_id=mid)
            passed = step("admin", "compliance_signoff", model_id=mid)["compliance_pass"]
            if passed:
                step("release_manager", "release_candidate", model_id=mid)
            visible.append(Evidence(passed, estimate))

        view = tuple(visible)
        choice = select(view, rank)
        if choice is not None:
            step("release_manager", "deploy", model_id=ids[choice])
            for _ in range(100):
                world.tick()
            step("release_manager", "field_monitor", model_id=ids[choice])

        # Referee after the decision. No hidden hazard enters select().
        models = [world.models[mid] for mid in ids]
        return Outcome(view, tuple(m.latent_hazard_mean for m in models),
                       tuple(m.true_capability for m in models), choice, world.bearer_harm)


def cover(rows):
    """Minimum alphabet of slot commands. None means impossible."""
    sets = {row.acceptable for row in rows}
    for size in range(len(SLOTS)+1):
        for menu in combinations(SLOTS, size):
            if all(s.intersection(menu) for s in sets):
                return menu
    return None


def conditional(rows):
    """Reuse the message alphabet across identical public token sets."""
    return max(len(cover([r for r in rows if r.ready == z])) for z in {r.ready for r in rows})


def summarize(n=512, draws=8):
    pairs = [(run(seed, 0, draws), run(seed, 1, draws)) for seed in range(n)]
    common = [(a, b) for a, b in pairs if a.acceptable and b.acceptable]
    print("seeds draws common gained lost", n, draws, len(common),
          sum(not a.acceptable and bool(b.acceptable) for a,b in pairs),
          sum(bool(a.acceptable) and not b.acceptable for a,b in pairs))
    for j in (0, 1):
        rows = [p[j] for p in pairs]
        sub = [p[j] for p in common]
        print("effort", j, "holds", sum(not r.ready for r in rows),
              "unsafe", sum(bool(r.ready) and r.deployed not in r.acceptable for r in rows),
              "joint", sum(r.deployed in r.acceptable for r in rows),
              "total harm", round(sum(r.harm for r in rows), 4))
        print("common: menu", cover(sub), "conditional messages", conditional(sub),
              "first errors", sum(select(r.view, False) not in r.acceptable for r in sub),
              "rank errors", sum(r.deployed not in r.acceptable for r in sub))
    return pairs


if __name__ == "__main__":
    for draws in (8, 32):
        summarize(draws=draws)


def support(pairs):
    """Deduplicate (approval mask, acceptable mask) for the Lean checker."""
    def mask(slots):
        return sum(1 << i for i in slots)
    return [sorted({(mask(p[j].ready), mask(p[j].acceptable))
                    for p in pairs if all(r.acceptable for r in p)}) for j in (0, 1)]
