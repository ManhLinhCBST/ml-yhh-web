# input_v12.py
from __future__ import annotations
from dataclasses import dataclass, replace
from typing import List, Literal, Set, Tuple, Dict, Any

# -----------------------------
# Versions (locked)
# -----------------------------
INPUT_VERSION = "1.2"
SYMPTOMS_VERSION = "1.0"

def get_versions() -> Dict[str, str]:
    return {"input_version": INPUT_VERSION, "symptoms_version": SYMPTOMS_VERSION}

# -----------------------------
# Runtime allowed sets (dataclass-thuan safety lock)
# -----------------------------
ALLOWED_SLEEP_TIME = {"before_22", "22_23", "23_24", "after_24"}
ALLOWED_SLEEP_DURATION = {"lt_5", "5_6", "6_7", "gt_7"}
ALLOWED_SLEEP_QUALITY = {"deep", "light", "easy_wake", "hard_sleep"}
ALLOWED_WAKE_FEELING = {"fresh", "slightly_tired", "tired", "head_heavy"}

ALLOWED_DAY_ENERGY = {"alert", "up_down", "sleepy", "drained"}
ALLOWED_SUNLIGHT = {"almost_none", "low", "medium", "high"}
ALLOWED_WORK_RHYTHM = {"office", "shift_night", "often_changes", "free"}

ALLOWED_DINNER_TIME = {"before_18", "18_19", "19_20", "after_20"}
ALLOWED_MEAL_RHYTHM = {"regular", "skip_meals", "condense_1_2", "very_irregular"}
ALLOWED_NIGHT_SNACK = {"no", "sometimes", "often"}
ALLOWED_AFTER_MEAL = {"light", "sleepy", "heavy", "bloating"}

ALLOWED_STRESS_LEVEL = {"low", "medium", "high", "very_high"}
ALLOWED_DOMINANT_EMOTION = {"stable", "anxious", "tense", "irritable"}
ALLOWED_STRESS_PATTERN = {"anxious", "irritable", "numb", "unclear"}
ALLOWED_RELAX_ABILITY = {"easy", "hard", "very_hard"}

ALLOWED_ACTIVITY_LEVEL = {"low", "medium", "often"}
ALLOWED_PAIN_AREA = {"none", "neck_shoulder", "back", "joints", "whole_body"}
ALLOWED_POST_EXERCISE = {"better", "neutral", "worse"}
ALLOWED_WORK_LOAD = {"mental", "physical", "balanced", "irregular"}

ALLOWED_SEX = {"male", "female"}
ALLOWED_NOT_OK_DURATION = {"lt_3m", "3_6m", "gt_6m"}
ALLOWED_RECENT_CHANGE = {"no", "yes"}

ALLOWED_COMPLIANCE = {"easy", "need_effort", "hard", "very_hard"}
ALLOWED_BARRIER = {"time", "work", "family", "habit"}
ALLOWED_GOAL = {"sleep", "energy", "mind", "stability"}

ALLOWED_CHRONIC_FLAG = {"none", "stable", "treating", "unstable_or_changed"}
ALLOWED_CHRONIC_DURATION = {"lt_6m", "6_12m", "gt_12m"}

def _require_enum(field: str, value: object, allowed: Set[str]) -> None:
    if not isinstance(value, str) or value not in allowed:
        # keep message short for clients; log allowed set on server if needed
        raise ValueError(f"{field} invalid: {value!r}")

# -----------------------------
# Type hints (kept)
# -----------------------------
SleepTimeCat = Literal["before_22", "22_23", "23_24", "after_24"]
SleepDurationCat = Literal["lt_5", "5_6", "6_7", "gt_7"]
SleepQualityCat = Literal["deep", "light", "easy_wake", "hard_sleep"]
WakeFeelingCat = Literal["fresh", "slightly_tired", "tired", "head_heavy"]

DayEnergyCat = Literal["alert", "up_down", "sleepy", "drained"]
SunlightCat = Literal["almost_none", "low", "medium", "high"]
WorkRhythmCat = Literal["office", "shift_night", "often_changes", "free"]

EatDinnerCat = Literal["before_18", "18_19", "19_20", "after_20"]
MealRhythmCat = Literal["regular", "skip_meals", "condense_1_2", "very_irregular"]
SnackNightCat = Literal["no", "sometimes", "often"]
AfterMealCat = Literal["light", "sleepy", "heavy", "bloating"]

StressLevelCat = Literal["low", "medium", "high", "very_high"]
DominantEmotionCat = Literal["stable", "anxious", "tense", "irritable"]
StressPatternCat = Literal["anxious", "irritable", "numb", "unclear"]
RelaxCat = Literal["easy", "hard", "very_hard"]

