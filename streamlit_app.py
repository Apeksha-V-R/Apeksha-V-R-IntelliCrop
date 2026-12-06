
import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

st.set_page_config(
    page_title="IntelliCrop",
    page_icon="🌱",
    layout="centered"
)

st.title("🌱 IntelliCrop")
st.subheader("AI-Based Crop Suitability and Smart Irrigation System")

st.write(
    "Enter your soil and climate details "
    "to explore suitable crop recommendations."
)

DATA_URL = (
    "https://raw.githubusercontent.com/"
    "gabbygab1233/Crop-Recommender/main/"
    "Crop_recommendation.csv"
)

@st.cache_resource
def train_model():
    data = pd.read_csv(DATA_URL)

    features = [
        "N", "P", "K", "temperature",
        "humidity", "ph", "rainfall"
    ]

    model = RandomForestClassifier(
        n_estimators=150,
        random_state=42
    )

    model.fit(data[features], data["label"])

    return model, features

try:
    model, features = train_model()

    st.success("AI crop recommendation model is ready!")

    st.header("Enter Soil and Climate Details")

    N = st.number_input("Nitrogen (N)", 0, 200, 50)
    P = st.number_input("Phosphorus (P)", 0, 200, 50)
    K = st.number_input("Potassium (K)", 0, 200, 50)

    ph = st.number_input("Soil pH", 0.0, 14.0, 6.5)
    temperature = st.number_input(
        "Temperature (°C)", 0.0, 50.0, 25.0
    )
    humidity = st.number_input(
        "Humidity (%)", 0.0, 100.0, 70.0
    )
    rainfall = st.number_input(
        "Rainfall (mm)", 0.0, 500.0, 100.0
    )

    if st.button("Find Suitable Crops"):

        input_data = pd.DataFrame(
            [[N, P, K, temperature, humidity, ph, rainfall]],
            columns=features
        )

        scores = model.predict_proba(input_data)[0]
        crops = model.classes_

        results = sorted(
            zip(crops, scores),
            key=lambda item: item[1],
            reverse=True
        )[:3]

        st.header("🌾 Top 3 Crop Recommendations")

        for crop, score in results:
            st.write(f"**{crop.title()}**")
            st.progress(float(score))
            st.write(f"Model ranking score: {score * 100:.1f}%")

        st.info(
            "These are model-based suggestions, not guarantees "
            "of crop success. Check local soil, season and "
            "agricultural guidance before planting."
        )

except Exception as error:
    st.error("The model could not load. Please try again.")
    st.caption(str(error))
