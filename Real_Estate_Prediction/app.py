import streamlit as st
import pickle
import numpy as np

# Load the trained model
with open("house_price_model.pkl", "rb") as file:
    model = pickle.load(file)

# App title
st.title("🏠 House Price Prediction App")
st.markdown("Enter the house details below to predict price per unit area.")

# Input fields
house_age = st.number_input("House Age (in years)", min_value=0.0, step=0.5)
distance_to_mrt = st.number_input("Distance to the nearest MRT station (meters)", min_value=0.0, step=10.0)
num_convenience_stores = st.number_input("Number of Convenience Stores", min_value=0, step=1)
latitude = st.number_input("Latitude", format="%.6f")
longitude = st.number_input("Longitude", format="%.6f")

# Styling for the button
button_style = """
<style>
div.stButton > button {
    background-color: #4CAF50;
    color: white;
    border-radius: 12px;
    padding: 10px 24px;
    box-shadow: 2px 2px 10px rgba(0,0,0,0.2);
}
</style>
"""
st.markdown(button_style, unsafe_allow_html=True)

# Predict button
if st.button("Predict Price"):
    # Make prediction
    input_data = np.array([[house_age, distance_to_mrt, num_convenience_stores, latitude, longitude]])
    prediction = model.predict(input_data)

    # Display result
    st.success(f"🏡 Predicted House Price per Unit Area: **{prediction[0]:.2f}**")
    st.balloons()