ActivityLevelCat = Literal["low", "medium", "often"]
PainAreaCat = Literal["none", "neck_shoulder", "back", "joints", "whole_body"]
PostExerciseCat = Literal["better", "neutral", "worse"]
WorkLoadCat = Literal["mental", "physical", "balanced", "irregular"]

NotOkDurationCat = Literal["lt_3m", "3_6m", "gt_6m"]
RecentChangeCat = Literal["no", "yes"]
ComplianceCat = Literal["easy", "need_effort", "hard", "very_hard"]
BarrierCat = Literal["time", "work", "family", "habit"]
GoalCat = Literal["sleep", "energy", "mind", "stability"]

ChronicFlagCat = Literal["none", "stable", "treating", "unstable_or_changed"]
ChronicDurationCat = Literal["lt_6m", "6_12m", "gt_12m"]

# -----------------------------
# Symptoms whitelist (locked)
# -----------------------------
SYMPTOMS_WHITELIST: Set[str] = {
    "fatigue",
    "bloating",
    "cold_hot_sensitive",
    "resting_palpitations",
    "frequent_minor_inflammation",
    "mind_unsettled",
    "brain_fog",
    "low_morning_energy",
    "afternoon_crash",
    "constipation_like",
    "skin_irritation_like",
    "low_libido_like",
    "muscle_stiffness",
    "poor_recovery",
}

def get_symptoms_whitelist() -> List[str]:
    return sorted(SYMPTOMS_WHITELIST)

# Guards
_MAX_SYMPTOMS = 30
_MAX_TOKEN_LEN = 40
_MAX_SYMPTOMS_INPUT_LIST = 200  # anti-abuse; > max valid 30


@dataclass(frozen=True)
class InputV12:
    sleep_time: SleepTimeCat
    sleep_duration: SleepDurationCat
    sleep_quality: SleepQualityCat
    wake_feeling: WakeFeelingCat

    day_energy: DayEnergyCat
    sunlight: SunlightCat
    work_rhythm: WorkRhythmCat

    dinner_time: EatDinnerCat
    meal_rhythm: MealRhythmCat
    night_snack: SnackNightCat
    after_meal: AfterMealCat

    stress_level: StressLevelCat
    dominant_emotion: DominantEmotionCat
    stress_pattern: StressPatternCat
    relax_ability: RelaxCat

    activity_level: ActivityLevelCat
    pain_area: PainAreaCat
    post_exercise: PostExerciseCat
    work_load: WorkLoadCat

    symptoms: List[str]

    age: int
    sex: Literal["male", "female"]
    not_ok_duration: NotOkDurationCat
    recent_change: RecentChangeCat

    compliance: ComplianceCat
    barrier: BarrierCat
    goal: GoalCat

    chronic_flag: ChronicFlagCat
    chronic_duration: ChronicDurationCat


# -----------------------------
# Normalize + validate (with full drop logging)
# -----------------------------

DropLog = Dict[str, List[str]]

def normalize_input(inp: InputV12, *, strict: bool = True) -> Tuple[InputV12, DropLog]:
    """
    Returns (normalized_input, drop_log)
    drop_log keys:
      - dropped_non_str
      - dropped_too_long
      - dropped_unknown  (only non-empty when strict=False; strict=True will raise)
    """
    if not isinstance(inp.symptoms, list):
        raise ValueError("symptoms must be list[str]")

    if len(inp.symptoms) > _MAX_SYMPTOMS_INPUT_LIST:
        raise ValueError(f"symptoms list too large (>{_MAX_SYMPTOMS_INPUT_LIST})")

    dropped_non_str: List[str] = []
    dropped_too_long: List[str] = []
    raw: List[str] = []

    for s in inp.symptoms:
        if not isinstance(s, str):
            dropped_non_str.append(repr(s))
            continue
        t = s.strip().lower()
        if not t:
            continue
        if len(t) > _MAX_TOKEN_LEN:
            dropped_too_long.append(t[:_MAX_TOKEN_LEN] + "…")
            continue
        raw.append(t)

    dedup = sorted(set(raw))

    unknown = [s for s in dedup if s not in SYMPTOMS_WHITELIST]
    if unknown and strict:
        raise ValueError(
            f"unknown symptoms tokens: {unknown}. Must be from whitelist (symptoms_version={SYMPTOMS_VERSION})."
        )

    dropped_unknown: List[str] = []
    if unknown and not strict:
        dropped_unknown = unknown
        dedup = [s for s in dedup if s in SYMPTOMS_WHITELIST]

    if len(dedup) > _MAX_SYMPTOMS:
        raise ValueError(f"too many symptoms (max {_MAX_SYMPTOMS})")

    drop_log: DropLog = {
        "dropped_non_str": dropped_non_str,
        "dropped_too_long": dropped_too_long,
        "dropped_unknown": dropped_unknown,
    }

    return replace(inp, symptoms=dedup), drop_log


