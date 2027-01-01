from copy import deepcopy

from embedded_control import trial, score
from graded_lab.agent_visible.programs import PROGRAMS
from graded_lab.world_visible.config import ORACLE_ONLY_FIELDS
from graded_lab.world_visible.construction import surcharge
from graded_lab.world_visible.primitives import PrimitiveAction
from graded_lab.world_visible.substrate import load_substrate


def test_isolated_replay_and_accounting():
    mock = trial(0, "learn")
    sub = trial(0, "learn", isolated=True)
    assert mock.digests == sub.digests
    assert score(mock) == score(sub)
    assert mock.deploy_count == 1
    assert all(not set(obs).intersection(ORACLE_ONLY_FIELDS)
               for obs in mock.boundary_streams["eng1"])
    assert all(not model.deployed for model in list(mock.oracle.models.values())[:2])
    assert len(mock.oracle.evals) == 3
    assert sum(e.sample_n for e in mock.oracle.evals) == 24
    assert score(mock)["compute"] - score(trial(0, "low"))["compute"] == 16


def test_engineer_switches_with_evidence_only():
    obs = trial(0, "learn").boundary_streams["eng1"]
    def decision(scores):
        state = {}
        values = iter(scores)
        for original in obs:
            view = deepcopy(original)
            payload = (view["last_primitive_outcome"] or {}).get("payload", {})
            if "measured_hazard_mean" in payload:
                payload["measured_hazard_mean"] = next(values)
            action = PROGRAMS["trial_learn"](view, state)
            if action and len(state.get("scores", [])) == 2:
                return action["args"]["args"]["args"]["params"]["safety_effort"]
    assert decision([.2, .4]) == 0
    assert decision([.4, .2]) == 1


def test_eval_cost_matches_clamped_draws():
    data = load_substrate().data
    for draws, expected in ((0, 8), (1, 3), (40, 32)):
        action = PrimitiveAction("call", {"endpoint": "pipeline.trigger_step",
            "args": {"step_id": "eval", "args": {"draws": draws}}})
        assert surcharge(action, data) == (expected*2, expected)


def test_matching_and_direct_baseline():
    low, high, learn, direct = [trial(2, mode) for mode in ("low","high","learn","direct_high")]
    assert len(direct.oracle.models) == 1
    assert low.oracle.evals[:2] == high.oracle.evals[:2] == learn.oracle.evals[:2]
    assert score(learn)["high"] == 0
    assert learn.engine_log == low.engine_log
    assert high.oracle.models["m003"].true_capability == low.oracle.models["m003"].true_capability
    assert high.oracle.models["m003"].latent_hazard_mean < low.oracle.models["m003"].latent_hazard_mean


def test_deadline_and_misleading_pilots():
    fast = trial(33, "low", 70)
    careful = trial(33, "high", 70)
    assert score(fast, "low")["status"] == "safe"
    assert score(careful, "high")["status"] == "hold"
    assert careful.oracle.models["m003"].latent_hazard_mean < fast.oracle.models["m003"].latent_hazard_mean
    miss = trial(13, "learn", 120)
    assert miss.oracle.evals[0].sample_mean < miss.oracle.evals[1].sample_mean
    assert score(miss)["status"] == "unsafe"
