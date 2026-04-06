import streamlit as st
import numpy as np
import pickle

# Set background image and font styling using CSS
def set_background(image_url):
    page_bg = f"""
    <style>
    .stApp {{
        background: url("{image_url}") no-repeat center center fixed;
        background-size: cover;
        background-attachment: fixed;
    }}
    
    /* Style the text elements */
    h1, h2, h3, h4, h5, h6, p, label, .stButton > button {{
        color: white !important;
        font-size: 18px !important;
        font-weight: bold;
        text-shadow: 1px 1px 2px black;
    }}

    /* Style input boxes */
    .stNumberInput > div > div > input {{
        font-size: 16px !important;
        font-weight: bold;
    }}
    
    /* Style success messages */
    .stAlert {{
        background-color: rgba(0, 0, 0, 0.7) !important;
        border-radius: 10px;
        padding: 10px;
    }}
    </style>
    """
    st.markdown(page_bg, unsafe_allow_html=True)

# Provide the URL of your background image
image_url = "https://t3.ftcdn.net/jpg/08/04/22/42/360_F_804224219_QdNW7DlskOWvDzon8xM4LQuxX62bdvdm.jpg"
set_background(image_url)

# Load the trained model
model_path = r"C:\Users\yanam\OneDrive - MSFT\3 Months Internship\ML project\crop_prediction_model.pkl"

try:
    with open(model_path, "rb") as file:
        model = pickle.load(file)
    st.success("✅ Model Loaded Successfully!")
except FileNotFoundError:
    st.error("❌ Error: Model file not found. Check the file path.")

# Title and description
st.title("🌾 Crop Recommendation System")
st.write("Enter soil and environmental parameters to get the best crop recommendation.")

# User Inputs
N = st.number_input("Nitrogen (N)", min_value=0, max_value=200, value=50)
P = st.number_input("Phosphorus (P)", min_value=0, max_value=200, value=50)
K = st.number_input("Potassium (K)", min_value=0, max_value=200, value=50)
temperature = st.number_input("Temperature (°C)", min_value=0.0, max_value=50.0, value=25.0)
humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=50.0)
pH = st.number_input("pH Level", min_value=0.0, max_value=14.0, value=6.5)
rainfall = st.number_input("Rainfall (mm)", min_value=0.0, max_value=500.0, value=100.0)

# Prediction
if st.button("Predict Crop"):
    try:
        input_data = np.array([[N, P, K, temperature, humidity, pH, rainfall]])

        # Predict
        prediction = model.predict(input_data)
        st.success(f"🌱 Recommended Crop: **{prediction[0].capitalize()}**")

    except Exception as e:
        st.error(f"❌ Prediction Error: {str(e)}")
