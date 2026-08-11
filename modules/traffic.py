import streamlit as st
import cv2
import numpy as np

from services.detection_service import detect_traffic


def show():

    st.title("🚦 Traffic Monitoring")

    uploaded_file = st.file_uploader(
        "Upload Traffic Image",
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

    results = detect_traffic(image)

    result = results[0]

    annotated = result.plot()

    people_count = 0
    vehicle_count = 0

    vehicle_classes = [
        "car",
        "bus",
        "truck",
        "motorcycle",
        "auto_rickshaw"
    ]

    for box in result.boxes:

        cls = int(box.cls[0])

        label = result.names[cls].lower()

        if label == "person":
            people_count += 1

        if label in vehicle_classes:
            vehicle_count += 1

    if vehicle_count > 20:
        traffic = "High"

    elif vehicle_count > 10:
        traffic = "Medium"

    else:
        traffic = "Low"

    st.image(
        annotated,
        channels="BGR",
        caption="Traffic Monitoring",
        use_container_width=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("🚗 Vehicles", vehicle_count)

    with col2:
        st.metric("👥 People", people_count)

    st.metric("🚦 Traffic Level", traffic)

    st.success("Traffic monitoring completed successfully!")