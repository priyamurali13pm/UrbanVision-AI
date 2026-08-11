import streamlit as st
import pandas as pd

from services.dashboard_service import get_dashboard_data


def show():

    st.title("📊 UrbanVision Dashboard")

    df, summary = get_dashboard_data()

    # KPI Cards
    c1, c2, c3, c4 = st.columns(4)

    c1.metric("🚨 Total", summary["total"])
    c2.metric("🟠 Open", summary["open"])
    c3.metric("🔴 Critical", summary["critical"])
    c4.metric("🔥 High", summary["high"])

    st.divider()

    st.subheader("Incident Summary")

    c1, c2, c3 = st.columns(3)

    c1.metric("🚨 Accident", summary["accident"])
    c1.metric("🕳️ Pothole", summary["pothole"])

    c2.metric("💡 Streetlight", summary["streetlight"])
    c2.metric("🚗 Traffic", summary["traffic"])

    c3.metric("👥 Crowd", summary["crowd"])
    c3.metric("🌫 AQI", summary["aqi"])

    st.divider()

    st.subheader("📋 All Incidents")

    st.dataframe(
        df,
        use_container_width=True
    )

    st.divider()

    st.subheader("📈 Incident Count")

    incident_counts = (
        df["Incident_Type"]
        .value_counts()
    )

    st.bar_chart(incident_counts)

    st.subheader("🔥 Severity Distribution")

    severity_counts = (
        df["Severity"]
        .value_counts()
    )

    st.bar_chart(severity_counts)