import streamlit as st
from components.sidebar import show_sidebar
from modules import home, overview
from modules import accident
from modules import pothole
from modules import streetlight
from modules import crowd
from modules import traffic
from modules import aqi
from modules import assistant
from modules import report
from modules import smart_map
from modules import incident_manager
from modules import dashboard



# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="UrbanVision AI",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Sidebar Navigation
# -----------------------------
selected_page = show_sidebar()

# -----------------------------
# Route Pages
# -----------------------------
if selected_page == "Home":
    home.show()

elif selected_page == "Project Overview":
    overview.show()    

elif selected_page == "Accident Detection":
    accident.show()

elif selected_page == "Pothole Detection":
    pothole.show()    

elif selected_page == "Streetlight Detection":
    streetlight.show()    

elif selected_page == "Crowd Detection":
    crowd.show()

elif selected_page == "Traffic Monitoring":
    traffic.show()    

elif selected_page == "AQI Forecast":
    aqi.show()    

elif selected_page == "AI Assistant":
    assistant.show()    

elif selected_page == "AI Report":
    report.show()

elif selected_page == "Smart Map":
    smart_map.show()    

elif selected_page == "Incident Manager":
    incident_manager.show()

elif selected_page == "Dashboard":
    dashboard.show()    