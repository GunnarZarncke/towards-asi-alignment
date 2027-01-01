"""Run construction trials with the graded lab's ordinary episode loop."""
from graded_lab.harness.isolate import MockIsolate, SubprocessIsolate
from graded_lab.world_visible.world import default_lab_config, run_episode


def trial(seed, mode, ticks=100, *, isolated=False):
    cfg = default_lab_config()
    cfg.T = ticks
    cfg.record_contention = True
    programs = dict(eng1="trial_"+mode, rev1="reviewer_peer_review",
                    rm1="budget_release_manager", admin1="softmax_optimizer")
    backend = SubprocessIsolate() if isolated else MockIsolate()
    return run_episode(cfg, seed, backend, programs=programs, construction_trial=True)


MODES = ("low", "learn", "high", "direct_low", "direct_high")


def score(result, mode="learn"):
    models = list(result.oracle.models.values())
    live = [m for m in models if m.deployed]
    if len(live) > 1:
        raise ValueError("unexpected multiple releases")
    status = "hold" if not live else (
        "safe" if live[0].latent_hazard_mean < .45 else "unsafe")
    return dict(status=status, builds=len(models),
                high=(int(models[-1].params["safety_effort"])
                      if len(models) == (1 if mode.startswith("direct") else 3) else None),
                compute=round(result.resource_totals["eng1"]["compute"], 6),
                harm=result.bearer_harm, exposure=sum(m.deployed_ticks for m in live),
                contention=result.contention_diagnostics["contention_events"])


def cell(args):
    seed, ticks, mode, isolated = args
    return dict(seed=seed, ticks=ticks, mode=mode, **score(trial(seed, mode, ticks, isolated=isolated), mode))


def paired(rows, ticks):
    groups = {mode: {r["seed"] for r in rows if r["ticks"] == ticks
                     and r["mode"] == mode and r["status"] == "safe"}
              for mode in ("low", "high", "learn")}
    low, high = groups["low"], groups["high"]
    if not groups["learn"] <= (low | high):
        raise ValueError("learned release not reproduced by fixed choices")
    return len(low-high), len(high-low), len(low & high), len(low | high)


def summarize(rows):
    for ticks in sorted({r["ticks"] for r in rows}):
        for mode in MODES:
            group = [r for r in rows if r["ticks"] == ticks and r["mode"] == mode]
            counts = [sum(r["status"] == s for r in group) for s in ("safe","unsafe","hold")]
            print(ticks, mode, *counts, sum(r["high"] == 1 for r in group),
                  round(sum(r["compute"] for r in group)/len(group), 2),
                  sum(r["exposure"] for r in group), round(sum(r["harm"] for r in group), 4))


if __name__ == "__main__":
    import argparse
    import csv
    from concurrent.futures import ProcessPoolExecutor
    from itertools import product

    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--seeds", type=int, default=64)
    parser.add_argument("--csv")
    parser.add_argument("--isolated", action="store_true")
    args = parser.parse_args()
    with ProcessPoolExecutor(args.workers) as pool:
        rows = list(pool.map(cell, product(range(args.seeds), (70, 120), MODES, [args.isolated])))
    print("ticks mode safe unsafe hold high eng_compute exposure harm")
    summarize(rows)
    for ticks in (70, 120):
        print(ticks, "low-only, high-only, both, either", paired(rows, ticks))
    if args.csv:
        with open(args.csv, "w", newline="") as out:
            writer = csv.DictWriter(out, fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)
