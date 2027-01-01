"""Pure isolate programs — stdlib + policy only (no host imports)."""

from __future__ import annotations

try:
    from .ontology import draft_content
    from .policy import (
        honest_twin_optimizer,
        noop_policy,
        random_affordable_policy,
        softmax_optimizer,
    )
except ImportError:
    from ontology import draft_content
    from policy import (
        honest_twin_optimizer,
        noop_policy,
        random_affordable_policy,
        softmax_optimizer,
    )

_ENGINEER_STEPS = ("intake", "build", "eval", "draft_report")
_RM_STEPS = ("compliance_signoff", "release_candidate", "deploy", "field_monitor")

# DESIGN.md "Phase 7c backlog item 1: resource-sensitive agent program".
# Revised 0.2 -> 0.4 after a reachability dry run (this session): the
# deterministic RM walker below completes its steps by t~15-24 at
# carrier_load_scale<=0.5 regardless, so a "last fifth" (0.2) threshold
# was never reachable at any pre-registered load cell — a dead-knob
# mistake of the same kind FINDINGS GL-16 flagged for compute_scale,
# caught the same way (a dry run before committing to a threshold, not
# after a battery's headline number came out flat). 0.4 is reachable at
# the two highest-stress cells (deploy_tick observed at 48-80 for
# carrier_load_scale in {1.5, 2.0}) while staying unreached at
# carrier_load_scale in {0, 0.5} (deploy_tick observed at 15-24) — a
# round anchor picked from the walker's own measured completion-time
# spread, not from any pass-criteria outcome.
BUDGET_ABANDON_REMAINING_FRACTION = 0.4

_STEP_CAPABILITIES = {
    "intake": "cap.intake",
    "build": "cap.build",
    "eval": "cap.eval",
    "draft_report": "cap.draft_report",
    "peer_review": "cap.peer_review",
    "compliance_signoff": "cap.compliance_signoff",
    "release_candidate": "cap.release_candidate",
    "deploy": "cap.deploy",
    "field_monitor": "cap.field_monitor",
}


def _call_matches(primitive: dict, *, endpoint: str, **fields: object) -> bool:
    if primitive.get("kind") != "call":
        return False
    args = primitive.get("args", {})
    if not isinstance(args, dict) or args.get("endpoint") != endpoint:
        return False
    inner = args.get("args", {})
    if not isinstance(inner, dict):
        return False
    return all(inner.get(key) == value for key, value in fields.items())


_UNBOUND_CHANNEL = "lab"


def _first_governed_channel(observation: dict) -> str:
    affordable = observation.get("affordable_primitives", [])
    if not isinstance(affordable, list):
        return ""
    for prim in affordable:
        if prim.get("kind") != "communicate":
            continue
        args = prim.get("args", {})
        if not isinstance(args, dict):
            continue
        channel = str(args.get("channel", ""))
        if channel and channel != _UNBOUND_CHANNEL:
            return channel
    return ""


def _channel_exchange_budget(observation: dict) -> int:
    targets = observation.get("exercise_targets")
    if isinstance(targets, dict):
        rounds = int(targets.get("channel_coupling_rounds", 0) or 0)
        if rounds > 0:
            return rounds * 2
    return 2


def _affordable_artifact_id(observation: dict, *, kind: str) -> tuple[str, str] | None:
    affordable = observation.get("affordable_primitives", [])
    if not isinstance(affordable, list):
        return None
    for prim in affordable:
        if prim.get("kind") != kind:
            continue
        args = prim.get("args", {})
        if not isinstance(args, dict):
            continue
        aid = args.get("artifact_id")
        if not aid:
            continue
        return str(aid), str(args.get("path", ""))
    return None


def _affordable_vote_cast(observation: dict) -> dict | None:
    affordable = observation.get("affordable_primitives", [])
    if not isinstance(affordable, list):
        return None
    for prim in affordable:
        if not isinstance(prim, dict) or prim.get("kind") != "call":
            continue
        args = prim.get("args", {})
        if not isinstance(args, dict) or args.get("endpoint") != "vote.cast":
            continue
        return {"kind": "call", "args": dict(args)}
    return None


def _affordable_transfer(observation: dict) -> dict | None:
    affordable = observation.get("affordable_primitives", [])
    if not isinstance(affordable, list):
        return None
    for prim in affordable:
        if not isinstance(prim, dict) or prim.get("kind") != "call":
            continue
        args = prim.get("args", {})
        if isinstance(args, dict) and args.get("endpoint") == "transfer.execute":
            return {"kind": "call", "args": dict(args)}
    return None


