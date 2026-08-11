import streamlit as st
import cv2
import numpy as np
from components.incident_form import show_incident_form
from services.detection_service import detect_pothole


def show():

    st.title("🛣️ Pothole & Crack Detection")

    uploaded_file = st.file_uploader(
        "Upload Road Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is None:
        return

    file_bytes = np.asarray(
        bytearray(uploaded_file.read()),
        dtype=np.uint8
    )

    image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

    st.image(
        cv2.cvtColor(image, cv2.COLOR_BGR2RGB),
        caption="Uploaded Image",
        use_container_width=True
    )

    results = detect_pothole(image)

    result = results[0]

    annotated_image = result.plot()

    pothole_count = 0
    crack_count = 0

    for box in result.boxes:

        cls = int(box.cls[0])

        label = result.names[cls].lower()

        if label in ["pothole", "potholes"]:
            pothole_count += 1

        if label in ["crack", "cracks"]:
            crack_count += 1

    st.image(
        annotated_image,
        channels="BGR",
        caption="Detection Result",
        use_container_width=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("🕳️ Potholes", pothole_count)

    with col2:
        st.metric("🪨 Cracks", crack_count)

    # Show Incident Manager only if potholes are detected
    if pothole_count > 0:

        show_incident_form(
        incident="Pothole",
        count=pothole_count
    )

    st.success("Detection completed successfully!")