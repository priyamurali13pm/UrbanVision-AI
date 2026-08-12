import streamlit as st


def show():

    st.title("📋 Project Overview")

    st.markdown(
        """
        ## 🏙️ UrbanVision AI

        ### AI-Powered Smart City Decision Intelligence Platform

        UrbanVision AI is an integrated platform designed to combine
        computer vision, machine learning, forecasting, NLP,
        Retrieval-Augmented Generation (RAG), and Generative AI
        to support urban monitoring and decision-making.
        """
    )

    st.divider()

    # --------------------------------------------------
    # Problem Statement
    # --------------------------------------------------

    st.subheader("🎯 Problem Statement")

    st.write(
        """
        Smart city environments generate information from multiple
        sources such as images, environmental measurements and
        incident records. Manually monitoring these conditions can
        make it difficult to identify problems quickly and convert
        detected events into actionable decisions.

        UrbanVision AI addresses this by connecting AI-based
        detection, incident management, visualization, reporting
        and automated alerts within a single application.
        """
    )

    st.divider()

    # --------------------------------------------------
    # Project Objectives
    # --------------------------------------------------

    st.subheader("🎯 Project Objectives")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 👁️ AI Monitoring")

        st.success("🚨 Detect Road Accidents")

        st.success("🛣️ Detect Potholes and Road Damage")

        st.success("💡 Detect Streetlight Issues")

        st.success("👥 Monitor Crowd Conditions")

    with col2:

        st.markdown("### 📊 Intelligence & Response")

        st.success("🚦 Analyze Traffic Conditions")

        st.success("🌫️ Forecast Air Quality")

        st.success("🗺️ Visualize Incidents Geographically")

        st.success("📧 Send High/Critical Incident Alerts")

    st.divider()

    # --------------------------------------------------
    # Technology Stack
    # --------------------------------------------------

    st.subheader("🧠 Technology Stack")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("### 👁️ Computer Vision")

        st.write(
            """
            • YOLOv8  
            • OpenCV  
            • Image Processing
            """
        )

    with col2:

        st.markdown("### 📊 Machine Learning")

        st.write(
            """
            • Scikit-learn  
            • TensorFlow / Keras  
            • Forecasting Models  
            """
        )

    with col3:

        st.markdown("### 🤖 Generative AI")

        st.write(
            """
            • Gemini  
            • RAG  
            • Knowledge Base  
            • AI Assistant
            """
        )

    st.divider()

    # --------------------------------------------------
    # Application Architecture
    # --------------------------------------------------

    st.subheader("🏗️ Application Architecture")

    st.code(
        """
User / Image / Data
        │
        ▼
┌───────────────────────┐
│   Streamlit Interface │
└───────────┬───────────┘
            │
            ▼
┌───────────────────────┐
│     AI Services       │
│                       │
│ • YOLO Detection      │
│ • Forecasting         │
│ • NLP / ML            │
│ • Gemini + RAG        │
└───────────┬───────────┘
            │
            ▼
┌───────────────────────┐
│ Incident Management   │
│       incidents.csv   │
└───────────┬───────────┘
            │
      ┌─────┼─────┬──────────┐
      ▼     ▼     ▼          ▼
    Map  Dashboard Report   Email
                              │
                              ▼
                         City Alert
        """,
        language="text"
    )

    st.divider()

    # --------------------------------------------------
    # End-to-End Workflow
    # --------------------------------------------------

    st.subheader("🔄 End-to-End Workflow")

    st.markdown(
        """
        **1️⃣ Detect**

        AI models analyze uploaded images or prediction data.

        **2️⃣ Record**

        Important detected events can be registered as incidents
        with location, severity, count and status.

        **3️⃣ Store**

        Incident information is persisted in the central
        incident repository.

        **4️⃣ Visualize**

        The same incident data powers the Dashboard and
        Smart City Map.

        **5️⃣ Analyze**

        UrbanVision AI generates summaries, reports and
        recommendations.

        **6️⃣ Alert**

        High and Critical incidents can trigger automated
        email notifications.
        """
    )

    st.divider()

    # --------------------------------------------------
    # Current Project Scope
    # --------------------------------------------------

    st.subheader("📌 Current Project Scope")

    st.info(
        """
        UrbanVision AI currently demonstrates an integrated
        smart-city monitoring workflow covering computer vision
        detection, incident management, geographic visualization,
        dashboard analytics, AI-assisted reporting and automated
        incident alerts.
        """
    )