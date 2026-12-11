from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class HouseFeatures(BaseModel):
    model_config = ConfigDict(allow_inf_nan=False)

    OverallQual: int = Field(ge=1, le=10)
    GrLivArea: float = Field(gt=0)
    FirstFlrSF: float = Field(ge=0)
    TotalBsmtSF: float = Field(ge=0)
    GarageCars: float = Field(ge=0)
    YearBuilt: int = Field(ge=1800, le=2010)
    YrSold: int = Field(ge=2006, le=2010)
    FullBath: int = Field(ge=0)
    TotRmsAbvGrd: int = Field(ge=0)
    Neighborhood: str
    KitchenQual: Literal["Ex", "Gd", "TA", "Fa", "Po"]
    CentralAir: Literal["Y", "N"]


class PredictionResponse(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    prediction: float
    currency: str = "USD"
    model_version: str


class BatchRequest(BaseModel):
    houses: list[HouseFeatures] = Field(min_length=1, max_length=100)


class BatchResponse(BaseModel):
    predictions: list[PredictionResponse]


class HealthResponse(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    status: str
    model_loaded: bool


class ModelInfoResponse(BaseModel):
    version: str
    model: str
    metrics_val: dict[str, float]
    metrics_test: dict[str, float]


class FeaturesResponse(BaseModel):
    features: list[str]
    categorical_values: dict[str, list[str]]
