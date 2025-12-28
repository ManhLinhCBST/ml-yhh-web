from __future__ import annotations
from typing import Dict, Any, List

# Minimal red-flag check list (public-safe)
RED_FLAGS = [
    ("chest_pain", "Đau ngực/đè nặng ngực"),
    ("severe_shortness_breath", "Khó thở nặng"),
    ("fainting", "Ngất/xỉu"),
    ("stroke_signs", "Dấu hiệu đột quỵ (méo miệng/yếu liệt/nói khó)"),
    ("high_fever_3days", "Sốt cao kéo dài ≥ 3 ngày"),
    ("bloody_stool", "Đi ngoài ra máu/đi ngoài phân đen"),
    ("severe_allergy", "Dị ứng nặng (phù môi/lưỡi, khó thở)"),
]

def triage(flags: Dict[str, Any]) -> Dict[str, Any]:
    hits: List[str] = []
    for k, label in RED_FLAGS:
        if flags.get(k) is True:
            hits.append(label)
    return {
        "has_red_flag": len(hits) > 0,
        "hits": hits,
        "message": (
            "Có dấu hiệu đỏ. Khuyến nghị liên hệ cơ sở y tế/115 hoặc bác sĩ sớm."
            if hits else
            "Không ghi nhận dấu hiệu đỏ từ checklist."
        ),
    }
