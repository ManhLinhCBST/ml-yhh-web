from __future__ import annotations
from typing import Dict, Optional, Any

from .eating_programs import EATING_PROGRAMS
from .movement_programs import MOVEMENT_PROGRAMS
from .breathing_programs import BREATHING_PROGRAMS
from .sleep_programs import SLEEP_PROGRAMS
from .sunlight_programs import SUNLIGHT_PROGRAMS

PROGRAM_REGISTRY: Dict[str, Dict[str, Dict[str, Any]]] = {
    "eating": EATING_PROGRAMS,
    "movement": MOVEMENT_PROGRAMS,
    "breathing": BREATHING_PROGRAMS,
    "sleep": SLEEP_PROGRAMS,
    "sunlight": SUNLIGHT_PROGRAMS,
}

def get_program(category: str, tag: str) -> Optional[Dict[str, Any]]:
    cat = PROGRAM_REGISTRY.get(category)
    if not cat:
        return None
    prog = cat.get(tag)
    if not isinstance(prog, dict):
        return None
    return prog
