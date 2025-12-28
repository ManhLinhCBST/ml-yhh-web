# ui_mapper_v12_vi.py
from __future__ import annotations
from typing import Dict, List, Tuple
import re

from .ui_input_v12_vi import UIInputV12VI
from .input_v12 import InputV12, prepare_input_with_log

# -----------------------------
# Helpers: normalize UI strings
# -----------------------------
def _norm(s: str) -> str:
    if not isinstance(s, str):
        return ""
    s = s.strip()
    # unify dash variants
    s = s.replace("-", "–").replace("—", "–").replace("−", "–")
    # collapse spaces
    s = re.sub(r"\s+", " ", s)
    # normalize spaced dashes
    s = s.replace(" – ", "–").replace("– ", "–").replace(" –", "–")
    return s

def _get(m: Dict[str, str], key: str, field: str) -> str:
    k = _norm(key)
    v = m.get(k)
    if v is None:
        raise ValueError(f"UI field '{field}' invalid: {key!r}")
    return v

# -----------------------------
# ENUM MAPS (UI -> canonical)
# -----------------------------
SLEEP_TIME = {
    "Trước 22h": "before_22",
    "22–23h": "22_23",
    "23–24h": "23_24",
    "Sau 24h": "after_24",
}
SLEEP_DURATION = {"<5h": "lt_5", "5–6h": "5_6", "6–7h": "6_7", ">7h": "gt_7"}
SLEEP_QUALITY = {"Ngủ sâu": "deep", "Ngủ chập chờn": "light", "Dễ tỉnh": "easy_wake", "Khó vào giấc": "hard_sleep"}
WAKE_FEELING = {"Tỉnh táo": "fresh", "Hơi mệt": "slightly_tired", "Mệt": "tired", "Nặng đầu": "head_heavy"}

DAY_ENERGY = {"Tỉnh": "alert", "Lúc lên lúc xuống": "up_down", "Buồn ngủ": "sleepy", "Kiệt": "drained"}
SUNLIGHT = {"Gần như không": "almost_none", "Ít": "low", "Vừa": "medium", "Nhiều": "high"}
WORK_RHYTHM = {"Hành chính": "office", "Ca đêm": "shift_night", "Hay đổi giờ": "often_changes", "Tự do": "free"}

DINNER_TIME = {"Trước 18h": "before_18", "18–19h": "18_19", "19–20h": "19_20", "Sau 20h": "after_20"}
MEAL_RHYTHM = {"Đều": "regular", "Hay bỏ bữa": "skip_meals", "Gộp 1–2 bữa": "condense_1_2", "Rất thất thường": "very_irregular"}
NIGHT_SNACK = {"Không": "no", "Thỉnh thoảng": "sometimes", "Thường xuyên": "often"}
AFTER_MEAL = {"Nhẹ": "light", "Buồn ngủ": "sleepy", "Nặng": "heavy", "Đầy bụng": "bloating"}

STRESS_LEVEL = {"Thấp": "low", "Vừa": "medium", "Cao": "high", "Rất cao": "very_high"}
DOMINANT_EMOTION = {"Ổn": "stable", "Lo": "anxious", "Căng": "tense", "Cáu": "irritable"}
STRESS_PATTERN = {"Lo": "anxious", "Cáu": "irritable", "Tê": "numb", "Không rõ": "unclear"}
RELAX = {"Dễ": "easy", "Khó": "hard", "Rất khó": "very_hard"}

ACTIVITY_LEVEL = {"Thấp": "low", "Vừa": "medium", "Thường xuyên": "often"}
PAIN_AREA = {"Không": "none", "Cổ vai gáy": "neck_shoulder", "Lưng": "back", "Khớp": "joints", "Toàn thân": "whole_body"}
POST_EXERCISE = {"Tốt hơn": "better", "Bình thường": "neutral", "Tệ hơn": "worse"}
WORK_LOAD = {"Não": "mental", "Thể lực": "physical", "Cân bằng": "balanced", "Thất thường": "irregular"}

NOT_OK_DURATION = {"<3 tháng": "lt_3m", "3–6 tháng": "3_6m", ">6 tháng": "gt_6m"}
RECENT_CHANGE = {"Không": "no", "Có": "yes"}

COMPLIANCE = {"Dễ": "easy", "Cần cố": "need_effort", "Khó": "hard", "Rất khó": "very_hard"}
BARRIER = {"Thiếu thời gian": "time", "Công việc": "work", "Gia đình": "family", "Thói quen": "habit"}

GOAL = {"Ngủ": "sleep", "Năng lượng": "energy", "Tâm trí": "mind", "Ổn định": "stability"}

