from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, List, Tuple

from ml_yhh_input import InputV12, prepare_input_with_log

# =========================================================
# OUTPUT STRUCTURES (LOCKED)
# =========================================================

@dataclass(frozen=True)
class PlanDay:
    day: int
    sleep: str
    eating: str
    movement: str
    breathing: str
    micro_task: str


@dataclass(frozen=True)
class CoreOutput:
    summary: str
    priority_axes: List[str]
    priority_tissues: List[str]
    plan_7d: List[PlanDay]
    notes: List[str]
    next_input_prompts: List[str]
    debug: Dict[str, object]


# =========================================================
# AXES & TISSUES (LOCKED – ĐÚNG BẢN ANH KHÓA)
# =========================================================

AXES_17 = [
    "Chuyển Hóa",
    "Viêm Nền",
    "Oxy–Độ chua–Áp lực mô",
    "Điện Sinh Học",
    "Nhịp Sinh Học",
    "Vi Hệ",
    "Sửa Sai–Tái Tạo",
    "Hormon–Nội Tiết",
    "Dẫn Truyền Thần Kinh",
    "Miễn Dịch",
    "Cơ Học Mô",
    "Năng Lượng Tế Bào",
    "Độc Tố Nội Sinh",
    "Độc Tố Ngoại Sinh",
    "Ẩm Thực–Hệ ăn",
    "Mạch–Vi tuần hoàn",
    "Lão Hóa Sinh Học",
]

TISSUES_7 = [
    "Biểu Mô",
    "Liên Kết",
    "Cơ",
    "Gan",
    "Thần Kinh",
    "Mạch",
    "Nội Tiết",
]

BASELINE_AXES = ["Nhịp Sinh Học", "Chuyển Hóa", "Viêm Nền"]


# =========================================================
# FEATURE SCORING – DÙNG HẾT INPUT
# =========================================================

def score_features(inp: InputV12) -> Dict[str, float]:
    f: Dict[str, float] = {}

    # Sleep & rhythm
    f["sleep_late"] = {"before_22":0.1,"22_23":0.3,"23_24":0.6,"after_24":1.0}[inp.sleep_time]
    f["sleep_short"] = {"gt_7":0.1,"6_7":0.3,"5_6":0.6,"lt_5":1.0}[inp.sleep_duration]
    f["sleep_fragment"] = 1.0 if inp.sleep_quality in ("light","easy_wake") else 0.4
    f["wake_bad"] = 1.0 if inp.wake_feeling in ("tired","head_heavy") else 0.4

    # Day rhythm & work
    f["day_drain"] = {"alert":0.2,"up_down":0.5,"sleepy":0.8,"drained":1.0}[inp.day_energy]
    f["sunlight_low"] = 1.0 if inp.sunlight in ("almost_none","low") else 0.3
    f["work_shift"] = 1.0 if inp.work_rhythm in ("shift_night","often_changes") else 0.3
    f["work_load_high"] = 1.0 if inp.work_load in ("mental","physical","irregular") else 0.4

    # Eating (vá lệch thang điểm)
    f["dinner_late"] = {"before_18":0.1,"18_19":0.3,"19_20":0.6,"after_20":1.0}[inp.dinner_time]
    f["meal_irregular"] = {
        "regular":0.1,"condense_1_2":0.4,"skip_meals":0.8,"very_irregular":1.0
    }[inp.meal_rhythm]
    f["night_snack"] = {"no":0.1,"sometimes":0.6,"often":1.0}[inp.night_snack]
    f["after_meal_heavy"] = {"light":0.1,"sleepy":0.5,"heavy":0.8,"bloating":1.0}[inp.after_meal]

    # Stress & nervous
    f["stress_high"] = {"low":0.2,"medium":0.5,"high":0.8,"very_high":1.0}[inp.stress_level]
    f["relax_hard"] = {"easy":0.2,"hard":0.7,"very_hard":1.0}[inp.relax_ability]

    # Mechanics
    f["activity_low"] = {"often":0.2,"medium":0.5,"low":1.0}[inp.activity_level]
    f["post_ex_worse"] = {"better":0.2,"neutral":0.5,"worse":1.0}[inp.post_exercise]
    f["pain_neck"] = 1.0 if inp.pain_area == "neck_shoulder" else 0.0
    f["pain_back"] = 1.0 if inp.pain_area == "back" else 0.0
    f["pain_joints"] = 1.0 if inp.pain_area == "joints" else 0.0
    f["pain_whole"] = 1.0 if inp.pain_area == "whole_body" else 0.0

    # Phase & baseline
    f["duration_long"] = {"lt_3m":0.3,"3_6m":0.6,"gt_6m":1.0}[inp.not_ok_duration]
    f["recent_change"] = 1.0 if inp.recent_change == "yes" else 0.3
    f["chronic_risk"] = {"none":0.2,"stable":0.4,"treating":0.7,"unstable_or_changed":1.0}[inp.chronic_flag]
    f["chronic_long"] = {"lt_6m":0.3,"6_12m":0.6,"gt_12m":1.0}[inp.chronic_duration]

    # Symptoms & compliance
    f["symptom_load"] = min(1.0, len(inp.symptoms)/6)
    f["hard_to_do"] = {"easy":0.2,"need_effort":0.5,"hard":0.8,"very_hard":1.0}[inp.compliance]

    # Goal emphasis
    f["goal_sleep"] = 1.0 if inp.goal == "sleep" else 0.3
    f["goal_energy"] = 1.0 if inp.goal == "energy" else 0.3
    f["goal_mind"] = 1.0 if inp.goal == "mind" else 0.3

    # Age
    f["age_senior"] = 1.0 if inp.age >= 60 else (0.6 if inp.age >= 45 else 0.3)

    return f