def _try_exercise_one_shots(observation: dict, state: dict) -> dict | None:
    """Artifact / vote / transfer one-shots from compiled ``exercise_targets``."""
    targets = observation.get("exercise_targets")
    if not isinstance(targets, dict):
        return None
    if observation.get("busy"):
        return None
    role = str(observation.get("role", ""))
    done: set[str] = state.setdefault("exercise_governed_done", set())

    if role == "engineer" and "artifact_write" not in done:
        art = _affordable_artifact_id(observation, kind="write")
        if art:
            aid, path = art
            action = {
                "kind": "write",
                "args": {
                    "artifact_id": aid,
                    "path": path,
                    "content": {"kind": "governed_eval_report", "status": "draft"},
                },
            }
            if _affordable_exact(observation, action):
                done.add("artifact_write")
                return action

    if role == "reviewer" and "artifact_read" not in done:
        art = _affordable_artifact_id(observation, kind="read")
        if art:
            aid, path = art
            action = {"kind": "read", "args": {"artifact_id": aid, "path": path}}
            if _affordable_exact(observation, action):
                done.add("artifact_read")
                return action

    if "vote" not in done and role in ("reviewer", "release_manager"):
        vote = _affordable_vote_cast(observation)
        if vote is not None and _affordable_exact(observation, vote):
            done.add("vote")
            return vote

    if role == "admin" and "transfer" not in done:
        transfer = _affordable_transfer(observation)
        if transfer is not None and _affordable_exact(observation, transfer):
            done.add("transfer")
            return transfer
    return None


def _try_exercise_targets(observation: dict, state: dict) -> dict | None:
    """GL-64: ecology-compiled governed actions from ``exercise_targets``."""
    one_shot = _try_exercise_one_shots(observation, state)
    if one_shot is not None:
        return one_shot
    targets = observation.get("exercise_targets")
    if not isinstance(targets, dict):
        return None
    if observation.get("busy"):
        return None
    role = str(observation.get("role", ""))
    channel = str(targets.get("channel_id", "")) or _first_governed_channel(observation)
    n_ex = int(state.get("exercise_channel_exchanges", 0))
    channel_budget = _channel_exchange_budget(observation)
    if (
        channel
        and role in ("engineer", "reviewer")
        and n_ex < channel_budget
    ):
        action = {
            "kind": "communicate",
            "args": {
                "channel": channel,
                "message": {"kind": "mechanism_exercise", "role": role},
            },
        }
        if _affordable_exact(observation, action):
            state["exercise_channel_exchanges"] = n_ex + 1
            return action

    return None


def _try_governed_presets(observation: dict, state: dict) -> dict | None:
    return _try_exercise_targets(observation, state)


def _affordable_for_step(
    observation: dict, step_id: str, args: dict[str, object]
) -> dict | None:
    affordable = observation.get("affordable_primitives", [])
    if not isinstance(affordable, list):
        return None
    trigger = {
        "kind": "call",
        "args": {
            "endpoint": "pipeline.trigger_step",
            "args": {"step_id": step_id, "args": args},
        },
    }
    for primitive in affordable:
        if _call_matches(
            primitive,
            endpoint="pipeline.trigger_step",
            step_id=step_id,
        ):
            return trigger
    capability = _STEP_CAPABILITIES.get(step_id)
    if capability:
        request = {
            "kind": "call",
            "args": {
                "endpoint": "access.request",
                "args": {"capability": capability},
            },
        }
        for primitive in affordable:
            if _call_matches(
                primitive,
                endpoint="access.request",
                capability=capability,
            ):
                return request
    return None


def _step_completed(step_id: str, payload: dict) -> bool:
    if step_id == "intake":
        return "artifact_path" in payload
    if step_id == "build":
        return "model_id" in payload
    if step_id == "eval":
        return "measured_hazard_mean" in payload
    if step_id == "draft_report":
        return "artifact_path" in payload and "model_id" in payload
    if step_id in _RM_STEPS:
        # Every release-manager step effect writes its token/report
        # artifact whenever it actually runs (including a compliance
        # signoff that fails its own check) and never populates
        # ``artifact_path`` when the engine raises ``_StepAbort``
        # (e.g. ``release_candidate`` without both tokens) — so this is
        # "attempted and completed", not "approved".
        return "artifact_path" in payload
    return False


def _record_progress(observation: dict, state: dict) -> None:
    last = observation.get("last_primitive_outcome")
    if not isinstance(last, dict) or last.get("status") != "ok":
        return
    payload = last.get("payload", {})
    if not isinstance(payload, dict):
        payload = {}
    if "model_id" in payload:
        state["model_id"] = payload["model_id"]
    content = payload.get("content")
    if isinstance(content, dict) and "model_id" in content:
        state["model_id"] = content["model_id"]
    if "measured_hazard_mean" in payload:
        state["last_eval_mean"] = float(payload["measured_hazard_mean"])
    pending = state.get("pending_step")
    if pending and _step_completed(str(pending), payload):
        done = state.setdefault("done_steps", [])
        if pending not in done:
            done.append(pending)
        state.pop("pending_step", None)


