import streamlit as st

from services.incident_service import (
    save_incident,
    load_locations
)


def show():

    st.title("📝 Incident Manager")

    st.write(
        "Register detected incidents into the Smart City system."
    )

    incident = st.selectbox(

        "Incident Type",

        [
            "Accident",
            "Pothole",
            "Streetlight",
            "Traffic",
            "Crowd",
            "AQI"
        ]
    )

    locations = load_locations()

    location = st.selectbox(

        "Location",

        locations["Location"]

    )

    severity = st.selectbox(

        "Severity",

        [
            "Low",
            "Medium",
            "High",
            "Critical"
        ]
    )

    count = st.number_input(

        "Detected Count",

        1,

        100,

        1

    )

    description = st.text_area(

        "Description"

    )

    if st.button("💾 Save Incident"):

        save_incident(

            incident,

            location,

            severity,

            count,

            description

        )

        st.success("Incident saved successfully!")