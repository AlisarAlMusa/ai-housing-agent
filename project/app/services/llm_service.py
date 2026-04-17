import json
from app.services.llm_client import client
from app.prompts import PROMPT_V1, PROMPT_V2, PROMPT_V3, STAGE2_PROMPT
from app.config import MODEL_STATS

MODEL = "arcee-ai/trinity-large-preview:free"

def extract_features(user_text: str, version: str = "v1"):

    if version == "v1":
        prompt = PROMPT_V1 
    elif version == "v2": 
        prompt = PROMPT_V2
    else: 
        prompt = PROMPT_V3

    response = client.chat.completions.create(
        model= MODEL,
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": user_text}
        ],
        temperature=0
    )

    content = response.choices[0].message.content

    try:
        features = json.loads(content)
    except Exception:
        raise ValueError("LLM returned invalid JSON")

    print("LLM RAW OUTPUT:", content)
    missing_fields = [
        k for k, v in features.items() if v is None
    ]

    return {
        "features": features,
        "missing_fields": missing_fields
    }


def interpret_prediction(features: dict, prediction: float):

    prompt = STAGE2_PROMPT.format(
        features=features,
        prediction=prediction,
        stats=MODEL_STATS
    )

    response = client.chat.completions.create(
        model= MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content