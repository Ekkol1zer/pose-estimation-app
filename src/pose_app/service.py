import math

from pose_app.schemas import Keypoint, PoseAnalysisResponse


class LowConfidenceError(ValueError):
    pass


class PoseAnalysisService:
    def __init__(self, min_score: float = 0.3) -> None:
        self._min_score = min_score

    def calculate_angle(
        self, point_a: Keypoint, point_b: Keypoint, point_c: Keypoint
    ) -> PoseAnalysisResponse:
        min_confidence = min(point_a.score, point_b.score, point_c.score)
        if min_confidence < self._min_score:
            raise LowConfidenceError("Низкая уверенность ключевых точек.")
        radians = math.atan2(point_c.y - point_b.y, point_c.x - point_b.x) - math.atan2(
            point_a.y - point_b.y, point_a.x - point_b.x
        )
        angle = abs(math.degrees(radians))
        if angle > 180.0:
            angle = 360.0 - angle
        angle_rounded = round(angle, 2)
        if angle_rounded < 60.0:
            status = "Сильный сгиб"
        elif angle_rounded < 150.0:
            status = "Рабочий угол"
        else:
            status = "Выпрямлено"
        return PoseAnalysisResponse(
            angle_degrees=angle_rounded,
            posture_status=status,
            min_confidence=round(min_confidence, 2),
        )
