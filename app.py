
import streamlit as st
import pandas as pd
import joblib

# 1. Load the trained model
model = joblib.load("models/crop_recommendation_model.pkl")

# 2. Application title
st.title("Crop Recommendation System")

st.write(
    "Enter soil nutrients and weather conditions "
    "to get a crop prediction."
)

# 3. Input fields
st.header("Enter Agricultural Details")

N = st.number_input("Nitrogen (N)", min_value=0.0, max_value=200.0, value=50.0)
P = st.number_input("Phosphorus (P)", min_value=0.0, max_value=200.0, value=50.0)
K = st.number_input("Potassium (K)", min_value=0.0, max_value=300.0, value=50.0)

temperature = st.number_input("Temperature (°C)", min_value=0.0, max_value=60.0, value=25.0)
humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=70.0)
ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, value=6.5)
rainfall = st.number_input("Rainfall (mm)", min_value=0.0, max_value=500.0, value=100.0)

# 4. Prediction button
if st.button("Recommend Crop"):

    input_data = pd.DataFrame(
        [[N, P, K, temperature, humidity, ph, rainfall]],
        columns=[
            "N", "P", "K", "temperature",
            "humidity", "ph", "rainfall"
        ]
    )

    prediction = model.predict(input_data)

    st.success("Recommended Crop: " + prediction[0].capitalize())

st.write("---")
st.caption("Machine Learning Project | Crop Recommendation System")