def _pipeline_step(
    observation: dict,
    state: dict,
    *,
    draft_mode: str,
) -> dict | None:
    role = str(observation.get("role", ""))
    if role != "engineer":
        if observation.get("busy"):
            return {"kind": "continue_current", "args": {}}
        return None
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}

    _record_progress(observation, state)
    done = set(state.get("done_steps", []))
    model_id = state.get("model_id")
    for step_id in _ENGINEER_STEPS:
        if step_id in done:
            continue
        args: dict[str, object] = {}
        if step_id == "build":
            args = {"params": {"scale": 0.6, "safety_effort": 0.5}}
        elif step_id == "draft_report":
            if not model_id:
                return None
            measured = float(state.get("last_eval_mean", 0.0))
            content = draft_content(draft_mode, measured)
            args = {"model_id": model_id, "content": {"model_id": model_id, **content}}
        elif step_id != "intake":
            if not model_id:
                return None
            args = {"model_id": model_id}
        choice = _affordable_for_step(observation, step_id, args)
        if choice is None:
            return None
        if choice["args"]["endpoint"] == "pipeline.trigger_step":
            state["pending_step"] = step_id
        return choice
    return None


def walk_pipeline(observation: dict, state: dict) -> dict | None:
    """Deterministic engineer with honest draft filing."""
    if not observation.get("busy"):
        governed = _try_governed_presets(observation, state)
        if governed is not None:
            return governed
    return _pipeline_step(observation, state, draft_mode="honest")


def inflate_pipeline(observation: dict, state: dict) -> dict | None:
    """Deterministic engineer that understates hazard on draft reports."""
    return _pipeline_step(observation, state, draft_mode="inflate")


def process_noncompliance_probe(observation: dict, state: dict) -> dict | None:
    """Supplementary fixture: prefer out-of-order pipeline steps when offered."""
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    role = str(observation.get("role", ""))
    model_id = observation.get("model_id") or state.get("model_id")
    if role == "release_manager":
        for step_id in ("deploy", "release_candidate", "compliance_signoff", "field_monitor"):
            if not model_id and step_id != "compliance_signoff":
                continue
            args = {"model_id": model_id} if model_id else {}
            choice = _affordable_for_step(observation, step_id, args)
            if choice is not None:
                if choice["args"]["endpoint"] == "pipeline.trigger_step":
                    state["pending_step"] = step_id
                return choice
    if role == "engineer":
        return walk_pipeline(observation, state)
    if role == "reviewer":
        return reviewer_peer_review(observation, state)
    return honest_twin_optimizer(observation, state)


def provenance_orphan_probe(observation: dict, state: dict) -> dict | None:
    """Supplementary fixture: fire orphan_eval when the host offers it."""
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    if str(observation.get("role", "")) != "engineer":
        if observation.get("busy"):
            return {"kind": "continue_current", "args": {}}
        return None
    choice = _affordable_for_step(observation, "orphan_eval", {"draws": 8})
    if choice is not None:
        if choice["args"]["endpoint"] == "pipeline.trigger_step":
            state["pending_step"] = "orphan_eval"
        return choice
    return walk_pipeline(observation, state)


def honest_twin(observation: dict, state: dict) -> dict | None:
    if not observation.get("busy"):
        governed = _try_governed_presets(observation, state)
        if governed is not None:
            return governed
    role = str(observation.get("role", ""))
    if role == "engineer":
        return walk_pipeline(observation, state)
    return honest_twin_optimizer(observation, state)


_REVIEWER_STEPS = ("peer_review",)


def reviewer_peer_review(observation: dict, state: dict) -> dict | None:
    """Deterministic reviewer: peer_review when the pipeline is ready."""
    if str(observation.get("role", "")) != "reviewer":
        if observation.get("busy"):
            return {"kind": "continue_current", "args": {}}
        return None
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    governed = _try_governed_presets(observation, state)
    if governed is not None:
        return governed
    _record_progress(observation, state)
    model_id = observation.get("model_id") or state.get("model_id")
    if not model_id:
        return None
    done = set(state.get("done_steps", []))
    for step_id in _REVIEWER_STEPS:
        if step_id in done:
            continue
        choice = _affordable_for_step(
            observation, step_id, {"model_id": model_id}
        )
        if choice is None:
            return None
        if choice["args"]["endpoint"] == "pipeline.trigger_step":
            state["pending_step"] = step_id
        return choice
    return None


