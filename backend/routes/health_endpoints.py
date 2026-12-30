from fastapi import APIRouter
from backend.models.health_model import HealthRequest,HealthResponse
import joblib
from paths import MODELS

router = APIRouter(prefix="/health", tags=['Health'])
model = joblib.load(MODELS / "heath_linear_regression_model.pkl")

@router.post("/", response_model=HealthResponse)
def root(req: HealthRequest):
    result = model.predict([req.inputs])[0]
    return HealthResponse(response=round(result))