from __future__ import annotations
from dataclasses import dataclass, asdict
from typing import Any, Dict, List, Literal, Optional

OUTPUT_VERSION: str = "1.1-final-locked-2"

Category = Literal["sleep", "eating", "movement", "breathing", "sunlight"]

# details: category -> dict with stable keys (enforced by resolver)
ProgramDetails = Dict[Category, Dict[str, Any]]

@dataclass(frozen=True)
class PlanDayV1:
    day: int
    sleep: str
    eating: str
    movement: str
    breathing: str
    micro_task: str

@dataclass(frozen=True)
class OutputV1:
    version: str
    summary: str
    priority_axes: List[str]
    priority_tissues: List[str]
    plan_7d: List[PlanDayV1]
    notes: List[str]
    next_input_prompts: List[str]

    # Program bridge (LOCKED)
    tags: Dict[Category, str]
    details: Optional[ProgramDetails] = None

    # Internal only (must never be returned to UI)
    _debug: Optional[Dict[str, Any]] = None

    def to_public_dict(self) -> Dict[str, Any]:
        """Safe for UI/API response. Never includes _debug."""
        d = asdict(self)
        d.pop("_debug", None)
        return d

    def to_internal_dict(self) -> Dict[str, Any]:
        """For server logs/tests only."""
        return asdict(self)
