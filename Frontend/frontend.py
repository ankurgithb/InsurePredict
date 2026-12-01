import streamlit as st #type:ignore
import requests
import os

API_URL = "http://apiml-backend:8000/predict"


st.set_page_config(page_title="InsurePredict",page_icon="📊", layout="centered")


st.markdown("""
<style> 

    .stApp {
        background-color: #f5f7fb;
        color: #1e293b;
    }

    .main .block-container {
        max-width: 850px;padding-top: 2.5rem;padding-bottom: 3rem;
    }

    /* Text visibility */
    .stMarkdown p, .stMarkdown h2, .stMarkdown h3 {
        color: #1e293b !important;
    }

    label, [data-testid="stWidgetLabel"] p {
        color: #1e293b !important;
        font-weight: 500;
    }

    /* Hero section */
    .hero {
        background: linear-gradient(120deg, #153b63, #287a86);padding: 2rem;border-radius: 16px;color: white;margin-bottom: 1.5rem;
    }

    .hero h1 {
        color: white !important;margin-bottom: 0.4rem;font-size: 2rem;
    }

    .hero p {
        color: #e5eef5 !important;margin-bottom: 0;
    }

    /* Input fields */
    input {
        background-color: white !important;
        color: #1e293b !important;
    }

    [data-baseweb="select"] > div {
        background-color: white !important;
        color: #1e293b !important;
    }

    [data-baseweb="select"] span {
        color: #1e293b !important;
    }

    /* Number input buttons */
    [data-testid="stNumberInput"] button {
        background-color: #e2e8f0 !important;
        color: #1e293b !important;
    }

    /* Submit button */
    div.stButton > button, div.stFormSubmitButton > button {
        width: 100%;border-radius: 8px;height: 3rem;font-weight: 600;background-color: #1d6477;color: white !important;border: none;
    }

    div.stButton > button:hover, div.stFormSubmitButton > button:hover {
        background-color: #164e60;color: white !important;
    }

    /* Result box */
    .result-box {
        background-color: white;padding: 1.5rem;border-radius: 12px;border: 1px solid #e3e8ef;margin-top: 1rem;
    }

    .result-label {
        color: #64748b;font-size: 0.95rem;
    }

    .result-value {
        color: #153b63;font-size: 2rem;font-weight: 700;
    }

    .footer-note {
        color: #64748b !important;font-size: 0.82rem;text-align: center;margin-top: 2rem;
    }

</style>
""", unsafe_allow_html=True)


st.markdown("""
<div class="hero">
    <h1>Insurance Cost Estimator</h1>
    <p>Enter a few details to get an estimated medical insurance charge.</p>
</div>
""", unsafe_allow_html=True)


st.subheader("Your Details")
st.write("All fields are required to generate an estimate.")


with st.form("insurance_form"):

    col1, col2 = st.columns(2)

    with col1:

        age = st.number_input(
            "Age",min_value=1,max_value=119,value=30
        )

        sex = st.selectbox("Sex",["male", "female"]
        )

        bmi = st.number_input(
            "BMI",min_value=1.0,max_value=99.9,value=27.5,step=0.1
        )

    with col2:

        children = st.number_input(
            "Number of children",min_value=0,max_value=20, value = 0
        )

        smoker = st.selectbox("Do you smoke?",["no", "yes"]
        )

        region = st.selectbox("Region",["southwest", "southeast", "northwest", "northeast"]
        )

    submitted = st.form_submit_button("Estimate Insurance Cost")


if submitted:

    user_data = {
        "age": age,
        "sex": sex,
        "bmi": bmi,
        "children": children,
        "smoker": smoker,
        "region": region
    }

    try:

        with st.spinner("Calculating your estimate..."):

            response = requests.post(
                API_URL,
                json=user_data,
                timeout=10
            )

        if response.status_code == 200:

            result = response.json()

            predicted_charges = result["predicted_insurance_charges"]

            st.markdown(
                f"""
                <div class="result-box">
                    <div class="result-label">
                        Estimated medical insurance charges
                    </div>
                    <div class="result-value">
                        ${predicted_charges:,.2f}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.caption(
                "This is a model-generated estimate, not an actual insurance quote."
            )

        else:
            st.error(f"API Error: {response.status_code}")
            st.write(response.text)

    except requests.exceptions.ConnectionError:
        st.error(
            "Could not connect to the API. Make sure your FastAPI server is running."
        )

        st.info(f"Expected API URL: {API_URL}")

    except requests.exceptions.Timeout:
        st.error("The API took too long to respond. Please try again.")

    except (KeyError, ValueError):
        st.error("Unexpected API response. Check your FastAPI response format.")


st.markdown(
    "<div class='footer-note'>Powered by FastAPI and Random Forest Regression</div>",
    unsafe_allow_html=True
)