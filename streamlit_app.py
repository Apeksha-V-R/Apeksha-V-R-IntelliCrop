
import streamlit as st

st.set_page_config(
    page_title="IntelliCrop",
    page_icon="🌱",
    layout="centered"
)

st.title("🌱 IntelliCrop")
st.subheader("AI-Based Crop Suitability and Smart Irrigation System")

st.write(
    "Get crop recommendations using your soil "
    "and climate information."
)

st.header("Enter Soil and Climate Details")

N = st.number_input("Nitrogen (N)", 0, 200, 50)
P = st.number_input("Phosphorus (P)", 0, 200, 50)
K = st.number_input("Potassium (K)", 0, 200, 50)

ph = st.number_input("Soil pH", 0.0, 14.0, 6.5)
temperature = st.number_input("Temperature (°C)", 0.0, 50.0, 25.0)
humidity = st.number_input("Humidity (%)", 0.0, 100.0, 70.0)
rainfall = st.number_input("Rainfall (mm)", 0.0, 500.0, 100.0)

if st.button("Find Suitable Crops"):
    st.info("Your details have been entered successfully.")
    st.write("AI crop recommendation will be connected in the next step.")
    
