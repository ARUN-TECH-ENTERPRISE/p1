import streamlit as st
import pandas as pd
import pickle

# Load model
with open("model_pickle", "rb") as file:
    model = pickle.load(file)

st.set_page_config(page_title="Cab Fare Prediction", page_icon="🚖")

st.title("🚖 Cab Fare Prediction")
st.write("Enter the trip details below.")

distance = st.number_input(
    "Distance (km)",
    min_value=0.0,
    value=5.0,
    step=0.5
)

duration = st.number_input(
    "Duration (minutes)",
    min_value=0.0,
    value=15.0,
    step=1.0
)

if st.button("Predict Fare"):

    input_data = pd.DataFrame({
        "Distance_km": [distance],
        "Duration_min": [duration]
    })

    prediction = model.predict(input_data)

    st.success(f"Estimated Fare: ₹{prediction[0]:.2f}")