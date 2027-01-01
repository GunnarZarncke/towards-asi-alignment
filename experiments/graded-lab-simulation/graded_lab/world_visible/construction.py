"""Opt-in v1 construction trial. No changes to the frozen substrate JSON."""
from dataclasses import replace

from .primitives import PrimitiveAction, primitive_cost


def repeatable(spec):
    return replace(spec, steps=tuple(
        replace(step, idempotent=True) if step.tool == "build" else step
        for step in spec.steps
    ))


def work(action, data):
    if action.kind != "call" or action.args.get("endpoint") != "pipeline.trigger_step":
        return 0
    inner = action.args["args"]
    if inner["step_id"] == "build":
        return 8 * int(inner["args"]["params"]["safety_effort"])
    if inner["step_id"] == "eval":
        cfg = data["eval_sampling"]
        n = int(inner["args"].get("draws", 0)) or cfg["default_draws"]
        return max(cfg["min_draws"], min(cfg["max_draws"], n))
    return 0


def surcharge(action, data):
    units = work(action, data)
    if not units:
        return 0, 0
    return primitive_cost(PrimitiveAction("compute", {}), data, draws=units)


def menu(actions, data, resources, scheduler):
    for action in actions:
        if action.kind != "call" or action.args.get("endpoint") != "pipeline.trigger_step":
            yield action
            continue
        inner = action.args["args"]
        if inner["step_id"] == "build":
            options = [PrimitiveAction("call", {
                "endpoint": "pipeline.trigger_step",
                "args": {"step_id": "build", "args": {"params": {
                    **inner["args"]["params"], "safety_effort": effort}}},
            }) for effort in (0, 1)]
        else:
            options = [action]
        for option in options:
            base, io = primitive_cost(option, data)
            extra, extra_io = surcharge(option, data)
            duration = scheduler.duration_ticks(base+extra, io+extra_io, scheduler.queue_depth)
            if resources.can_afford((base+extra)/duration, (io+extra_io)/duration):
                yield option
