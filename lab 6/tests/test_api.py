from fastapi import HTTPException

from src.api.app import app
from src.api.deps import get_service


def test_valid_request(client, house):
    response = client.post("/predict", json=house)
    assert response.status_code == 200
    assert response.json()["prediction"] > 0


def test_missing_field(client, house):
    del house["GrLivArea"]
    assert client.post("/predict", json=house).status_code == 422


def test_negative_area(client, house):
    house["GrLivArea"] = -100
    assert client.post("/predict", json=house).status_code == 422


def test_same_requests_same_prediction(client, house):
    first = client.post("/predict", json=house).json()
    second = client.post("/predict", json=house).json()
    assert first == second


def test_unknown_neighborhood(client, house):
    house["Neighborhood"] = "Unknown"
    assert client.post("/predict", json=house).status_code == 200


def test_information_endpoints(client):
    assert client.get("/health").json() == {"status": "ok", "model_loaded": True}
    assert client.get("/model/info").status_code == 200
    assert len(client.get("/features").json()["features"]) == 12


def test_batch(client, house):
    response = client.post("/predict/batch", json={"houses": [house, house]})
    assert response.status_code == 200
    assert len(response.json()["predictions"]) == 2
    assert client.post("/predict/batch", json={"houses": [house] * 101}).status_code == 422


def test_model_not_loaded(client, house):
    def unavailable():
        raise HTTPException(status_code=503)

    app.dependency_overrides[get_service] = unavailable
    try:
        assert client.post("/predict", json=house).status_code == 503
    finally:
        app.dependency_overrides.clear()


def test_not_a_number(client, house):
    house["GrLivArea"] = float("nan")
    body = str(house).replace("'", '"').replace("nan", "NaN")
    response = client.post(
        "/predict", content=body, headers={"Content-Type": "application/json"}
    )
    assert response.status_code == 422
