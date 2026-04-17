import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.title("🏡 AI Real Estate Agent")

# =========================
# SESSION STATE (memory)
# =========================

# initialization of session state
if "features" not in st.session_state:
    st.session_state.features = {}

if "missing" not in st.session_state:
    st.session_state.missing = []

if "ready_to_predict" not in st.session_state:
    st.session_state.ready_to_predict = False

# =========================
# STEP 1 - USER TEXT INPUT
# =========================
user_text = st.text_area("Describe your house")

if st.button("Process My Data"):

    res = requests.post(
        f"{API_URL}/extract",
        json={"user_text": user_text}
    )

    if res.status_code == 200:
        data = res.json()

        st.session_state.features = data["features"]
        st.session_state.missing = data["missing_fields"]
        st.session_state.ready_to_predict = False

        st.success("Features extracted!")

    else:
        st.error("Extraction failed")

# =========================
# STEP 2 - SHOW EXTRACTED
# =========================
if st.session_state.features:

    st.subheader("Extracted Features")

    st.json(st.session_state.features)

    # =========================
    # STEP 3 - MISSING INPUTS
    # =========================
    if st.session_state.missing:

        st.warning("Please fill missing values:")

        for field in st.session_state.missing:

            if field == "BsmtQual":
                st.session_state.features[field] = st.selectbox(
                    field,
                    ["Ex", "Gd", "TA", "Fa", "Po"],
                    key=field
                )
            else:
                st.session_state.features[field] = st.number_input(
                    field,
                    value=0,
                    key=field
                )
        # 🔥 ADD THIS BUTTON
        if st.button("Confirm Features"):
            st.session_state.missing = []
            st.session_state.ready_to_predict = True
            st.success("All features confirmed!")

    else:
        st.session_state.ready_to_predict = True



# =========================
# STEP 4 - PREDICT BUTTON
# =========================
if st.session_state.features and not st.session_state.missing:

    st.session_state.ready_to_predict = True

if st.session_state.ready_to_predict:

    if st.button("Predict Price"):

        res = requests.post(
            f"{API_URL}/predict",
            json=st.session_state.features
        )

        if res.status_code == 200:
            result = res.json()

            st.success(f"Predicted Price: ${result['prediction']:,.2f}")
            st.subheader("AI Explanation")
            st.write(result["interpretation"])

        else:
            st.error("Prediction failed")