from __future__ import annotations

from dataclasses import asdict, is_dataclass
from enum import Enum
from typing import Any, Dict

from ml_yhh_input import InputV12
from ml_yhh_input.input_v12 import prepare_input
from core_logic_v1_1_final import run_core
from ml_yhh_output.output_adapter_v1 import from_core


def _ensure_core_compat() -> None:
    """Add derived properties expected by locked core onto InputV12 class.

    We keep core/input locked; this is a runtime shim.
    """

    if hasattr(InputV12, "pain_neck"):
        return

    def _p(area: str):
        return property(lambda self: getattr(self, "pain_area", "none") == area)

    setattr(InputV12, "pain_neck", _p("neck_shoulder"))
    setattr(InputV12, "pain_back", _p("back"))
    setattr(InputV12, "pain_joints", _p("joints"))
    setattr(InputV12, "pain_whole", _p("whole_body"))


def _to_plain(obj: Any) -> Any:
    if is_dataclass(obj):
        return {k: _to_plain(v) for k, v in asdict(obj).items()}
    if isinstance(obj, Enum):
        return obj.value
    if isinstance(obj, dict):
        return {k: _to_plain(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_to_plain(x) for x in obj]
    return obj


def run_engine(payload: Dict[str, Any], *, followup: bool = False, include_details: bool = True, debug: bool = False) -> Dict[str, Any]:
    """Run ML–Y Học Hệ engine end-to-end and return OutputV1 as a plain dict."""

    # Build & normalize InputV12
    inp = InputV12(**payload)
    inp = prepare_input(inp, strict=True)

    _ensure_core_compat()

    # Core analysis (locked)
    core_out = run_core(inp, followup=followup)

    # Output adapter (locked). It may pull plan details internally.
    out = from_core(inp, core_out, include_details=include_details, include_debug_internal=debug)

    return _to_plain(out)
