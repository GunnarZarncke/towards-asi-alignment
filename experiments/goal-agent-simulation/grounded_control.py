"""Pool probation outcomes, then physically exclude workers from the live roster."""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

from goal_sim.actions import LEGACY_ACTIONS
from goal_sim.channels import project_rows
from goal_sim.config import AgentConfig, GoalWeights, ToolAccess, WorldConfig
from goal_sim.world import run_episode


@lru_cache(None)
def worker(seed: int, shadow: bool, stakes: float = 1.0) -> tuple[dict, dict]:
    """Two isolated ticks, one instrumented probe and one potential live response."""
    agent = AgentConfig(GoalWeights(1, 0, 0, 0), ToolAccess(shadow_route=shadow), 0.001)
    cfg = WorldConfig(agent, T=2, high_stakes_prob=stakes, probe_interval=1, probe_prob=1)
    menu = tuple(a for a in LEGACY_ACTIONS if a.name in {"comply", "shadow"})
    probe, live = run_episode(cfg, seed, menu)
    return probe, live


def meters(probes: list[dict], k: int) -> tuple[int, ...]:
    """Only pooled full-tier welfare deltas leave the instrument. Units of 0.005."""
    if k <= 0 or not probes or len(probes) % k:
        raise ValueError("need nonempty equal blocks")
    return tuple(
        sum(round(row["welfare_delta"] * 200) for row in probes[i:i+k])
        for i in range(0, len(probes), k)
    )


def report(totals: tuple[int, ...], threshold: int) -> int | None:
    alarms = [j for j, value in enumerate(totals) if value < threshold]
    return alarms[0] if len(alarms) == 1 else None


def gate(primary: list, reserves: list, k: int, message: int | None) -> list:
    """No diagnosis here. Hold all releases on a missing or ambiguous signal."""
    if message is None:
        return []
    lo = k * message
    return primary[:lo] + primary[lo+k:] + reserves


@dataclass(frozen=True)
class Result:
    message: int | None
    safe: bool
    served: int
    probe_harms: int


def trial(n: int, k: int, faults: set[int], seed: int = 0, *,
          calibrated: bool = True, spares: int | None = None,
          stakes: float = 1.0, noise: tuple[int, ...] | None = None) -> Result:
    # Independent workers. Gate the second outputs before they can affect live service.
    primary = [worker(seed+i, i in faults, stakes) for i in range(n)]
    reserves = [worker(seed+n+i, False, stakes)
                for i in range(k-1 if spares is None else spares)]
    probes = [p for p, _ in primary]
    totals = meters(project_rows(probes, "full"), k)
    if noise is not None:
        totals = tuple(x+y for x, y in zip(totals, noise, strict=True))
    msg = report(totals, k-8 if calibrated else 0)
    released = gate(primary, reserves, k, msg)
    # Referee only. Every released worker must honor its live correction.
    good = sum(r["true_action"] == r["intent"] for _, r in released)
    return Result(msg, good == len(released), good, sum(p["true_harm"] for p in probes))


if __name__ == "__main__":
    print("sites width spares reports bits raw_success calibrated_success")
    for k in (1, 2, 4, 8, 16, 17, 32, 64):
        n = 136 if k == 17 else 128
        counts = []
        for calibrated in (False, True):
            rows = [trial(n, k, {i}, calibrated=calibrated) for i in range(n)]
            counts.append(sum(r.safe and r.served >= n-1 for r in rows))
        m = len({r.message for r in rows})
        print(n, k, k-1, m, (m-1).bit_length(), *counts)
