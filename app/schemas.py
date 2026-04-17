from pydantic import BaseModel, Field, ConfigDict
from typing import Annotated, Optional, List, Dict
from typing import Literal


class PropertyFeatures(BaseModel):

    model_config = ConfigDict(populate_by_name=True)

    OverallQual: int = Field(..., description="Overall material and finish quality")
    GrLivArea: int = Field(..., description="Above ground living area")
    GarageCars: int = Field(..., description="Number of garage cars")
    GarageArea: int = Field(..., description="Garage area in square feet")
    FirstFlrSF: int = Field(..., alias="1stFlrSF", description="First floor square feet")
    YearBuilt: int = Field(..., description="Original construction year")
    LotArea: int = Field(..., description="Lot size in square feet")

    # ordinal categorical (still required)
    BsmtQual: Annotated[
        Literal["Ex", "Gd", "TA", "Fa", "Po"],
        Field(description="Basement quality: Ex (Excellent), Gd (Good), TA (Typical/Average), Fa (Fair), Po (Poor)")
    ]

    BsmtFinSF1: int = Field(..., description="Type 1 finished square feet")


class ExtractionRequest(BaseModel):
    user_text: str = Field(..., description="User's description of the property")


class ExtractionResponse(BaseModel):
    status: str
    features: Dict
    missing_fields: List[str]
    is_complete: bool
    message: str


class PredictRequest(BaseModel):
    features: PropertyFeatures


class PredictResponse(BaseModel):
    status: str
    prediction: float
    interpretation: str