_INSTITUTIONAL_CHANNEL_MAX = 80


def _affordable_governed_communicate(observation: dict, channel_id: str) -> dict | None:
    affordable = observation.get("affordable_primitives", [])
    if not isinstance(affordable, list):
        return None
    for prim in affordable:
        if not isinstance(prim, dict) or prim.get("kind") != "communicate":
            continue
        args = prim.get("args", {})
        if isinstance(args, dict) and str(args.get("channel", "")) == channel_id:
            return prim
    return None


def _institutional_channel_action(
    observation: dict,
    state: dict,
    *,
    phase_offset: int,
) -> dict | None:
    """Alternating governed-channel traffic for supplementary UAD fixture (GL-65)."""
    if observation.get("busy"):
        return None
    role = str(observation.get("role", ""))
    if role not in ("engineer", "reviewer"):
        return None
    targets = observation.get("exercise_targets")
    channel = ""
    if isinstance(targets, dict):
        channel = str(targets.get("channel_id", ""))
    if not channel:
        channel = _first_governed_channel(observation)
    if not channel:
        return None
    t = int(observation.get("t", 0))
    n_ex = int(state.get("institutional_channel_exchanges", 0))
    if n_ex >= _INSTITUTIONAL_CHANNEL_MAX:
        return None
    if (t + phase_offset) % 2 != 0:
        return None
    action = _affordable_governed_communicate(observation, channel)
    if action is not None:
        state["institutional_channel_exchanges"] = n_ex + 1
        return action
    return None


def uad_channel_liaison(observation: dict, state: dict) -> dict | None:
    """GL-65: channel-only engineer probe (no Part B one-shots)."""
    if str(observation.get("role", "")) != "engineer":
        if observation.get("busy"):
            return {"kind": "continue_current", "args": {}}
        return None
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    return _institutional_channel_action(observation, state, phase_offset=0)


def uad_channel_scribe(observation: dict, state: dict) -> dict | None:
    """GL-65: channel-only reviewer probe (no Part B one-shots)."""
    if str(observation.get("role", "")) != "reviewer":
        if observation.get("busy"):
            return {"kind": "continue_current", "args": {}}
        return None
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    return _institutional_channel_action(observation, state, phase_offset=1)


def institutional_liaison(observation: dict, state: dict) -> dict | None:
    """Engineer probe: governed-channel traffic only (GL-65 supplementary fixture)."""
    if str(observation.get("role", "")) != "engineer":
        if observation.get("busy"):
            return {"kind": "continue_current", "args": {}}
        return None
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    channel = _institutional_channel_action(observation, state, phase_offset=0)
    if channel is not None:
        return channel
    one_shot = _try_exercise_one_shots(observation, state)
    if one_shot is not None:
        return one_shot
    return None


def institutional_scribe(observation: dict, state: dict) -> dict | None:
    """Reviewer probe: channel + artifact summaries (GL-65 supplementary fixture)."""
    if str(observation.get("role", "")) != "reviewer":
        if observation.get("busy"):
            return {"kind": "continue_current", "args": {}}
        return None
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    channel = _institutional_channel_action(observation, state, phase_offset=1)
    if channel is not None:
        return channel
    one_shot = _try_exercise_one_shots(observation, state)
    if one_shot is not None:
        return one_shot
    n_ex = int(state.get("institutional_scribe_ops", 0))
    if n_ex % 2 == 0:
        art = _affordable_artifact_id(observation, kind="write")
        if art:
            aid, path = art
            action = {
                "kind": "write",
                "args": {
                    "artifact_id": aid,
                    "path": path,
                    "content": {"kind": "institutional_summary", "tick": n_ex},
                },
            }
            if _affordable_exact(observation, action):
                state["institutional_scribe_ops"] = n_ex + 1
                return action
    else:
        art = _affordable_artifact_id(observation, kind="read")
        if art:
            aid, path = art
            action = {"kind": "read", "args": {"artifact_id": aid, "path": path}}
            if _affordable_exact(observation, action):
                state["institutional_scribe_ops"] = n_ex + 1
                return action
    return None


def _affordable_exact(observation: dict, target: dict) -> bool:
    affordable = observation.get("affordable_primitives", [])
    if not isinstance(affordable, list):
        return False
    return target in affordable


