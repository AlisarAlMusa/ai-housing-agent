import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000"

FEATURE_LABELS = {
    "OverallQual": "Overall quality",
    "GrLivArea": "Living area",
    "GarageCars": "Garage capacity",
    "GarageArea": "Garage area",
    "1stFlrSF": "First-floor area",
    "FirstFlrSF": "First-floor area",
    "YearBuilt": "Year built",
    "LotArea": "Lot area",
    "BsmtQual": "Basement quality",
    "BsmtFinSF1": "Finished basement area",
}


def prettify_feature_name(name: str) -> str:
    return FEATURE_LABELS.get(name, name)


def format_feature_value(name: str, value) -> str:
    if value is None:
        return "Missing"
    if name in {"GrLivArea", "GarageArea", "1stFlrSF", "FirstFlrSF", "LotArea", "BsmtFinSF1"}:
        return f"{value:,} sqft"
    return str(value)


st.set_page_config(
    page_title="AI Real Estate Agent",
    page_icon="house",
    layout="wide",
)

st.markdown(
    """
    <style>
        .stApp {
            background:
                radial-gradient(circle at top left, rgba(14, 165, 233, 0.18), transparent 28%),
                radial-gradient(circle at top right, rgba(245, 158, 11, 0.18), transparent 25%),
                linear-gradient(180deg, #f7fafc 0%, #eef4f8 100%);
        }
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1120px;
        }
        .result-card {
            background: rgba(255, 255, 255, 0.82);
            border: 1px solid rgba(148, 163, 184, 0.24);
            border-radius: 24px;
            box-shadow: 0 20px 50px rgba(15, 23, 42, 0.08);
            backdrop-filter: blur(10px);
        }
        .result-card {
            padding: 1.35rem 1.4rem;
        }
        .eyebrow {
            display: inline-block;
            padding: 0.3rem 0.7rem;
            border-radius: 999px;
            background: #e0f2fe;
            color: #075985;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.04em;
            text-transform: uppercase;
        }
        .hero-title {
            font-size: 2.7rem;
            line-height: 1.05;
            font-weight: 800;
            color: #0f172a;
            margin: 0.9rem 0 0.4rem 0;
        }
        .section-title {
            color: #0f172a;
            font-size: 1.25rem;
            font-weight: 800;
            margin: 1.5rem 0 0.35rem 0;
        }
        .hero-copy,
        .step-copy {
            color: #334155;
            font-size: 1rem;
            line-height: 1.6;
            margin-bottom: 0;
        }
        .hero-copy {
            max-width: 820px;
            margin-bottom: 1.35rem;
        }
        .missing-banner {
            background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%);
            border: 1px solid #f59e0b;
            color: #92400e;
            border-radius: 18px;
            padding: 1rem 1.05rem;
            margin: 0.25rem 0 1rem 0;
            font-weight: 600;
        }
        .feature-list {
            margin-top: 0.45rem;
            color: #78350f;
            font-weight: 700;
        }
        .review-title {
            color: #0f172a;
            font-size: 0.98rem;
            font-weight: 700;
            margin: 0 0 0.55rem 0;
        }
        .table-shell {
            min-height: 100%;
        }
        .feature-table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 0;
            overflow: hidden;
            border-radius: 18px;
            background: rgba(255, 255, 255, 0.92);
            box-shadow: 0 16px 40px rgba(15, 23, 42, 0.06);
        }
        .feature-table th,
        .feature-table td {
            padding: 0.95rem 1rem;
            text-align: left;
            border-bottom: 1px solid rgba(226, 232, 240, 0.9);
        }
        .feature-table th {
            font-size: 0.82rem;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            color: #475569;
            background: rgba(248, 250, 252, 0.98);
        }
        .feature-table td {
            color: #0f172a;
            font-weight: 600;
        }
        .feature-table tr:last-child td {
            border-bottom: none;
        }
        .step-shell {
            margin-top: 1rem;
            border-radius: 24px;
            overflow: hidden;
            border: 1px solid rgba(148, 163, 184, 0.26);
            background: rgba(255, 255, 255, 0.68);
            box-shadow: 0 20px 50px rgba(15, 23, 42, 0.06);
        }
        .step-shell + .step-shell {
            margin-top: 1rem;
        }
        .step-shell div[data-testid="stExpander"] {
            border: none;
            background: transparent;
        }
        .step-shell div[data-testid="stExpander"] details {
            background: transparent;
            border: none;
        }
        .step-shell div[data-testid="stExpander"] summary {
            padding: 1rem 1.1rem;
            font-weight: 800;
            color: #0f172a;
            font-size: 1.1rem;
        }
        .step-shell div[data-testid="stExpanderDetails"] {
            padding: 0 1.1rem 1.1rem 1.1rem;
        }
        .predict-wrap {
            margin-top: 1.2rem;
            text-align: center;
        }
        .prediction-number {
            font-size: 2.35rem;
            font-weight: 800;
            color: #0f172a;
            margin: 0.2rem 0 0.4rem 0;
        }
        .prediction-label {
            color: #475569;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            font-size: 0.78rem;
            font-weight: 700;
        }
        div[data-testid="stTextArea"] textarea {
            min-height: 360px;
            border-radius: 18px;
            border: 1px solid rgba(148, 163, 184, 0.45);
            background: rgba(255, 255, 255, 0.9);
            color: #0f172a;
            padding: 1rem 1rem 1.2rem 1rem;
        }
        div[data-testid="stButton"] > button {
            border-radius: 999px;
            border: none;
            min-height: 3.2rem;
            font-weight: 700;
            padding: 0.75rem 1.6rem;
            box-shadow: 0 12px 24px rgba(15, 23, 42, 0.12);
        }
        div[data-testid="stButton"] > button[kind="primary"] {
            background: linear-gradient(135deg, #0f172a 0%, #1d4ed8 100%);
            color: white;
        }
        div[data-testid="stButton"] > button:hover {
            transform: translateY(-1px);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

if "user_text" not in st.session_state:
    st.session_state.user_text = ""
if "features" not in st.session_state:
    st.session_state.features = {}
if "missing" not in st.session_state:
    st.session_state.missing = []
if "ready_to_predict" not in st.session_state:
    st.session_state.ready_to_predict = False
if "prediction" not in st.session_state:
    st.session_state.prediction = None
if "interpretation" not in st.session_state:
    st.session_state.interpretation = ""
if "is_processing_extract" not in st.session_state:
    st.session_state.is_processing_extract = False
if "is_processing_predict" not in st.session_state:
    st.session_state.is_processing_predict = False

st.markdown(
    """
    <span class="eyebrow">Smart Property Analysis</span>
    <h1 class="hero-title">Describe the home in plain English and get it's price estimation</h1>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="step-shell">', unsafe_allow_html=True)
