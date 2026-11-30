import json
import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Egypt Used Car Price", page_icon="🚗")
model = joblib.load("car_model.joblib")
opts = json.load(open("options.json", encoding="utf-8"))

st.title("🚗 Egypt Used Car Price Predictor")
brand = st.selectbox("Brand", sorted(opts["models"]))
car_model = st.selectbox("Model", opts["models"][brand])
info = opts["combos"][f"{brand}|{car_model}"]
year = st.slider("Year", 1990, 2026, min(max(2018, info["min_year"]), info["max_year"]))
mileage = st.number_input("Mileage (km)", 0, 500000, 80000, step=5000)
trans = st.selectbox("Transmission", info["transmission"] or ["Unknown"])
fuel = st.selectbox("Fuel", info["fuel"] or ["Unknown"])

if st.button("Predict price"):
    row = pd.DataFrame([{
        "brand": brand, "model": car_model,
        "transmission": None if trans == "Unknown" else trans,
        "fuel": None if fuel == "Unknown" else fuel,
        "source": "hatla2ee", "age": 2026 - year,
        "mileage_km": mileage, "is_premium": opts["premium"][brand],
    }])
    price = float(np.exp(model.predict(row)[0]))
    st.success(f"Estimated price: {price:,.0f} EGP")
    if not info["min_year"] <= year <= info["max_year"]:
        st.warning(f"This model appears in the data only for {info['min_year']}-{info['max_year']}, so the estimate is less reliable.")
    st.caption("Typical error is about 227k EGP. Less reliable for very expensive cars.")