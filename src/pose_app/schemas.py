from pydantic import BaseModel, Field


class Keypoint(BaseModel):
    name: str = Field(..., min_length=1, max_length=64)
    x: float
    y: float
    score: float = Field(..., ge=0.0, le=1.0)


class PoseAnalysisRequest(BaseModel):
    point_a: Keypoint
    point_b: Keypoint
    point_c: Keypoint


class PoseAnalysisResponse(BaseModel):
    angle_degrees: float = Field(..., ge=0.0, le=180.0)
    posture_status: str
    min_confidence: float = Field(..., ge=0.0, le=1.0)