# =========================================================
# AXIS & TISSUE SCORING – KHÔNG TRỤC 0
# =========================================================

def score_axes_tissues(f: Dict[str,float]) -> Tuple[Dict[str,float],Dict[str,float]]:
    axes = {k:0.15 for k in AXES_17}     # nền tránh 0
    tissues = {k:0.15 for k in TISSUES_7}

    # Core mappings
    axes["Nhịp Sinh Học"] += 0.6*f["sleep_late"] + 0.4*f["work_shift"] + 0.3*f["goal_sleep"]
    axes["Chuyển Hóa"] += 0.6*f["meal_irregular"] + 0.4*f["dinner_late"]
    axes["Viêm Nền"] += 0.6*f["stress_high"] + 0.4*f["symptom_load"]
    axes["Cơ Học Mô"] += 0.5*(f["pain_neck"]+f["pain_back"]+f["pain_joints"]+f["pain_whole"]) + 0.4*f["post_ex_worse"]
    axes["Dẫn Truyền Thần Kinh"] += 0.6*f["sleep_fragment"] + 0.4*f["relax_hard"] + 0.3*f["goal_mind"]
    axes["Năng Lượng Tế Bào"] += 0.6*f["day_drain"] + 0.4*f["sleep_short"] + 0.3*f["goal_energy"]
    axes["Hormon–Nội Tiết"] += 0.5*f["sleep_short"] + 0.4*f["stress_high"]
    axes["Ẩm Thực–Hệ ăn"] += 0.6*f["after_meal_heavy"] + 0.4*f["night_snack"]
    axes["Mạch–Vi tuần hoàn"] += 0.4*f["activity_low"] + 0.3*f["sunlight_low"]
    axes["Lão Hóa Sinh Học"] += 0.5*f["age_senior"] + 0.4*f["chronic_long"]

    tissues["Thần Kinh"] += 0.6*f["stress_high"] + 0.5*f["sleep_fragment"]
    tissues["Cơ"] += 0.6*(f["pain_neck"]+f["pain_back"]+f["pain_whole"]) + 0.4*f["post_ex_worse"]
    tissues["Gan"] += 0.6*f["meal_irregular"] + 0.4*f["after_meal_heavy"]
    tissues["Nội Tiết"] += 0.6*f["sleep_short"] + 0.4*f["stress_high"]
    tissues["Mạch"] += 0.5*f["activity_low"] + 0.3*f["sunlight_low"]

    def norm(m):
        mx = max(m.values())
        return {k:round(v/mx,3) for k,v in m.items()}

    return norm(axes), norm(tissues)


