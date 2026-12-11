import pytest
from fastapi.testclient import TestClient

from src.api.app import app
from src.api.deps import get_service


@pytest.fixture(scope="session")
def client():
    try:
        get_service()
    except Exception:
        pytest.fail("Спочатку навчіть модель: python -m src.pipeline.trainer")
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def house():
    return {
        "OverallQual": 7, "GrLivArea": 1710, "FirstFlrSF": 856,
        "TotalBsmtSF": 856, "GarageCars": 2, "YearBuilt": 2003,
        "YrSold": 2008, "FullBath": 2, "TotRmsAbvGrd": 8,
        "Neighborhood": "CollgCr", "KitchenQual": "Gd", "CentralAir": "Y",
    }
