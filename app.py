import streamlit as st
import pandas as pd
import pickle
import os

st.set_page_config(
    page_title="Dairy Farm Classification",
    page_icon="🥛",
    layout="centered"
)

st.title("🥛 Dairy Farm Classification")

# -----------------------------
# Check Model File
# -----------------------------
MODEL_FILE = "dairy_farm_model.pkl"

if not os.path.exists(MODEL_FILE):
    st.error(f"❌ Model file '{MODEL_FILE}' not found.")
    st.info("Place dairy_farm_model.pkl in the same folder as app.py.")
    st.stop()

# -----------------------------
# Load Model
# -----------------------------
with open(MODEL_FILE, "rb") as file:
    model = pickle.load(file)

st.write("Enter the farm details below.")

# -----------------------------
# Inputs
# -----------------------------
cows = st.number_input("Number of Cows", min_value=0, value=50)
feed_quality = st.slider("Feed Quality", 1, 10, 5)
water_availability = st.slider("Water Availability", 1, 10, 5)
vet_checkups = st.number_input("Vet Checkups per Year", min_value=0, value=6)
milk_yield = st.number_input("Milk Yield (Litres/Day)", min_value=0.0, value=200.0)
farm_size = st.number_input("Farm Size (Acres)", min_value=0.0, value=5.0)
hygiene_score = st.slider("Hygiene Score", 1, 10, 5)

electricity = st.selectbox("Electricity Available", ["Yes", "No"])
electricity = 1 if electricity == "Yes" else 0

# -----------------------------
# Predict
# -----------------------------
if st.button("Predict"):

    data = pd.DataFrame([[
        cows,
        feed_quality,
        water_availability,
        vet_checkups,
        milk_yield,
        farm_size,
        hygiene_score,
        electricity
    ]], columns=[
        "Cows",
        "Feed_Quality",
        "Water_Availability",
        "Vet_Checkups",
        "Milk_Yield",
        "Farm_Size",
        "Hygiene_Score",
        "Electricity"
    ])

    try:
        prediction = model.predict(data)
        st.success(f"Prediction: {prediction[0]}")
    except Exception as e:
        st.error(f"Prediction Error: {e}")
