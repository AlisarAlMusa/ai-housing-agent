import json
from openai import APIConnectionError, APIStatusError, AuthenticationError
from app.services.llm_client import client
from app.prompts import PROMPT_V1, PROMPT_V2, PROMPT_V3, STAGE2_PROMPT
from app.config import MODEL_STATS

MODEL = "openrouter/elephant-alpha"
# arcee-ai/trinity-large-preview:free (worked also)

def extract_features(user_text: str, version: str = "v1"):

    if version == "v1":
        prompt = PROMPT_V1 
    elif version == "v2": 
        prompt = PROMPT_V2
    else: 
        prompt = PROMPT_V3

    try:
        response = client.chat.completions.create(
            model= MODEL,
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": user_text}
            ],
            temperature=0
        )
    except AuthenticationError as exc:
        raise ValueError("Authentication failed while calling OpenRouter. Check OPENROUTER_API_KEY.") from exc
    except APIConnectionError as exc:
        raise ValueError(
            "Could not connect to OpenRouter. Check your internet connection, DNS, VPN/firewall, or try again later."
        ) from exc
    except APIStatusError as exc:
        if exc.status_code == 429:
            raise ValueError(
                "OpenRouter is rate-limiting requests right now. Please wait 30-60 seconds and try again."
            ) from exc
        raise ValueError(f"OpenRouter request failed with status {exc.status_code}.") from exc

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

    try:
        response = client.chat.completions.create(
            model= MODEL,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
    except AuthenticationError as exc:
        raise ValueError("Authentication failed while calling OpenRouter. Check OPENROUTER_API_KEY.") from exc
    except APIConnectionError as exc:
        raise ValueError(
            "Could not connect to OpenRouter. Check your internet connection, DNS, VPN/firewall, or try again later."
        ) from exc
    except APIStatusError as exc:
        if exc.status_code == 429:
            raise ValueError(
                "OpenRouter is rate-limiting requests right now. Please wait 30-60 seconds and try again."
            ) from exc
        raise ValueError(f"OpenRouter request failed with status {exc.status_code}.") from exc

    return response.choices[0].message.content
