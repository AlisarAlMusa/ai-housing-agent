# 🏡 AI Real Estate Agent

An end-to-end AI system that converts natural language property descriptions into structured features, predicts house prices using Machine Learning, and can be extended with LLM-based explanations.

---

# 🚀 Project Overview

This project implements a **two-stage AI pipeline**:

User text → LLM feature extraction → human validation → ML prediction → response

---

# 🧠 Pipeline Flow

User Input (Natural Language)
↓
/extract (LLM extracts features)
↓
User fills missing fields (if any)
↓
/predict (ML model inference)
↓
Final price prediction


---

# 📊 Dataset & Features

Dataset: Ames Housing Dataset

Selected features used in the model:

- OverallQual
- GrLivArea
- GarageCars
- GarageArea
- 1stFlrSF
- YearBuilt
- LotArea
- BsmtQual
- BsmtFinSF1

---

# 🧪 API Endpoints

## 1. Extract Features

**POST** `/extract`

### Input: "A house built in 2005 with 2 garages, 1800 sqft living area..."

### Output:
```json
{
  "features": {
    "OverallQual": 8,
    "GrLivArea": 1800
  },
  "missing_fields": [
    "GarageArea",
    "BsmtQual"
  ],
  "is_complete": false
}

## 2. Predict Price

POST `/predict`

Input: {
  "OverallQual": 8,
  "GrLivArea": 1800,
  "GarageCars": 2,
  "GarageArea": 500,
  "1stFlrSF": 1200,
  "YearBuilt": 2005,
  "LotArea": 9000,
  "BsmtQual": "Ex",
  "BsmtFinSF1": 800
}
Output: {
  "prediction": 255270.15,
  "status": "success"
}

# Tech Stack:

Python 3.11
FastAPI
scikit-learn
pandas
Pydantic
joblib
OpenRouter LLM
Uvicorn

# project structure 
project/
│
├── app/
│   ├── main.py
│   ├── routers.py
│   ├── schemas.py
│   ├── config.py
│   └── services/
│       ├── llm_service.py
│       └── ml_service.py
│
├── model/
│   └── rf_model_pipeline.pkl
│
├── requirements.txt
├── .gitignore
└── README.md