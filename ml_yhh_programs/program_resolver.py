from __future__ import annotations
from typing import Any, Dict, Literal

from .program_registry import get_program

# Program layer MUST NOT import output layer (avoid circular dependency)
Category = Literal["sleep", "eating", "movement", "breathing", "sunlight"]
ProgramDetails = Dict[Category, Dict[str, Any]]


def _ensure_defaults(category: Category, detail: Dict[str, Any]) -> Dict[str, Any]:
    """
    Ensure stable keys exist (at least empty lists/strings).
    This makes UI rendering predictable.
    """
    if category == "eating":
        detail.setdefault("title", "")
        detail.setdefault("rules", [])
        detail.setdefault("suggestions", [])
        detail.setdefault("avoid", [])
        detail.setdefault("note", "")
        return detail

    if category == "movement":
        detail.setdefault("title", "")
        detail.setdefault("duration", "")
        detail.setdefault("steps", [])
        detail.setdefault("frequency", "")
        detail.setdefault("avoid", [])
        detail.setdefault("note", "")
        return detail

    if category == "breathing":
        detail.setdefault("title", "")
        detail.setdefault("pattern", "")
        detail.setdefault("duration", "")
        detail.setdefault("frequency", "")
        detail.setdefault("instruction", [])
        detail.setdefault("note", "")
        return detail

    if category == "sleep":
        detail.setdefault("title", "")
        detail.setdefault("rules", [])
        detail.setdefault("tips", [])
        detail.setdefault("avoid", [])
        detail.setdefault("note", "")
        return detail

    if category == "sunlight":
        detail.setdefault("title", "")
        detail.setdefault("duration", "")
        detail.setdefault("time", "")
        detail.setdefault("note", "")
        return detail

    return detail


def _passes_minimum_shape(category: Category, detail: Dict[str, Any]) -> bool:
    """
    Guard: prevents empty/garbage program entries from being returned.
    """
    if category == "eating":
        return bool(detail.get("rules") or detail.get("suggestions") or detail.get("avoid") or detail.get("note"))
    if category == "movement":
        return bool(detail.get("steps") or detail.get("duration") or detail.get("note"))
    if category == "breathing":
        return bool(detail.get("pattern") or detail.get("instruction") or detail.get("duration"))
    if category == "sleep":
        return bool(detail.get("rules") or detail.get("tips") or detail.get("note"))
    if category == "sunlight":
        return bool(detail.get("duration") or detail.get("time") or detail.get("note"))
    return True


def resolve_plan_details(tags: Dict[Category, str]) -> ProgramDetails:
    """
    tags: {"sleep":"SHIFT_STABLE","eating":"DINNER_LIGHT",...}
    returns: {category: detail_dict}
    """
    details: ProgramDetails = {}
    for category, tag in tags.items():
        prog = get_program(category, tag)
        if prog is None or not isinstance(prog, dict):
            continue

        d = _ensure_defaults(category, dict(prog))
        if not _passes_minimum_shape(category, d):
            continue

        details[category] = d

    return details
