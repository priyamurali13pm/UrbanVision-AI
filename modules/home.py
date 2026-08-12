import streamlit as st


def show():

    st.title("🏙️ UrbanVision AI")

    st.subheader(
        "AI-Powered Smart City Decision Intelligence Platform"
    )

    st.write(
        """
        UrbanVision AI is an intelligent platform that combines
        Computer Vision, Machine Learning, Forecasting, NLP,
        Retrieval-Augmented Generation (RAG), and Generative AI
        to help monitor urban infrastructure and support
        faster, data-driven decisions.
        """
    )

    st.divider()

    # Platform status
    st.subheader("📊 Platform Status")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "🤖 Core Modules",
            "8"
        )

    with col2:
        st.metric(
            "🗺️ Smart Map",
            "Active"
        )

    with col3:
        st.metric(
            "📄 AI Reports",
            "Active"
        )

    with col4:
        st.metric(
            "📧 Critical Alerts",
            "Active"
        )

    st.divider()

    # What the platform does
    st.subheader("🚀 What UrbanVision AI Can Do")

    col1, col2 = st.columns(2)

    with col1:

        st.info(
            "🚨 **Accident Detection**\n\n"
            "Detect road accident incidents from uploaded images."
        )

        st.info(
            "🛣️ **Pothole Detection**\n\n"
            "Identify potholes and road infrastructure damage."
        )

        st.info(
            "💡 **Streetlight Detection**\n\n"
            "Detect streetlight infrastructure issues."
        )

        st.info(
            "👥 **Crowd Detection**\n\n"
            "Estimate crowd conditions from visual data."
        )

    with col2:

        st.info(
            "🚦 **Traffic Intelligence**\n\n"
            "Analyze and forecast traffic conditions."
        )

        st.info(
            "🌫️ **AQI Forecasting**\n\n"
            "Use forecasting models to estimate air quality."
        )

        st.info(
            "📄 **AI Decision Reports**\n\n"
            "Generate incident summaries and recommendations."
        )

        st.info(
            "🤖 **AI Assistant**\n\n"
            "Ask questions using the UrbanVision knowledge base."
        )

    st.divider()

    # End-to-end workflow
    st.subheader("🔄 From Detection to Decision")

    st.markdown(
        """
        **1️⃣ Detect** → AI models identify incidents and conditions

        **2️⃣ Record** → Important events are stored in the
        incident repository

        **3️⃣ Visualize** → Incidents appear on the dashboard
        and Smart City map

        **4️⃣ Analyze** → Reports and AI recommendations
        summarize the situation

        **5️⃣ Alert** → High and Critical incidents can trigger
        email notifications
        """
    )

    st.divider()

    st.success(
        "🏙️ UrbanVision AI connects detection, monitoring, "
        "analysis, reporting, and alerting into one platform."
    )