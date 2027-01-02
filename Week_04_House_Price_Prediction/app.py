
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Load trained model
model_path = Path(__file__).parent / "outputs" / "house_price_model.pkl"
model = joblib.load(model_path)

st.title("House Price Prediction System")
st.write("Enter the property details to estimate its house price.")

# Input fields
med_inc = st.number_input("Median Income", min_value=0.0, value=3.0)
house_age = st.number_input("House Age", min_value=0.0, value=20.0)
ave_rooms = st.number_input("Average Rooms", min_value=0.0, value=5.0)
ave_bedrms = st.number_input("Average Bedrooms", min_value=0.0, value=1.0)
population = st.number_input("Population", min_value=0.0, value=1000.0)
ave_occup = st.number_input("Average Occupancy", min_value=0.0, value=3.0)
latitude = st.number_input("Latitude", value=34.0)
longitude = st.number_input("Longitude", value=-118.0)

if st.button("Predict House Price"):
    input_data = pd.DataFrame([[
        med_inc, house_age, ave_rooms, ave_bedrms,
        population, ave_occup, latitude, longitude
    ]], columns=[
        "MedInc", "HouseAge", "AveRooms", "AveBedrms",
        "Population", "AveOccup", "Latitude", "Longitude"
    ])

    prediction = model.predict(input_data)[0]

    st.success(f"Predicted House Price: ${prediction * 100000:,.2f}")
