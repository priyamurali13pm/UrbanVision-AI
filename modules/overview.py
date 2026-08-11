import streamlit as st


def show():

    st.title("📋 Project Overview")

    st.markdown("""
# 🏙️ UrbanVision AI

### AI-Powered Smart City Decision Intelligence Platform

UrbanVision AI is an intelligent platform that integrates
Computer Vision, Machine Learning, Forecasting,
Natural Language Processing, Retrieval-Augmented Generation (RAG),
and Generative AI to help city authorities monitor,
analyze and improve urban infrastructure.
""")

    st.divider()

    st.subheader("🎯 Project Objectives")

    col1, col2 = st.columns(2)

    with col1:

        st.success("🚨 Detect Road Accidents")

        st.success("🛣 Detect Potholes")

        st.success("💡 Detect Streetlight Faults")

        st.success("👥 Crowd Monitoring")

    with col2:

        st.success("🚦 Traffic Forecasting")

        st.success("🌫 AQI Forecasting")

        st.success("💬 Complaint Intelligence")

        st.success("🤖 AI Decision Assistant")

    st.divider()

    st.subheader("🧠 AI Technologies")

    st.write("""
- YOLOv8
- TensorFlow
- Scikit-Learn
- Streamlit
- OpenCV
- Plotly
- RAG
- Gemini / LLM
- AWS
""")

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
Analytics
        │
        ▼
RAG Knowledge Base
        │
        ▼
UrbanVision AI Assistant
        │
        ▼
Reports & Recommendations
""")