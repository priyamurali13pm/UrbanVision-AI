import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

INCIDENT_FILE = BASE_DIR / "data" / "incidents.csv"
LOCATION_FILE = BASE_DIR / "data" / "locations.csv"


locations = pd.read_csv(LOCATION_FILE)

location_lookup = locations.set_index("Location").to_dict("index")


demo_incidents = [
    {
        "Incident_ID": "INC0001",
        "Date": "06-08-2026",
        "Time": "20:45",
        "Incident_Type": "Pothole",
        "Location": "Anna Salai",
        "Severity": "High",
        "Count": 8,
        "Status": "Open",
        "Description": "Deep potholes near signal"
    },
    {
        "Incident_ID": "INC0002",
        "Date": "06-08-2026",
        "Time": "20:50",
        "Incident_Type": "Accident",
        "Location": "OMR",
        "Severity": "Critical",
        "Count": 1,
        "Status": "Open",
        "Description": "Two-car collision"
    },
    {
        "Incident_ID": "INC0003",
        "Date": "11-08-2026",
        "Time": "09:15",
        "Incident_Type": "Streetlight",
        "Location": "T Nagar",
        "Severity": "Medium",
        "Count": 3,
        "Status": "Open",
        "Description": "Multiple streetlights require inspection."
    },
    {
        "Incident_ID": "INC0004",
        "Date": "11-08-2026",
        "Time": "09:30",
        "Incident_Type": "Traffic",
        "Location": "Guindy",
        "Severity": "High",
        "Count": 6,
        "Status": "Open",
        "Description": "Heavy traffic congestion detected."
    },
    {
        "Incident_ID": "INC0005",
        "Date": "11-08-2026",
        "Time": "09:45",
        "Incident_Type": "AQI",
        "Location": "Adyar",
        "Severity": "High",
        "Count": 1,
        "Status": "Open",
        "Description": "Poor air quality requires monitoring."
    }
]


rows = []

for incident in demo_incidents:

    location_data = location_lookup[
        incident["Location"]
    ]

    rows.append({
        "Incident_ID": incident["Incident_ID"],
        "Date": incident["Date"],
        "Time": incident["Time"],
        "Incident_Type": incident["Incident_Type"],
        "Location": incident["Location"],
        "Latitude": location_data["Latitude"],
        "Longitude": location_data["Longitude"],
        "Severity": incident["Severity"],
        "Count": incident["Count"],
        "Status": incident["Status"],
        "Description": incident["Description"]
    })


df = pd.DataFrame(rows)

df.to_csv(
    INCIDENT_FILE,
    index=False
)

print("✅ Demo incident data created successfully.")
print()
print(df)