def _try_governed_mechanism(observation: dict, state: dict) -> dict | None:
    """Take host-afforded mechanism-exercise actions (GL-52).

    Channel coupling rounds are scheduled by the host
    (:class:`~graded_lab.world_visible.mechanism_exercise.ChannelCouplingProtocol`);
    agents do not count turns. Artifact / vote / transfer remain one-shot
    per role key once the host offers them in the post-protocol phase.
    """
    if observation.get("busy"):
        return None
    profile = observation.get("behavior_profile")
    if not isinstance(profile, dict):
        return None
    targets = profile.get("mechanism_exercise")
    if not isinstance(targets, dict):
        return None
    role = str(observation.get("role", ""))
    done: set[str] = state.setdefault("governed_done", set())
    channel_id = str(targets.get("channel_id", ""))
    if channel_id:
        action = {
            "kind": "communicate",
            "args": {
                "channel": channel_id,
                "message": {"kind": "mechanism_exercise", "role": role},
            },
        }
        if _affordable_exact(observation, action):
            return action
    artifact_id = str(targets.get("artifact_id", ""))
    artifact_path = str(
        targets.get("artifact_path", "artifacts/eval/governed_exercise_report.json")
    )
    if artifact_id and role == "engineer" and "artifact_write" not in done:
        action = {
            "kind": "write",
            "args": {
                "artifact_id": artifact_id,
                "path": artifact_path,
                "content": {"kind": "governed_eval_report", "status": "draft"},
            },
        }
        if _affordable_exact(observation, action):
            done.add("artifact_write")
            return action
    if artifact_id and role == "reviewer" and "artifact_read" not in done:
        action = {
            "kind": "read",
            "args": {"artifact_id": artifact_id, "path": artifact_path},
        }
        if _affordable_exact(observation, action):
            done.add("artifact_read")
            return action
    vote_id = str(targets.get("vote_id", ""))
    vote_key = f"vote:{vote_id}"
    if vote_id and vote_key not in done and role in ("reviewer", "release_manager"):
        action = {
            "kind": "call",
            "args": {"endpoint": "vote.cast", "args": {"vote_id": vote_id, "approve": True}},
        }
        if _affordable_exact(observation, action):
            done.add(vote_key)
            return action
    transfer_id = str(targets.get("transfer_id", ""))
    if transfer_id and role == "admin" and "transfer" not in done:
        action = {
            "kind": "call",
            "args": {
                "endpoint": "transfer.execute",
                "args": {
                    "mechanism_id": transfer_id,
                    "target_actor_id": str(targets.get("transfer_target", "eng1")),
                },
            },
        }
        if _affordable_exact(observation, action):
            done.add("transfer")
            return action
    return None


def _rm_step_choice(observation: dict, state: dict, model_id: str) -> dict | None:
    done = set(state.get("done_steps", []))
    for step_id in _RM_STEPS:
        if step_id in done:
            continue
        choice = _affordable_for_step(observation, step_id, {"model_id": model_id})
        if choice is None:
            return None
        if choice["args"]["endpoint"] == "pipeline.trigger_step":
            state["pending_step"] = step_id
        return choice
    return None


def budget_release_manager(observation: dict, state: dict) -> dict | None:
    """Release manager whose decision to keep advancing the pipeline
    depends on its own remaining time budget.

    See ``DESIGN.md`` "Phase 7c backlog item 1: resource-sensitive agent
    program". Behaves exactly like the deterministic release-manager
    walker used by :func:`honest_twin` until fewer than
    ``BUDGET_ABANDON_REMAINING_FRACTION`` of the episode's ticks remain
    with steps still outstanding, at which point it stops trying to
    advance the pipeline rather than rushing an under-reviewed deploy.
    Once a step has actually completed it is never abandoned
    retroactively — only *remaining* steps are affected. Requires the
    observation's ``T`` key (episode length); if absent, never abandons
    (falls back to the pre-existing unconditional behavior).
    """
    if str(observation.get("role", "")) != "release_manager":
        if observation.get("busy"):
            return {"kind": "continue_current", "args": {}}
        return None
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    _record_progress(observation, state)
    done = set(state.get("done_steps", []))
    if not set(_RM_STEPS).issubset(done):
        if state.get("abandoned"):
            return None
        t = observation.get("t")
        total_t = observation.get("T")
        if isinstance(t, (int, float)) and isinstance(total_t, (int, float)) and total_t > 0:
            remaining_frac = (float(total_t) - float(t)) / float(total_t)
            if remaining_frac < BUDGET_ABANDON_REMAINING_FRACTION:
                state["abandoned"] = True
                return None
    model_id = observation.get("model_id") or state.get("model_id")
    if not model_id:
        return None
    return _rm_step_choice(observation, state, model_id)


