import streamlit as st
import cv2
import numpy as np

from services.detection_service import detect_accident
from components.incident_form import show_incident_form


def show():

    st.title("🚨 Accident Detection")

    uploaded_file = st.file_uploader(
        "Upload Image",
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

    results = detect_accident(image)

    result = results[0]

    annotated_image = result.plot()

    accident_count = 0

    for box in result.boxes:
        cls = int(box.cls[0])
        label = result.names[cls].lower()

        if label == "accident":
            accident_count += 1

    st.image(
    annotated_image,
    channels="BGR",
    caption="Detection Result",
    use_container_width=True
    )

    st.metric(
    "🚨 Accidents Detected",
    accident_count
    )

    #st.write("DEBUG accident_count =", accident_count)

    if accident_count > 0:
        show_incident_form(
            "Accident",
            accident_count
    )