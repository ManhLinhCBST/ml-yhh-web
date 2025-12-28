# ui_input_v12_vi.py
from __future__ import annotations
from dataclasses import dataclass
from typing import List, Literal

# UI-level categories (Vietnamese labels)
UISleepTime = Literal["Trước 22h", "22–23h", "23–24h", "Sau 24h"]
UISleepDuration = Literal["<5h", "5–6h", "6–7h", ">7h"]
UISleepQuality = Literal["Ngủ sâu", "Ngủ chập chờn", "Dễ tỉnh", "Khó vào giấc"]
UIWakeFeeling = Literal["Tỉnh táo", "Hơi mệt", "Mệt", "Nặng đầu"]

UIDayEnergy = Literal["Tỉnh", "Lúc lên lúc xuống", "Buồn ngủ", "Kiệt"]
UISunlight = Literal["Gần như không", "Ít", "Vừa", "Nhiều"]
UIWorkRhythm = Literal["Hành chính", "Ca đêm", "Hay đổi giờ", "Tự do"]

UIDinnerTime = Literal["Trước 18h", "18–19h", "19–20h", "Sau 20h"]
UIMealRhythm = Literal["Đều", "Hay bỏ bữa", "Gộp 1–2 bữa", "Rất thất thường"]
UINightSnack = Literal["Không", "Thỉnh thoảng", "Thường xuyên"]
UIAfterMeal = Literal["Nhẹ", "Buồn ngủ", "Nặng", "Đầy bụng"]

UIStressLevel = Literal["Thấp", "Vừa", "Cao", "Rất cao"]
UIDominantEmotion = Literal["Ổn", "Lo", "Căng", "Cáu"]
UIStressPattern = Literal["Lo", "Cáu", "Tê", "Không rõ"]
UIRelax = Literal["Dễ", "Khó", "Rất khó"]

UIActivityLevel = Literal["Thấp", "Vừa", "Thường xuyên"]
UIPainArea = Literal["Không", "Cổ vai gáy", "Lưng", "Khớp", "Toàn thân"]
UIPostExercise = Literal["Tốt hơn", "Bình thường", "Tệ hơn"]
UIWorkLoad = Literal["Não", "Thể lực", "Cân bằng", "Thất thường"]

UINotOkDuration = Literal["<3 tháng", "3–6 tháng", ">6 tháng"]
UIRecentChange = Literal["Không", "Có"]

UICompliance = Literal["Dễ", "Cần cố", "Khó", "Rất khó"]
UIBarrier = Literal["Thiếu thời gian", "Công việc", "Gia đình", "Thói quen"]

UIGoal = Literal["Ngủ", "Năng lượng", "Tâm trí", "Ổn định"]

UIChronicFlag = Literal["Không", "Ổn định", "Đang điều trị", "Không ổn / mới thay đổi"]
UIChronicDuration = Literal["<6 tháng", "6–12 tháng", ">12 tháng"]

# ✅ UI symptoms (checkbox Vietnamese labels) — khóa UI-level
UISymptom = Literal[
    "Mệt mỏi",
    "Đầy hơi / chướng bụng",
    "Nhạy lạnh/nóng",
    "Hồi hộp khi nghỉ",
    "Hay viêm vặt",
    "Tâm không yên / khó thư giãn",
    "Sương mù não / khó tập trung",
    "Sáng dậy uể oải",
    "Chiều hay tụt năng lượng",
    "Táo bón kiểu đời",
    "Da dễ kích ứng",
    "Giảm ham muốn",
    "Cứng cơ / nhức mỏi",
    "Khó hồi phục sau vận động",
]

@dataclass(frozen=True)
class UIInputV12VI:
    sleep_time: UISleepTime
    sleep_duration: UISleepDuration
    sleep_quality: UISleepQuality
    wake_feeling: UIWakeFeeling

    day_energy: UIDayEnergy
    sunlight: UISunlight
    work_rhythm: UIWorkRhythm

    dinner_time: UIDinnerTime
    meal_rhythm: UIMealRhythm
    night_snack: UINightSnack
    after_meal: UIAfterMeal

    stress_level: UIStressLevel
    dominant_emotion: UIDominantEmotion
    stress_pattern: UIStressPattern
    relax_ability: UIRelax

    activity_level: UIActivityLevel
    pain_area: UIPainArea
    post_exercise: UIPostExercise
    work_load: UIWorkLoad

    symptoms: List[UISymptom]

    age: int
    sex: Literal["Nam", "Nữ"]
    not_ok_duration: UINotOkDuration
    recent_change: UIRecentChange

    compliance: UICompliance
    barrier: UIBarrier
    goal: UIGoal

    chronic_flag: UIChronicFlag
    chronic_duration: UIChronicDuration
