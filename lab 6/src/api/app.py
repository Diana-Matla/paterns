from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from src.api.deps import get_service
from src.api.schemas import (
    BatchRequest,
    BatchResponse,
    FeaturesResponse,
    HealthResponse,
    HouseFeatures,
    ModelInfoResponse,
    PredictionResponse,
)
from src.services.prediction_service import PredictionService


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        app.dependency_overrides.get(get_service, get_service)()
    except HTTPException:
        pass
    yield


app = FastAPI(title="Ames Housing price service", lifespan=lifespan)


@app.exception_handler(RequestValidationError)
def validation_error(request: Request, error: RequestValidationError):
    details = [
        {"loc": list(item["loc"]), "msg": item["msg"], "type": item["type"]}
        for item in error.errors()
    ]
    return JSONResponse(status_code=422, content={"detail": details})


def optional_service():
    try:
        return get_service()
    except HTTPException:
        return None


def make_response(service, payload):
    value = service.predict_one(payload.model_dump())
    return PredictionResponse(prediction=round(value, 2), model_version=service.version)


@app.get("/health", response_model=HealthResponse)
def health(service: PredictionService | None = Depends(optional_service)):
    return HealthResponse(status="ok", model_loaded=service is not None)


@app.get("/model/info", response_model=ModelInfoResponse)
def model_info(service: PredictionService = Depends(get_service)):
    return ModelInfoResponse(**service.metadata)


@app.get("/features", response_model=FeaturesResponse)
def features(service: PredictionService = Depends(get_service)):
    return FeaturesResponse(
        features=service.schema["feature_order"],
        categorical_values=service.schema["categorical_values"],
    )


@app.post("/predict", response_model=PredictionResponse)
def predict(payload: HouseFeatures, service: PredictionService = Depends(get_service)):
    return make_response(service, payload)


@app.post("/predict/batch", response_model=BatchResponse)
def predict_batch(payload: BatchRequest, service: PredictionService = Depends(get_service)):
    return BatchResponse(predictions=[make_response(service, house) for house in payload.houses])
