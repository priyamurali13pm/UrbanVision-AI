import streamlit as st
import cv2
import numpy as np

from services.detection_service import detect_crowd


def show():

    st.title("👥 Crowd Detection")

    uploaded_file = st.file_uploader(
        "Upload Crowd Image",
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

    results = detect_crowd(image)

    result = results[0]

    annotated = result.plot()

    people_count = 0

    for box in result.boxes:

        cls = int(box.cls[0])

        label = result.names[cls].lower()

        if label == "person":
            people_count += 1

    if people_count > 30:
        crowd = "High"

    elif people_count > 10:
        crowd = "Medium"

    else:
        crowd = "Low"

    st.image(
        annotated,
        channels="BGR",
        caption="Crowd Detection",
        use_container_width=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("👥 People", people_count)

    with col2:
        st.metric("📊 Crowd Level", crowd)

    st.success("Crowd detection completed successfully!")