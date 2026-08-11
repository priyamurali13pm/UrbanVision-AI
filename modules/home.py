import streamlit as st

def show():

    st.title("🏙️ UrbanVision AI")

    st.subheader("AI-Powered Smart City Decision Intelligence Platform")

    st.markdown("""
    UrbanVision AI is an intelligent platform that combines
    **Computer Vision, Machine Learning, Forecasting,
    NLP, RAG and Generative AI**
    to monitor and improve urban infrastructure.
    """)

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("🤖 AI Modules", "8")

    with col2:
        st.metric("🗺 Smart Map", "Ready")

    with col3:
        st.metric("📄 AI Reports", "Enabled")

    with col4:
        st.metric("☁ AWS", "Ready")

    st.divider()

    st.subheader("🚀 Platform Modules")

    col1, col2 = st.columns(2)

    with col1:

        st.success("🚨 Accident Detection")

        st.success("🛣️ Pothole Detection")

        st.success("💡 Streetlight Detection")

        st.success("👥 Crowd Detection")

    with col2:

        st.success("🚦 Traffic Forecast")

        st.success("🌫 AQI Forecast")

        st.success("💬 Complaint Analysis")

        st.success("🤖 AI Assistant")

    st.divider()

    st.subheader("🔄 Platform Workflow")

    st.code("""
Images / Sensors
        │
        ▼
Computer Vision
        │
        ▼
Forecast Models
        │
        ▼
Analytics Engine
        │
        ▼
RAG Knowledge Base
        │
        ▼
🤖 UrbanVision AI Assistant
        │
        ▼
Smart Reports & Recommendations
""")