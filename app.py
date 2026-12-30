import streamlit as st
import pandas as pd
import joblib
import os

# Page configuration
st.set_page_config(
    page_title="Diabetes Prediction",
    page_icon="🩺",
    layout="centered"
)

# Load trained model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "model.pkl")

model = joblib.load(model_path)

# Application title
st.title("🩺 Diabetes Prediction App")

st.write("Enter patient details below to predict diabetes.")

st.divider()

# Patient input fields
st.subheader("Patient Information")

col1, col2 = st.columns(2)

with col1:
    pregnancies = st.number_input(
        "Pregnancies", min_value=0, value=1
    )

    glucose = st.number_input(
        "Glucose", min_value=0, value=120
    )

    blood_pressure = st.number_input(
        "Blood Pressure", min_value=0, value=70
    )

    skin_thickness = st.number_input(
        "Skin Thickness", min_value=0, value=20
    )

with col2:
    insulin = st.number_input(
        "Insulin", min_value=0, value=80
    )

    bmi = st.number_input(
        "BMI", min_value=0.0, value=25.0
    )

    dpf = st.number_input(
        "Diabetes Pedigree Function",
        min_value=0.0, value=0.5
    )

    age = st.number_input(
        "Age", min_value=1, value=30
    )

st.divider()

# Prediction
if st.button("Predict Diabetes", type="primary"):

    input_data = pd.DataFrame([{
        'Pregnancies': pregnancies,
        'Glucose': glucose,
        'BloodPressure': blood_pressure,
        'SkinThickness': skin_thickness,
        'Insulin': insulin,
        'BMI': bmi,
        'DiabetesPedigreeFunction': dpf,
        'Age': age
    }])

    # Predict
    prediction = model.predict(input_data)

    probability = model.predict_proba(input_data)[0][1]

    st.subheader("Prediction Result")

    if prediction[0] == 1:
        st.warning("Model predicts: Diabetes")
    else:
        st.success("Model predicts: No Diabetes")

    st.metric(
        "Probability of Diabetes",
        f"{probability * 100:.2f}%"
    )

    st.caption(
        "Educational project only. Not a medical diagnosis."
    )
