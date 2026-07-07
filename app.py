import streamlit as st
import pandas as pd
import joblib
from explain import explain_threat
from llm_explain import generate_llm_explanation

model = joblib.load("models/threat_model.pkl")
protocol_encoder = joblib.load("models/protocol_encoder.pkl")
service_encoder = joblib.load("models/service_encoder.pkl")
label_encoder = joblib.load("models/label_encoder.pkl")


st.set_page_config(
    page_title="Sentinel AI",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Sentinel AI")
st.subheader("AI Behavioural Threat Detection System")

st.write(
    "Upload cybersecurity log data and allow Sentinel AI to detect normal and suspicious behaviour."
)


uploaded_file = st.file_uploader("Upload CSV Log File", type=["csv"])


def risk_level(row):
    if row["prediction"] == "attack":
        if row["failed_logins"] >= 4 or row["src_bytes"] >= 5000 or row["login_hour"] <= 3:
            return "High Risk"
        return "Medium Risk"
    return "Low Risk"


if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)

    st.subheader("Uploaded Data")
    st.dataframe(data)

    prediction_data = data.copy()
    if "label" in prediction_data.columns:
        prediction_data = prediction_data.drop("label", axis=1)

    prediction_data["protocol"] = protocol_encoder.transform(prediction_data["protocol"])
    prediction_data["service"] = service_encoder.transform(prediction_data["service"])

    predictions = model.predict(prediction_data)

    data["prediction"] = label_encoder.inverse_transform(predictions)
    data["risk_level"] = data.apply(risk_level, axis=1)
    data["explanation"] = data.apply(explain_threat, axis=1)
    
    st.subheader("Threat Detection Results")
    st.dataframe(data)

    total_records = len(data)
    attack_count = len(data[data["prediction"] == "attack"])
    normal_count = len(data[data["prediction"] == "normal"])
    high_risk_count = len(data[data["risk_level"] == "High Risk"])

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Records", total_records)
    col2.metric("Normal Activity", normal_count)
    col3.metric("Suspicious Activity", attack_count)
    col4.metric("High Risk", high_risk_count)

    st.subheader("AI Recommendation")

    if high_risk_count > 0:
        st.error(
            "High-risk activity detected. Recommended action: investigate affected users, review access logs, and temporarily restrict suspicious accounts."
        )
    elif attack_count > 0:
        st.warning(
            "Suspicious behaviour detected. Recommended action: monitor affected activity and perform additional verification."
        )
    else:
        st.success(
            "No suspicious behaviour detected. Continue routine monitoring."
        )
    st.subheader("LLM Threat Explanation")

    high_risk_data = data[data["risk_level"] == "High Risk"]

    if len(high_risk_data) > 0:
        selected_index = st.selectbox(
        "Select high-risk activity to explain",
        high_risk_data.index
    )
    
    if st.button("Generate AI Explanation"):
        explanation = generate_llm_explanation(data.loc[selected_index])
        st.write(explanation)
else:
    st.info("Please upload CSV file to begin analysis.")


