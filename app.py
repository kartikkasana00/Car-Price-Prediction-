import streamlit as st
import pandas as pd
import joblib

# -----------------------------
# Load Saved Files
# -----------------------------
model = joblib.load("car_price_model.pkl")
label_encoder = joblib.load("label_encoder.pkl")
feature_columns = joblib.load("feature_columns.pkl")

# -----------------------------
# Title
# -----------------------------
st.set_page_config(page_title="Car Price Prediction", page_icon="🚗")

st.title("🚗 Car Price Prediction")
st.write("Enter the car details below to predict its selling price.")

# -----------------------------
# User Inputs
# -----------------------------
car_name = st.selectbox(
    "Car Name",
    label_encoder.classes_
)

year = st.number_input(
    "Year",
    min_value=1990,
    max_value=2026,
    value=2018
)

km_driven = st.number_input(
    "KM Driven",
    min_value=0,
    value=50000
)

mileage = st.number_input(
    "Mileage (km/ltr)",
    min_value=0.0,
    value=20.0
)

engine = st.number_input(
    "Engine (CC)",
    min_value=500,
    value=1200
)

max_power = st.number_input(
    "Max Power",
    min_value=20.0,
    value=80.0
)

seats = st.number_input(
    "Seats",
    min_value=2,
    max_value=10,
    value=5
)

fuel = st.selectbox(
    "Fuel Type",
    ["CNG", "Diesel", "LPG", "Petrol"]
)

owner = st.selectbox(
    "Owner",
    [
        "First Owner",
        "Second Owner",
        "Third Owner",
        "Fourth & Above Owner",
        "Test Drive Car"
    ]
)

seller_type = st.selectbox(
    "Seller Type",
    [
        "Dealer",
        "Individual",
        "Trustmark Dealer"
    ]
)

transmission = st.selectbox(
    "Transmission",
    [
        "Automatic",
        "Manual"
    ]
)

# -----------------------------
# Prediction
# -----------------------------
if st.button("Predict Price"):

    # Label Encoding
    car_name_encoded = label_encoder.transform([car_name])[0]

    # One-Hot Encoding (Manual)
    input_data = {
        "name": car_name_encoded,
        "year": year,
        "km_driven": km_driven,
        "mileage(km/ltr/kg)": mileage,
        "engine": engine,
        "max_power": max_power,
        "seats": seats,

        "fuel_Diesel": 1 if fuel == "Diesel" else 0,
        "fuel_LPG": 1 if fuel == "LPG" else 0,
        "fuel_Petrol": 1 if fuel == "Petrol" else 0,

        "owner_Fourth & Above Owner": 1 if owner == "Fourth & Above Owner" else 0,
        "owner_Second Owner": 1 if owner == "Second Owner" else 0,
        "owner_Test Drive Car": 1 if owner == "Test Drive Car" else 0,
        "owner_Third Owner": 1 if owner == "Third Owner" else 0,

        "seller_type_Individual": 1 if seller_type == "Individual" else 0,
        "seller_type_Trustmark Dealer": 1 if seller_type == "Trustmark Dealer" else 0,

        "transmission_Manual": 1 if transmission == "Manual" else 0
    }

    input_df = pd.DataFrame([input_data])

    # Arrange columns exactly like training
    input_df = input_df.reindex(columns=feature_columns, fill_value=0)

    prediction = model.predict(input_df)[0]

    st.success(f"Estimated Car Price : ₹ {prediction:,.0f}")