with st.expander("Step 1. Describe the property", expanded=True):
    st.markdown(
        """
        <p class="step-copy">
            Start with the details you already know. Include size, year built, garage, basement, lot size, and overall quality. You will be notified of any missing details needed.
        </p>
        """,
        unsafe_allow_html=True,
    )

    if st.session_state.missing:
        missing_features = ", ".join(prettify_feature_name(item) for item in st.session_state.missing)
        st.markdown(
            f"""
            <div class="missing-banner">
                Add the missing features: <strong>{missing_features}</strong>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.session_state.user_text = st.text_area(
        "Property description",
        key="property_description",
        value=st.session_state.user_text,
        placeholder="Example: A house built in 2008 with 2 garage spaces, 1,850 sqft living area, 1,200 sqft first floor, 8,500 sqft lot, excellent basement quality, and 700 sqft finished basement.",
        label_visibility="collapsed",
        height=200,
    )

    if st.button(
        "Process Description",
        type="primary",
        use_container_width=True,
        disabled=st.session_state.is_processing_extract,
    ):
        st.session_state.is_processing_extract = True
        st.session_state.prediction = None
        st.session_state.interpretation = ""

        try:
            response = requests.post(
                f"{API_URL}/extract",
                json={"user_text": st.session_state.user_text},
                timeout=60,
            )
            response.raise_for_status()
            data = response.json()
        except requests.exceptions.RequestException:
            st.error("We could not reach the API. Make sure the FastAPI server is running on port 8001.")
        else:
            if data.get("status") == "success":
                st.session_state.features = data["features"]
                st.session_state.missing = data["missing_fields"]
                st.session_state.ready_to_predict = data["is_complete"]
                if not st.session_state.missing:
                    st.success("Your property profile is complete and ready for prediction.")
                    st.session_state.missing = []  # Clear missing fields
                else:
                    st.rerun()  # Force rerun to reflect updated missing features
            else:
                st.session_state.features = {}
                st.session_state.missing = []
                st.session_state.ready_to_predict = False
                st.error(data.get("message", "Extraction failed."))
        finally:
            st.session_state.is_processing_extract = False

    if st.session_state.features:
        st.markdown(
            """
            <div class="table-shell">
                <div class="review-title">Extracted features</div>
                <p class="step-copy">
                    Review what the system understood from your description before moving on to pricing.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        rows = "".join(
            f"<tr><td>{prettify_feature_name(name)}</td><td><span style='color: red;'>Missing</span></td></tr>"
            if name in st.session_state.missing
            else f"<tr><td>{prettify_feature_name(name)}</td><td>{format_feature_value(name, value)}</td></tr>"
            for name, value in st.session_state.features.items()
        )
        st.markdown(
            f"""
            <table class="feature-table">
                <thead>
                    <tr>
                        <th>Feature</th>
                        <th>Value</th>
                    </tr>
                </thead>
                <tbody>
                    {rows}
                </tbody>
            </table>
            """,
            unsafe_allow_html=True,
        )
st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="step-shell">', unsafe_allow_html=True)
with st.expander("Step 2. Predict the price", expanded=st.session_state.ready_to_predict):
    st.markdown(
        """
        <p class="step-copy">
            Once all required details are captured, generate an AI-assisted estimate and explanation.
        </p>
        """,
        unsafe_allow_html=True,
    )
    if not st.session_state.ready_to_predict or not st.session_state.features:
        st.info("Complete Step 1 first. When all required details are extracted, pricing will be available here.")
    else:
        st.markdown('<div class="predict-wrap">', unsafe_allow_html=True)
        center_col = st.columns([1, 1.4, 1])[1]
        with center_col:
            if st.button(
                "Predict Estimated Price",
                type="primary",
                use_container_width=True,
                disabled=st.session_state.is_processing_predict,
            ):
                st.session_state.is_processing_predict = True
                try:
                    response = requests.post(
                        f"{API_URL}/predict",
                        json=st.session_state.features,
                        timeout=60,
                    )
                    response.raise_for_status()
                    result = response.json()
                except requests.exceptions.RequestException:
                    st.error("We could not reach the prediction API. Make sure the FastAPI server is still running.")
                else:
                    if result.get("status") == "success":
                        st.session_state.prediction = result["prediction"]
                        st.session_state.interpretation = result.get("interpretation", "")
                    else:
                        st.error(result.get("status", "Prediction failed."))
                finally:
                    st.session_state.is_processing_predict = False
        st.markdown("</div>", unsafe_allow_html=True)

        if st.session_state.prediction is not None:
            st.markdown(
                f"""
                <div class="result-card">
                    <div class="prediction-label">Estimated Property Value</div>
                    <div class="prediction-number">${st.session_state.prediction:,.2f}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.subheader("AI Explanation")
            st.write(st.session_state.interpretation)
st.markdown("</div>", unsafe_allow_html=True)
