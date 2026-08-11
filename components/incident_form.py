import streamlit as st

from services.incident_service import (
    save_incident,
    load_locations
)

from services.email_service import (
    send_incident_email
)


def severity_from_count(count):

    if count >= 10:
        return "Critical"

    elif count >= 5:
        return "High"

    elif count >= 2:
        return "Medium"

    else:
        return "Low"


def generate_summary(
    incident,
    count,
    location,
    severity
):

    return f"""
Detected {count} {incident.lower()} incident(s) near {location}.

Severity: {severity}

AI Recommendation:
Please inspect this location and take appropriate action.
"""


def show_incident_form(
    incident,
    count
):

    st.divider()

    st.subheader("📝 Save as Incident")

    severity = severity_from_count(count)

    locations = load_locations()

    location = st.selectbox(
        "📍 Location",
        locations["Location"]
    )

    summary = generate_summary(
        incident,
        count,
        location,
        severity
    )

    st.text_area(
        "🤖 AI Summary",
        summary,
        height=140,
        disabled=True
    )

    notes = st.text_area(
        "Additional Notes (Optional)"
    )

    if st.button("💾 Save Incident"):

        incident_data = save_incident(
            incident,
            location,
            severity,
            count,
            summary + "\n\n" + notes
        )

        st.success(
            f"✅ Incident saved successfully! "
            f"ID: {incident_data['Incident_ID']}"
        )

        # Send email for High and Critical incidents
        if severity in ["High", "Critical"]:

            try:

                send_incident_email(
                    incident_type=incident_data[
                        "Incident_Type"
                    ],

                    location=incident_data[
                        "Location"
                    ],

                    severity=incident_data[
                        "Severity"
                    ],

                    count=incident_data[
                        "Count"
                    ],

                    summary=incident_data[
                        "Description"
                    ],

                    incident_id=incident_data[
                        "Incident_ID"
                    ]
                )

                st.success(
                    "📧 Alert email sent successfully!"
                )

            except Exception as e:

                st.warning(
                    "⚠️ Incident was saved, "
                    "but the email notification "
                    "could not be sent."
                )

                st.caption(
                    f"Email error: {e}"
                )