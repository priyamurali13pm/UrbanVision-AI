import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INCIDENT_FILE = BASE_DIR / "data" / "incidents.csv"


def get_dashboard_data():

    df = pd.read_csv(INCIDENT_FILE)

    summary = {
        "total": len(df),
        "open": len(df[df["Status"] == "Open"]),
        "critical": len(df[df["Severity"] == "Critical"]),
        "high": len(df[df["Severity"] == "High"]),
        "accident": len(df[df["Incident_Type"] == "Accident"]),
        "pothole": len(df[df["Incident_Type"] == "Pothole"]),
        "streetlight": len(df[df["Incident_Type"] == "Streetlight"]),
        "traffic": len(df[df["Incident_Type"] == "Traffic"]),
        "crowd": len(df[df["Incident_Type"] == "Crowd"]),
        "aqi": len(df[df["Incident_Type"] == "AQI"])
    }

    return df, summary