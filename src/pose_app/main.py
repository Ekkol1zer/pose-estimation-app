import logging
from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Request, status
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from pose_app.schemas import PoseAnalysisRequest, PoseAnalysisResponse
from pose_app.service import LowConfidenceError, PoseAnalysisService

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))
app = FastAPI(title="Pose Estimation Web App", version="0.1.0")


def get_pose_service() -> PoseAnalysisService:
    return PoseAnalysisService(min_score=0.3)


@app.get("/", response_class=HTMLResponse)
async def index(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(request=request, name="index.html")


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/v1/analyze-angle", response_model=PoseAnalysisResponse)
async def analyze_angle(
    payload: PoseAnalysisRequest,
    service: Annotated[PoseAnalysisService, Depends(get_pose_service)],
) -> PoseAnalysisResponse:
    try:
        return service.calculate_angle(
            payload.point_a, payload.point_b, payload.point_c
        )
    except LowConfidenceError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)
        ) from exc
