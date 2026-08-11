import pandas as pd
from pathlib import Path
from datetime import datetime
import uuid


BASE_DIR = Path(__file__).resolve().parent.parent

INCIDENT_FILE = BASE_DIR / "data" / "incidents.csv"
LOCATION_FILE = BASE_DIR / "data" / "locations.csv"


def load_locations():
    return pd.read_csv(LOCATION_FILE)


def load_incidents():
    return pd.read_csv(INCIDENT_FILE)


def save_incident(
    incident_type,
    location,
    severity,
    count,
    description
):

    locations = load_locations()

    row = locations[
        locations["Location"] == location
    ].iloc[0]

    latitude = row["Latitude"]
    longitude = row["Longitude"]

    incident_id = "INC" + str(
        uuid.uuid4()
    )[:8].upper()

    incident = {

        "Incident_ID": incident_id,

        "Date": datetime.now().strftime(
            "%d-%m-%Y"
        ),

        "Time": datetime.now().strftime(
            "%H:%M"
        ),

        "Incident_Type": incident_type,

        "Location": location,

        "Latitude": latitude,

        "Longitude": longitude,

        "Severity": severity,

        "Count": count,

        "Status": "Open",

        "Description": description
    }

    df = load_incidents()

    df.loc[len(df)] = incident

    df.to_csv(
        INCIDENT_FILE,
        index=False
    )

    return incident