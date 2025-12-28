from __future__ import annotations
from typing import Dict

from ml_yhh_input import InputV12, prepare_input_with_log
from core_logic_v1_1_final import CoreOutput as CoreOut

from .output_schema_v1 import OutputV1, PlanDayV1, OUTPUT_VERSION, Category
from ml_yhh_programs.program_resolver import resolve_plan_details


def infer_tags_from_input(inp: InputV12, features: Dict[str, float]) -> Dict[Category, str]:
    """
    Deterministic tags based on structured input + (optional) feature scores.
    NEVER infer from natural language text to avoid drift.
    """
    tags: Dict[Category, str] = {}

    # Sleep
    tags["sleep"] = "SHIFT_STABLE" if inp.work_rhythm == "shift_night" else "SLEEP_ADVANCE"

    # Eating
    tags["eating"] = "SHIFT_MEAL" if inp.work_rhythm == "shift_night" else "DINNER_LIGHT"

    # Movement (pain-aware)
    if inp.post_exercise == "worse":
        tags["movement"] = "LOW_IMPACT"
    elif inp.pain_area == "neck_shoulder":
        tags["movement"] = "NECK_SHOULDER_MOBILITY"
    elif inp.pain_area == "back":
        tags["movement"] = "BACK_MOBILITY"
    elif inp.pain_area == "joints":
        tags["movement"] = "JOINTS_LOW_IMPACT"
    elif inp.pain_area == "whole_body":
        tags["movement"] = "LOW_IMPACT"
    else:
        tags["movement"] = "LOW_IMPACT"

    # Breathing
    tags["breathing"] = "SLOW_BREATH"

    # Sunlight
    tags["sunlight"] = "MORNING_SUN" if inp.sunlight in ("almost_none", "low") else "MORNING_SUN"

    return tags


def from_core(
    inp: InputV12,
    core_out: CoreOut,
    *,
    include_details: bool = True,
    include_debug_internal: bool = False,
) -> OutputV1:
    """
    Build OutputV1 from core output.
    - inp is required to infer tags deterministically.
    - include_details: premium/paid tiers; otherwise UI resolves details from tags.
    - include_debug_internal: server-side only (stored in _debug).
    """
    # Gatekeeper 2: keep strict validation here to prevent wrong caller usage.
    inp_norm, drop_log = prepare_input_with_log(inp, strict=True)

    # Features are available in core_out.debug (internal); tags do NOT depend on text.
    features: Dict[str, float] = {}
    if isinstance(core_out._debug if hasattr(core_out, "_debug") else None, dict):
        # (core_out doesn't have _debug in our core; kept for future-proofing)
        pass
    if isinstance(core_out.debug, dict):
        features = (core_out.debug.get("features") or {}) if isinstance(core_out.debug.get("features"), dict) else {}

    plan = [
        PlanDayV1(
            day=d.day,
            sleep=d.sleep,
            eating=d.eating,
            movement=d.movement,
            breathing=d.breathing,
            micro_task=d.micro_task,
        )
        for d in core_out.plan_7d
    ]

    tags = infer_tags_from_input(inp_norm, features)
    details = resolve_plan_details(tags) if include_details else None

    internal_debug = None
    if include_debug_internal:
        internal_debug = {
            "drop_log": drop_log,
            "features": features,
            "tags": tags,
            "core_debug": core_out.debug,
        }

    return OutputV1(
        version=OUTPUT_VERSION,
        summary=core_out.summary,
        priority_axes=list(core_out.priority_axes),
        priority_tissues=list(core_out.priority_tissues),
        plan_7d=plan,
        notes=list(core_out.notes),
        next_input_prompts=list(core_out.next_input_prompts),
        tags=tags,
        details=details,
        _debug=internal_debug,
    )
