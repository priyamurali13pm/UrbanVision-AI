import pandas as pd
import folium

from pathlib import Path
from folium.plugins import MarkerCluster


BASE_DIR = Path(__file__).resolve().parent.parent

INCIDENT_FILE = BASE_DIR / "data" / "incidents.csv"


def create_city_map():

    city_map = folium.Map(
        location=[13.0827, 80.2707],
        zoom_start=11
    )

    df = pd.read_csv(INCIDENT_FILE)

    colors = {
        "Accident": "red",
        "Pothole": "orange",
        "Streetlight": "blue",
        "Traffic": "purple",
        "Crowd": "green",
        "AQI": "darkgreen"
    }

    marker_cluster = MarkerCluster().add_to(city_map)

    for _, row in df.iterrows():

        popup = f"""
        <b>{row['Incident_Type']}</b><br>
        📍 {row['Location']}<br>
        🔥 Severity: {row['Severity']}<br>
        📊 Count: {row['Count']}<br>
        📌 Status: {row['Status']}
        """

        folium.Marker(
            location=[
                row["Latitude"],
                row["Longitude"]
            ],
            popup=popup,
            tooltip=row["Incident_Type"],
            icon=folium.Icon(
                color=colors.get(
                    row["Incident_Type"],
                    "gray"
                )
            )
        ).add_to(marker_cluster)

    return city_map