def validate_input(inp: InputV12) -> None:
    # Runtime enum locking (critical for dataclass-thuan)
    _require_enum("sleep_time", inp.sleep_time, ALLOWED_SLEEP_TIME)
    _require_enum("sleep_duration", inp.sleep_duration, ALLOWED_SLEEP_DURATION)
    _require_enum("sleep_quality", inp.sleep_quality, ALLOWED_SLEEP_QUALITY)
    _require_enum("wake_feeling", inp.wake_feeling, ALLOWED_WAKE_FEELING)

    _require_enum("day_energy", inp.day_energy, ALLOWED_DAY_ENERGY)
    _require_enum("sunlight", inp.sunlight, ALLOWED_SUNLIGHT)
    _require_enum("work_rhythm", inp.work_rhythm, ALLOWED_WORK_RHYTHM)

    _require_enum("dinner_time", inp.dinner_time, ALLOWED_DINNER_TIME)
    _require_enum("meal_rhythm", inp.meal_rhythm, ALLOWED_MEAL_RHYTHM)
    _require_enum("night_snack", inp.night_snack, ALLOWED_NIGHT_SNACK)
    _require_enum("after_meal", inp.after_meal, ALLOWED_AFTER_MEAL)

    _require_enum("stress_level", inp.stress_level, ALLOWED_STRESS_LEVEL)
    _require_enum("dominant_emotion", inp.dominant_emotion, ALLOWED_DOMINANT_EMOTION)
    _require_enum("stress_pattern", inp.stress_pattern, ALLOWED_STRESS_PATTERN)
    _require_enum("relax_ability", inp.relax_ability, ALLOWED_RELAX_ABILITY)

    _require_enum("activity_level", inp.activity_level, ALLOWED_ACTIVITY_LEVEL)
    _require_enum("pain_area", inp.pain_area, ALLOWED_PAIN_AREA)
    _require_enum("post_exercise", inp.post_exercise, ALLOWED_POST_EXERCISE)
    _require_enum("work_load", inp.work_load, ALLOWED_WORK_LOAD)

    _require_enum("sex", inp.sex, ALLOWED_SEX)
    _require_enum("not_ok_duration", inp.not_ok_duration, ALLOWED_NOT_OK_DURATION)
    _require_enum("recent_change", inp.recent_change, ALLOWED_RECENT_CHANGE)

    _require_enum("compliance", inp.compliance, ALLOWED_COMPLIANCE)
    _require_enum("barrier", inp.barrier, ALLOWED_BARRIER)
    _require_enum("goal", inp.goal, ALLOWED_GOAL)

    _require_enum("chronic_flag", inp.chronic_flag, ALLOWED_CHRONIC_FLAG)
    _require_enum("chronic_duration", inp.chronic_duration, ALLOWED_CHRONIC_DURATION)

    # Basic range
    if not (0 < inp.age < 120):
        raise ValueError("age out of range (1..119)")

    # Symptoms must be normalized OR strictly valid already
    if not isinstance(inp.symptoms, list):
        raise ValueError("symptoms must be list[str]")
    if len(inp.symptoms) > _MAX_SYMPTOMS:
        raise ValueError(f"too many symptoms (max {_MAX_SYMPTOMS})")

    # enforce whitelist + length + type
    non_str: List[str] = []
    too_long: List[str] = []
    unknown: List[str] = []
    for s in inp.symptoms:
        if not isinstance(s, str):
            non_str.append(repr(s))
            continue
        if len(s) > _MAX_TOKEN_LEN:
            too_long.append(s[:_MAX_TOKEN_LEN] + "…")
            continue
        if s not in SYMPTOMS_WHITELIST:
            unknown.append(s)

    if non_str or too_long or unknown:
        raise ValueError(
            f"invalid symptoms tokens: non_str={non_str}, too_long={too_long}, unknown={unknown}. "
            f"(symptoms_version={SYMPTOMS_VERSION})"
        )

    if len(inp.symptoms) != len(set(inp.symptoms)):
        raise ValueError("duplicate symptoms tokens detected; normalize_input()/prepare_input() required first.")


# Backward compatible: returns only normalized input (so old core won't crash)
def prepare_input(inp: InputV12, *, strict: bool = True) -> InputV12:
    inp_norm, _log = normalize_input(inp, strict=strict)
    validate_input(inp_norm)
    return inp_norm


# Production logging: returns normalized input + full drop log
def prepare_input_with_log(inp: InputV12, *, strict: bool = True) -> Tuple[InputV12, DropLog]:
    inp_norm, log = normalize_input(inp, strict=strict)
    validate_input(inp_norm)
    return inp_norm, log
