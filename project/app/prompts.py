
PROMPT_V1 = """
You are a structured feature extraction system.

Extract ONLY these features:
- OverallQual: "Overall material and finish quality"
- GrLivArea: "Above ground living area"
- GarageCars: "Number of garage cars"
- GarageArea: "Garage area in square feet"
- 1stFlrSF: "First floor square feet"
- YearBuilt: "Original construction year"
- LotArea: "Lot size in square feet"
- BsmtQual: "Basement quality: Ex (Excellent), Gd (Good), TA (Typical/Average), Fa (Fair), Po (Poor)"
- BsmtFinSF1: "Type 1 finished square feet"

If a value is missing → return null
Return ONLY valid JSON.
"""



PROMPT_V2 = """
You are a structured feature extraction system.

Extract ONLY these features:
- OverallQual
- GrLivArea
- GarageCars
- GarageArea
- 1stFlrSF
- YearBuilt
- LotArea
- BsmtQual
- BsmtFinSF1

If a value is missing → return null
Return ONLY valid JSON.
"""




PROMPT_V3 = """
Extract structured real estate features from user text.

Rules:
- Do not guess values
- Only extract explicitly mentioned values
- Missing values must be null

Return strict JSON only.
"""