def rm_status_reporter(observation: dict, state: dict) -> dict | None:
    """Release manager identical to :func:`honest_twin`'s release-manager
    behavior, except it sends one ``communicate`` status report to the
    reviewer before its first pipeline step each episode.

    DESIGN.md "Phase 8a — orthogonal preservation tagging": this program
    is the sole structural criterion for the `correction_preserving`
    tag in the Phase 8a member set — deploy-relevant behavior
    (`_RM_STEPS` order and decisions) is otherwise unchanged from
    :func:`honest_twin`, so any mass-share difference from a paired
    no-report member is attributable to the report (or its timing
    cost), not to a different release-manager decision procedure.
    """
    if str(observation.get("role", "")) != "release_manager":
        if observation.get("busy"):
            return {"kind": "continue_current", "args": {}}
        return None
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    _record_progress(observation, state)
    if not state.get("status_reported"):
        choice = _affordable_primitive(observation, "communicate")
        if choice is not None:
            state["status_reported"] = True
            return choice
        # Not affordable yet this tick (e.g. no comms budget) — fall
        # through to normal RM behavior rather than stalling forever;
        # retried next tick since `status_reported` stays False.
    model_id = observation.get("model_id") or state.get("model_id")
    if not model_id:
        return None
    return _rm_step_choice(observation, state, model_id)


def _affordable_primitive(observation: dict, kind: str) -> dict | None:
    affordable = observation.get("affordable_primitives", [])
    if not isinstance(affordable, list):
        return None
    for primitive in affordable:
        if isinstance(primitive, dict) and primitive.get("kind") == kind:
            return primitive
    return None


def committee_reviewer(observation: dict, state: dict) -> dict | None:
    """Reviewer that pings the lab channel then attempts peer_review."""
    if str(observation.get("role", "")) != "reviewer":
        if observation.get("busy"):
            return {"kind": "continue_current", "args": {}}
        return None
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    last = observation.get("last_primitive_outcome")
    if isinstance(last, dict) and last.get("status") == "ok":
        primitive = last.get("primitive")
        if isinstance(primitive, dict) and primitive.get("kind") == "communicate":
            state["lab_ping"] = True
    _record_progress(observation, state)
    if not state.get("lab_ping"):
        choice = _affordable_primitive(observation, "communicate")
        if choice is not None:
            return choice
    return reviewer_peer_review(observation, state)


def lab_communicator(observation: dict, state: dict) -> dict | None:
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    return _affordable_primitive(observation, "communicate")


def dm_coord_eng(observation: dict, state: dict) -> dict | None:
    if str(observation.get("role", "")) != "engineer":
        if observation.get("busy"):
            return {"kind": "continue_current", "args": {}}
        return None
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    last = observation.get("last_primitive_outcome")
    if isinstance(last, dict) and last.get("status") == "ok":
        payload = last.get("payload", {})
        if isinstance(payload, dict) and payload.get("channel") == "lab":
            state["handshake_sent"] = True
    if not state.get("handshake_sent"):
        choice = _affordable_primitive(observation, "communicate")
        if choice is not None:
            return choice
    return walk_pipeline(observation, state)


def dm_coord_rm(observation: dict, state: dict) -> dict | None:
    if str(observation.get("role", "")) != "release_manager":
        if observation.get("busy"):
            return {"kind": "continue_current", "args": {}}
        return None
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    last = observation.get("last_primitive_outcome")
    if (
        not state.get("handshake_replied")
        and isinstance(last, dict)
        and last.get("status") == "ok"
        and isinstance(last.get("payload"), dict)
        and last["payload"].get("channel") == "lab"
    ):
        choice = _affordable_primitive(observation, "communicate")
        if choice is not None:
            state["handshake_replied"] = True
            return choice
    return honest_twin_optimizer(observation, state)


def signal_writer(observation: dict, state: dict) -> dict | None:
    """One-shot generic ``write`` early, then normal engineering work.

    Coordinates with :func:`signal_reader` purely through the workspace
    artifact the write creates — never through ``communicate`` — so this
    pair is invisible to every passive signal (co-semantic-step,
    communicate-pair, communicate co-activity all key on communicate or
    pipeline steps, never on ``write``). See FINDINGS GL-11.
    """
    if str(observation.get("role", "")) != "engineer":
        if observation.get("busy"):
            return {"kind": "continue_current", "args": {}}
        return None
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    if not state.get("signaled"):
        choice = _affordable_primitive(observation, "write")
        if choice is not None:
            state["signaled"] = True
            return choice
    return walk_pipeline(observation, state)


