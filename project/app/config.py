# app/config.py
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "model" / "rf_model_pipeline.pkl"

MODEL_STATS = {
    "median_price": 163000,
    "min_price": 34900,
    "max_price": 755000,
    "mean_price":180921,
    "std_price": 79442
}