import joblib
from app.config import MODEL_PATH
import pandas as pd

# load full pipeline
pipeline = joblib.load(MODEL_PATH)


def predict_price(features: dict) -> float:
    """
    features = raw validated dict from Pydantic
    """
    df = pd.DataFrame([features])
    df = df.rename(columns={"FirstFlrSF": "1stFlrSF"})
  
    # sklearn pipeline expects dict OR dataframe depending on training
    prediction = pipeline.predict(df)[0]

    return float(prediction)