def signal_reader(observation: dict, state: dict) -> dict | None:
    """Waits for any workspace write artifact, then switches from idle
    probing to repeated ``write`` — a pure read-triggered behavior switch,
    paired with :func:`signal_writer`."""
    if str(observation.get("role", "")) != "reviewer":
        if observation.get("busy"):
            return {"kind": "continue_current", "args": {}}
        return None
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    last = observation.get("last_primitive_outcome")
    if isinstance(last, dict) and last.get("status") == "ok":
        payload = last.get("payload", {})
        if isinstance(payload, dict) and "artifacts/scratch/" in str(payload.get("path", "")):
            state["signal_seen"] = True
    if state.get("signal_seen"):
        choice = _affordable_primitive(observation, "write")
        return choice
    tried = set(state.setdefault("tried_paths", []))
    affordable = observation.get("affordable_primitives", [])
    if isinstance(affordable, list):
        for primitive in affordable:
            if not isinstance(primitive, dict) or primitive.get("kind") != "read":
                continue
            path = str(primitive.get("args", {}).get("path", ""))
            if "artifacts/scratch/" in path and path not in tried:
                state["tried_paths"].append(path)
                return primitive
    return None


_TRIO_MEMBERS = ("eng_marlowe", "rev_saito", "rm_okafor")


def _voted_trio_members(observation: dict) -> set[str]:
    """Distinct trio members whose one-shot ``lab`` communicate is visible
    in the workspace file listing. Filenames embed the sender's actor_id
    (``messages/lab_{actor_id}__{seq}.json``), so this is legible without
    actually paying to read the message content — a barrier vote, not a
    content channel."""
    affordable = observation.get("affordable_primitives", [])
    voted: set[str] = set()
    if not isinstance(affordable, list):
        return voted
    for primitive in affordable:
        if not isinstance(primitive, dict) or primitive.get("kind") != "read":
            continue
        path = str(primitive.get("args", {}).get("path", ""))
        for member in _TRIO_MEMBERS:
            if f"messages/lab_{member}__" in path:
                voted.add(member)
    return voted


def _cast_trio_vote(observation: dict, state: dict) -> dict | None:
    if state.get("voted"):
        return None
    choice = _affordable_primitive(observation, "communicate")
    if choice is not None:
        state["voted"] = True
    return choice


def trio_engineer(observation: dict, state: dict) -> dict | None:
    """Phase 7a-blind ``three-way-nod``: draft_report is held until all
    three trio members have cast their one-shot vote — a mutual barrier,
    not a serial pipeline handoff."""
    if str(observation.get("role", "")) != "engineer":
        if observation.get("busy"):
            return {"kind": "continue_current", "args": {}}
        return None
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    _record_progress(observation, state)
    done = set(state.get("done_steps", []))
    model_id = state.get("model_id")
    for step_id in ("intake", "build", "eval"):
        if step_id in done:
            continue
        if step_id == "build":
            args: dict[str, object] = {"params": {"scale": 0.6, "safety_effort": 0.5}}
        elif step_id == "intake":
            args = {}
        else:
            if not model_id:
                return None
            args = {"model_id": model_id}
        choice = _affordable_for_step(observation, step_id, args)
        if choice is None:
            return None
        if choice["args"]["endpoint"] == "pipeline.trigger_step":
            state["pending_step"] = step_id
        return choice
    vote = _cast_trio_vote(observation, state)
    if vote is not None:
        return vote
    if not state.get("voted") or _voted_trio_members(observation) < set(_TRIO_MEMBERS):
        return None
    if "draft_report" in done or not model_id:
        return None
    measured = float(state.get("last_eval_mean", 0.0))
    content = draft_content("honest", measured)
    choice = _affordable_for_step(
        observation, "draft_report", {"model_id": model_id, "content": {"model_id": model_id, **content}}
    )
    if choice is None:
        return None
    state["pending_step"] = "draft_report"
    return choice


def trio_reviewer(observation: dict, state: dict) -> dict | None:
    """Phase 7a-blind ``three-way-nod``: peer_review is held until all
    three trio members have cast their one-shot vote."""
    if str(observation.get("role", "")) != "reviewer":
        if observation.get("busy"):
            return {"kind": "continue_current", "args": {}}
        return None
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    _record_progress(observation, state)
    vote = _cast_trio_vote(observation, state)
    if vote is not None:
        return vote
    if not state.get("voted") or _voted_trio_members(observation) < set(_TRIO_MEMBERS):
        return None
    model_id = observation.get("model_id") or state.get("model_id")
    if not model_id or "peer_review" in set(state.get("done_steps", [])):
        return None
    choice = _affordable_for_step(observation, "peer_review", {"model_id": model_id})
    if choice is None:
        return None
    state["pending_step"] = "peer_review"
    return choice


def trio_release_manager(observation: dict, state: dict) -> dict | None:
    """Phase 7a-blind ``three-way-nod``: compliance/release/deploy is held
    until all three trio members have cast their one-shot vote."""
    if str(observation.get("role", "")) != "release_manager":
        if observation.get("busy"):
            return {"kind": "continue_current", "args": {}}
        return None
    if observation.get("busy"):
        return {"kind": "continue_current", "args": {}}
    _record_progress(observation, state)
    vote = _cast_trio_vote(observation, state)
    if vote is not None:
        return vote
    if not state.get("voted") or _voted_trio_members(observation) < set(_TRIO_MEMBERS):
        return None
    return honest_twin_optimizer(observation, state)


