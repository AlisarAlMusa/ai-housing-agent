from fastapi import APIRouter
from app.services.llm_service import extract_features
from app.services.ml_service import predict_price
from app.schemas import ExtractionRequest, ExtractionResponse, PredictResponse, PropertyFeatures
from app.services.llm_service import interpret_prediction

router = APIRouter()


@router.post("/extract", response_model=ExtractionResponse)
def extract(request: ExtractionRequest, version: str = "v1"):
    print("hello1")
    try:
        result = extract_features(request.user_text, version)

        missing = result["missing_fields"]
        is_complete = len(missing) == 0

        return ExtractionResponse(
            status="success",
            features=result["features"],
            missing_fields=missing,
            is_complete=is_complete,
            message="Complete" if is_complete else f"Missing: {missing}"
        )

    except Exception as e:
        print("EXTRACT ERROR:", e)

        return ExtractionResponse(
            status="error",
            features={},
            missing_fields=[],
            is_complete=False,
            message=str(e)
)

# Use cases: 
# Looking for a house around 1500 sqft with 2 garages in a good neighborhood
# A 2000 sqft house built in 2010 with 2 garages, basement finished area 600 sqft, lot size 9000 sqft, excellent quality basement and overall quality 8
# A well-maintained house built in 2005 with excellent basement quality (Ex) and 800 sqft finished basement area. The house has an overall quality of 8, living area of 1800 square feet, first floor size of 1200 sqft, lot size of 9000 sqft, 2 garage cars with 500 sqft garage area.

@router.post("/predict", response_model=PredictResponse)
def predict(features: PropertyFeatures):

    try:
        features_dict = features.dict()

        price = predict_price(features_dict)

        explanation = interpret_prediction(
            features= features_dict,
            prediction= price
        )

        return PredictResponse(
            status="success",
            prediction=price,
            interpretation=explanation
        )

    except Exception as e:
        print("PREDICT ERROR:", e)

        return PredictResponse(
            prediction=0.0,
            status=f"error: {str(e)}"
)