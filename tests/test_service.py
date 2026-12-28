from pose_app.schemas import Keypoint
from pose_app.service import PoseAnalysisService


def test_right_angle() -> None:
    svc = PoseAnalysisService()
    res = svc.calculate_angle(
        Keypoint(name="s", x=0.0, y=1.0, score=0.9),
        Keypoint(name="e", x=0.0, y=0.0, score=0.9),
        Keypoint(name="w", x=1.0, y=0.0, score=0.9),
    )
    assert res.angle_degrees == 90.0