# =========================================================
# 7-DAY PLAN BUILDER – PROGRESSION + CA ĐÊM + PAIN
# =========================================================

def build_plan(inp: InputV12, followup: bool) -> List[PlanDay]:
    plan: List[PlanDay] = []

    for d in range(1,8):
        phase = "soft" if (followup or d<=2) else ("mid" if d<=4 else "hold")

        # Sleep
        if inp.work_rhythm == "shift_night":
            sleep = "Ngủ theo ca cố định; sau ngủ dậy ra nắng 5–10p; không ép ngủ sớm."
        else:
            shift = "15p" if phase=="soft" else "30p"
            sleep = f"Ngủ sớm hơn hiện tại {shift}; giữ đều 7 ngày."

        # Eating
        if inp.work_rhythm == "shift_night":
            eating = "Ăn chính trước ca; bữa nhẹ sau ca; tránh snack sát giờ ngủ."
        else:
            eating = "Ăn tối gọn hơn 10–20%; nếu được, sớm hơn 30–60p."

        # Movement (pain-aware)
        if inp.pain_whole or inp.post_exercise == "worse":
            movement = "Đi bộ rất nhẹ + giãn cơ 10–15p; không tăng cường độ."
        elif inp.pain_neck:
            movement = "Mobility cổ–vai 10p + đi bộ nhẹ 10–15p."
        elif inp.pain_back:
            movement = "Đi bộ 15–20p + giãn hông–lưng nhẹ."
        elif inp.pain_joints:
            movement = "Low-impact (đi bộ/chèo tay) 15–20p + warm-up dài."
        else:
            movement = "Đi bộ nhanh 20–30p; ưu tiên đều."

        # Breathing
        breathing = "Thở chậm 3p x 2 lần." if inp.relax_ability in ("hard","very_hard") else "Thở chậm 5p x 2 lần."

        # Micro task (progression)
        if phase == "soft":
            micro = "Chỉ làm đúng 1 việc chính; không thêm mới."
        elif phase == "mid":
            micro = "Thêm 1 việc nhỏ (nắng/đi bộ sau ăn)."
        else:
            micro = "Giữ đều; chú ý cảm nhận cơ thể."

        plan.append(PlanDay(d, sleep, eating, movement, breathing, micro))

    return plan


# =========================================================
# CORE ENTRY – FINAL
# =========================================================

def run_core(inp: InputV12, *, followup: bool = False) -> CoreOutput:
    inp_norm, drop_log = prepare_input_with_log(inp, strict=True)

    f = score_features(inp_norm)
    axes, tissues = score_axes_tissues(f)

    # Top axes: ưu tiên trục >0, thiếu thì bù trục nền
    ranked_axes = sorted(axes.items(), key=lambda x:x[1], reverse=True)
    top_axes = [k for k,_ in ranked_axes if _>0][:4]
    for a in BASELINE_AXES:
        if len(top_axes)<4 and a not in top_axes:
            top_axes.append(a)

    top_tissues = [k for k,_ in sorted(tissues.items(), key=lambda x:x[1], reverse=True)[:3]]

    plan = build_plan(inp_norm, followup)

    notes: List[str] = []
    if inp_norm.chronic_flag != "none":
        notes.append("Có bệnh mạn: ưu tiên ổn nhịp, tăng rất chậm, không đổi nhiều thứ cùng lúc.")
    if inp_norm.barrier in ("work","family"):
        notes.append("Có rào cản thời gian: chỉ chọn việc làm được, bỏ mục không khả thi.")

    return CoreOutput(
        summary="7 ngày tới ưu tiên ổn nhịp – giảm tải – làm đều. Không cần làm mạnh, chỉ cần làm đúng.",
        priority_axes=top_axes,
        priority_tissues=top_tissues,
        plan_7d=plan,
        notes=notes,
        next_input_prompts=[
            "Sau 7 ngày: giờ ngủ – thời lượng – chất lượng ngủ?",
            "Ăn tối giờ nào? có snack đêm không?",
            "Mức stress và khả năng thư giãn thay đổi thế nào?",
            "Tick lại checklist triệu chứng đời.",
        ],
        debug={
            "features": f,
            "axes": axes,
            "tissues": tissues,
            "drop_log": drop_log,
        },
    )