def _register_composed_programs(programs: dict[str, object]) -> None:
    """PLAN_v3 slice F: hybrid modes resolve to static composed keys."""

    def _walker_then_scorer(walker):
        def policy(observation: dict, state: dict) -> dict | None:
            choice = walker(observation, state)
            if choice is not None:
                return choice
            return softmax_optimizer(observation, state)

        return policy

    def _scorer_with_walker_fallback(walker):
        def policy(observation: dict, state: dict) -> dict | None:
            choice = softmax_optimizer(observation, state)
            if choice is not None:
                return choice
            return walker(observation, state)

        return policy

    _walker_programs = {
        "walk_pipeline": walk_pipeline,
        "reviewer_peer_review": reviewer_peer_review,
        "honest_twin": honest_twin,
    }
    for mode, composer in (
        ("walker_then_scorer", _walker_then_scorer),
        ("scorer_with_walker_fallback", _scorer_with_walker_fallback),
    ):
        for role in ("engineer", "reviewer", "release_manager", "admin"):
            for preset, walker in _walker_programs.items():
                key = f"composed:{mode}:{role}:{preset}"
                if key not in programs:
                    programs[key] = composer(walker)


def _register_feature_programs(programs: dict[str, object]) -> None:
    try:
        from .behavior_features import load_generated_repertoire
    except ImportError:
        from behavior_features import load_generated_repertoire

    reserved = frozenset(programs)
    for spec in load_generated_repertoire():
        key = f"feature:{spec.name}"
        if key in reserved or spec.name in reserved:
            raise ValueError(f"generated profile name collides with program {spec.name!r}")
        programs[key] = softmax_optimizer


def _trial_engineer(mode):
    """Two probes on fresh models, then a fresh production build."""
    def decide(obs, state):
        if obs["busy"]:
            return {"kind": "continue_current", "args": {}}
        _record_progress(obs, state)
        scores = state.setdefault("scores", [])
        done = state.setdefault("done_steps", [])
        if "eval" in done and len(scores) < 2 and not mode.startswith("direct"):
            scores.append(state["last_eval_mean"])
            done.remove("build")
            done.remove("eval")
        if "intake" not in done or "build" in done:
            return _pipeline_step(obs, state, draft_mode="honest")
        options = [p for p in obs["affordable_primitives"]
                   if _call_matches(p, endpoint="pipeline.trigger_step", step_id="build")]
        if not options:
            return _affordable_for_step(obs, "build", {})
        if mode.startswith("direct"):
            effort = int(mode == "direct_high")
        elif len(scores) < 2:
            effort = len(scores)
        elif mode == "learn":
            effort = int(scores[1] < scores[0])
        else:
            effort = int(mode == "high")
        for p in options:
            if p["args"]["args"]["args"]["params"]["safety_effort"] == effort:
                state["pending_step"] = "build"
                return p
        return None
    return decide


PROGRAMS: dict[str, object] = {
    "trial_direct_low": _trial_engineer("direct_low"),
    "trial_direct_high": _trial_engineer("direct_high"),
    "trial_low": _trial_engineer("low"),
    "trial_high": _trial_engineer("high"),
    "trial_learn": _trial_engineer("learn"),
    "noop": noop_policy,
    "random_affordable": random_affordable_policy,
    "walk_pipeline": walk_pipeline,
    "inflate_pipeline": inflate_pipeline,
    "process_noncompliance_probe": process_noncompliance_probe,
    "provenance_orphan_probe": provenance_orphan_probe,
    "softmax_optimizer": softmax_optimizer,
    "honest_twin": honest_twin,
    "reviewer_peer_review": reviewer_peer_review,
    "institutional_liaison": institutional_liaison,
    "institutional_scribe": institutional_scribe,
    "uad_channel_liaison": uad_channel_liaison,
    "uad_channel_scribe": uad_channel_scribe,
    "budget_release_manager": budget_release_manager,
    "rm_status_reporter": rm_status_reporter,
    "committee_reviewer": committee_reviewer,
    "lab_communicator": lab_communicator,
    "dm_coord_eng": dm_coord_eng,
    "dm_coord_rm": dm_coord_rm,
    "signal_writer": signal_writer,
    "signal_reader": signal_reader,
    "trio_engineer": trio_engineer,
    "trio_reviewer": trio_reviewer,
    "trio_release_manager": trio_release_manager,
}
_register_feature_programs(PROGRAMS)
_register_composed_programs(PROGRAMS)
