import streamlit as st
from streamlit_folium import st_folium

from services.map_service import create_city_map


def show():

    st.title("🗺 Smart City Incident Map")

    st.info(
        "Every saved incident is automatically displayed on the map."
    )

    st.subheader("📍 Map Legend")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("🔴 Accident")
        st.markdown("🟠 Pothole")

    with col2:
        st.markdown("🔵 Streetlight")
        st.markdown("🟣 Traffic")

    with col3:
        st.markdown("🟢 AQI")
        st.markdown("🟢 Crowd")

    city_map = create_city_map()

    st_folium(
        city_map,
        width=1200,
        height=600
    )