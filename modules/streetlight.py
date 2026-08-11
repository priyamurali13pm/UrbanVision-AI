import streamlit as st
import cv2
import numpy as np

from services.detection_service import detect_streetlight


def show():

    st.title("💡 Streetlight Detection")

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

    results = detect_streetlight(image)

    result = results[0]

    annotated_image = result.plot()

    streetlight_count = 0

    for box in result.boxes:

        cls = int(box.cls[0])

        label = result.names[cls].lower()

        if label == "traffic light":
            streetlight_count += 1

    st.image(
        annotated_image,
        channels="BGR",
        caption="Detection Result",
        use_container_width=True
    )

    st.metric(
        "💡 Streetlights Detected",
        streetlight_count
    )

    st.success("Detection completed successfully!")