from functools import lru_cache

from fastapi import HTTPException

from src.config import ROOT, load_config
from src.repository.local import LocalModelRepository
from src.services.prediction_service import PredictionService


@lru_cache(maxsize=1)
def load_service() -> PredictionService:
    config = load_config()
    repository = LocalModelRepository(ROOT / config["paths"]["artifacts"])
    return PredictionService(repository, config["version"])


def get_service() -> PredictionService:
    try:
        return load_service()
    except FileNotFoundError as error:
        raise HTTPException(status_code=503, detail="Модель не завантажена") from error
