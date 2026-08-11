import streamlit as st
import matplotlib.pyplot as plt

from services.forecasting_service import predict_aqi


def get_aqi_status(aqi):

    if aqi <= 50:
        return "🟢 Good", "Air quality is satisfactory."

    elif aqi <= 100:
        return "🟡 Satisfactory", "Acceptable air quality."

    elif aqi <= 200:
        return "🟠 Moderate", "Sensitive groups should reduce prolonged outdoor activity."

    elif aqi <= 300:
        return "🔴 Poor", "Reduce outdoor activities."

    elif aqi <= 400:
        return "🟣 Very Poor", "Health effects may be experienced."

    else:
        return "⚫ Severe", "Avoid outdoor exposure."


def show():

    st.title("🌫 AQI Forecast")

    st.write("Enter the last 10 AQI readings")

    values = []

    cols = st.columns(2)

    for i in range(10):

        with cols[i % 2]:

            value = st.number_input(
                f"AQI Reading {i+1}",
                min_value=0.0,
                max_value=1000.0,
                value=100.0,
                key=f"aqi_{i}"
            )

            values.append(value)

    if st.button("Predict AQI"):

        with st.spinner("Forecasting AQI..."):

            prediction = predict_aqi(values)

        status, advice = get_aqi_status(prediction)

        st.success(f"Predicted AQI : {prediction:.2f}")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Predicted AQI", f"{prediction:.2f}")

        with col2:
            st.metric("Category", status)

        st.info(advice)

        series = values + [prediction]

        fig, ax = plt.subplots(figsize=(8,4))

        ax.plot(series, marker="o")

        ax.set_title("AQI Forecast")

        ax.set_xlabel("Time")

        ax.set_ylabel("AQI")

        st.pyplot(fig)