CHRONIC_FLAG = {"Không": "none", "Ổn định": "stable", "Đang điều trị": "treating", "Không ổn / mới thay đổi": "unstable_or_changed"}
CHRONIC_DURATION = {"<6 tháng": "lt_6m", "6–12 tháng": "6_12m", ">12 tháng": "gt_12m"}

# UI symptoms -> canonical tokens
UI_SYMPTOMS_MAP: Dict[str, str] = {
    "Mệt mỏi": "fatigue",
    "Đầy hơi / chướng bụng": "bloating",
    "Nhạy lạnh/nóng": "cold_hot_sensitive",
    "Hồi hộp khi nghỉ": "resting_palpitations",
    "Hay viêm vặt": "frequent_minor_inflammation",
    "Tâm không yên / khó thư giãn": "mind_unsettled",
    "Sương mù não / khó tập trung": "brain_fog",
    "Sáng dậy uể oải": "low_morning_energy",
    "Chiều hay tụt năng lượng": "afternoon_crash",
    "Táo bón kiểu đời": "constipation_like",
    "Da dễ kích ứng": "skin_irritation_like",
    "Giảm ham muốn": "low_libido_like",
    "Cứng cơ / nhức mỏi": "muscle_stiffness",
    "Khó hồi phục sau vận động": "poor_recovery",
}

# -----------------------------
# Main mapper
# -----------------------------
def ui_to_engine(ui: UIInputV12VI, *, strict: bool = True) -> Tuple[InputV12, dict]:
    # map symptoms safely
    symptoms_tokens: List[str] = []
    for s in ui.symptoms:
        k = _norm(s)
        if k in UI_SYMPTOMS_MAP:
            symptoms_tokens.append(UI_SYMPTOMS_MAP[k])

    inp = InputV12(
        sleep_time=_get(SLEEP_TIME, ui.sleep_time, "sleep_time"),
        sleep_duration=_get(SLEEP_DURATION, ui.sleep_duration, "sleep_duration"),
        sleep_quality=_get(SLEEP_QUALITY, ui.sleep_quality, "sleep_quality"),
        wake_feeling=_get(WAKE_FEELING, ui.wake_feeling, "wake_feeling"),

        day_energy=_get(DAY_ENERGY, ui.day_energy, "day_energy"),
        sunlight=_get(SUNLIGHT, ui.sunlight, "sunlight"),
        work_rhythm=_get(WORK_RHYTHM, ui.work_rhythm, "work_rhythm"),

        dinner_time=_get(DINNER_TIME, ui.dinner_time, "dinner_time"),
        meal_rhythm=_get(MEAL_RHYTHM, ui.meal_rhythm, "meal_rhythm"),
        night_snack=_get(NIGHT_SNACK, ui.night_snack, "night_snack"),
        after_meal=_get(AFTER_MEAL, ui.after_meal, "after_meal"),

        stress_level=_get(STRESS_LEVEL, ui.stress_level, "stress_level"),
        dominant_emotion=_get(DOMINANT_EMOTION, ui.dominant_emotion, "dominant_emotion"),
        stress_pattern=_get(STRESS_PATTERN, ui.stress_pattern, "stress_pattern"),
        relax_ability=_get(RELAX, ui.relax_ability, "relax_ability"),

        activity_level=_get(ACTIVITY_LEVEL, ui.activity_level, "activity_level"),
        pain_area=_get(PAIN_AREA, ui.pain_area, "pain_area"),
        post_exercise=_get(POST_EXERCISE, ui.post_exercise, "post_exercise"),
        work_load=_get(WORK_LOAD, ui.work_load, "work_load"),

        symptoms=symptoms_tokens,

        age=int(ui.age),
        sex="male" if ui.sex == "Nam" else "female",
        not_ok_duration=_get(NOT_OK_DURATION, ui.not_ok_duration, "not_ok_duration"),
        recent_change=_get(RECENT_CHANGE, ui.recent_change, "recent_change"),

        compliance=_get(COMPLIANCE, ui.compliance, "compliance"),
        barrier=_get(BARRIER, ui.barrier, "barrier"),
        goal=_get(GOAL, ui.goal, "goal"),

        chronic_flag=_get(CHRONIC_FLAG, ui.chronic_flag, "chronic_flag"),
        chronic_duration=_get(CHRONIC_DURATION, ui.chronic_duration, "chronic_duration"),
    )

    # Final canonical validation + logging
    inp_norm, log = prepare_input_with_log(inp, strict=strict)
    return inp_norm, log
