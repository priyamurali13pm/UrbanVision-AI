import streamlit as st

def show_sidebar():
    st.sidebar.title("🏙️ UrbanVision AI")
    st.sidebar.markdown("---")

    menu = st.sidebar.radio(
        "Navigation",
        [
            "🏠 Home",
            "📋 Project Overview",
            "🚨 Accident Detection",
            "🛣️ Pothole Detection",
            "💡 Streetlight Detection",
            "👥 Crowd Detection",
            "🚦 Traffic Monitoring",
            "📈 Forecasting",
            "🌫 AQI Forecast",
            "🧠 Intelligence",
            "🤖 AI Assistant",
            "📄 AI Report",
            "🗺️ Visualization",
            "🗺️ Smart Map",
            "⚙️ Administration",
            "📝 Incident Manager",
            "📊 Dashboard"
        ]
    )

    st.sidebar.markdown("---")
    st.sidebar.caption("Version 2.0")

    # Route names
    if menu == "🏠 Home":
        return "Home"

    elif menu == "📋 Project Overview":
        return "Project Overview"

    elif menu == "🚨 Accident Detection":
        return "Accident Detection"

    elif menu == "🛣️ Pothole Detection":
        return "Pothole Detection"

    elif menu == "💡 Streetlight Detection":
        return "Streetlight Detection"

    elif menu == "👥 Crowd Detection":
        return "Crowd Detection"

    elif menu == "🚦 Traffic Monitoring":
        return "Traffic Monitoring"
    
    elif menu == "📈 Forecasting":
        return "Forecasting"

    elif menu == "🌫 AQI Forecast":
        return "AQI Forecast"

    elif menu == "🧠 Intelligence":
        return "Intelligence"

    elif menu == "🤖 AI Assistant":
        return "AI Assistant"

    elif menu == "🗺️ Visualization":
        return "Visualization"

    elif menu == "⚙️ Administration":
        return "Administration"

    elif menu == "📄 AI Report":
        return "AI Report"

    elif menu == "🗺️ Smart Map":
        return "Smart Map"

    elif menu == "📝 Incident Manager":
        return "Incident Manager"

    elif menu == "📊 Dashboard":
       return "Dashboard"