# UrbanVision AI

### AI-Powered Smart City Decision Intelligence Platform

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://urbanvision-ai-zjbxth6lbbpfxusm4xreej.streamlit.app/)

**Live Demo:** https://urbanvision-ai-zjbxth6lbbpfxusm4xreej.streamlit.app/

> If the app has been idle, it may show a "sleeping" screen. Click the button to wake it up and wait about a minute.

UrbanVision AI is an intelligent Smart City analytics platform that combines Computer Vision, Machine Learning, Forecasting, NLP, RAG, and Generative AI to help monitor urban conditions, manage incidents, analyze city data, and support faster decision-making.

The platform connects AI-based detection with incident management, geographic visualization, analytics, AI-generated reports, and automated email alerts in a single Streamlit application.

---

## 🎯 Problem Statement

Urban environments continuously generate information related to road conditions, accidents, traffic, public infrastructure, air quality, and crowd conditions.

Traditional monitoring approaches often require city authorities to manually inspect different sources of information. This can make it difficult to identify incidents quickly, prioritize critical issues, and convert detected problems into actionable responses.

UrbanVision AI addresses this challenge by bringing multiple AI-driven capabilities into a single platform.

The system can detect selected urban incidents from images, record important events as structured incidents, visualize them geographically, summarize the current situation through dashboards and reports, and trigger email alerts for high-severity incidents.

---

## 💡 Motivation

The motivation behind UrbanVision AI is to connect the complete journey from detection to decision-making.

Instead of treating AI detection as the final output, the platform follows an operational workflow:

**Detect → Record → Visualize → Analyze → Alert**

This approach demonstrates how AI models can be integrated into a practical application that supports monitoring and response rather than existing as isolated machine learning experiments.

---

## 🚀 Key Features

### 🤖 1. AI-Based Incident Detection

UrbanVision AI uses computer vision models to analyze uploaded images and identify selected urban conditions.

- 🚨 Accident Detection
- 🕳️ Pothole & Road Damage Detection
- 💡 Streetlight Detection
- 🚗 Traffic Detection
- 👥 Crowd Detection

Detected objects are counted and visualized directly in the Streamlit interface.

### 📝 2. Incident Management

Detected events can be registered as structured incidents containing:

- Incident ID
- Date and time
- Incident type
- Location
- Latitude and longitude
- Severity
- Detection count
- Status
- AI-generated description

Incidents are persisted in a central CSV-based incident repository.

### 🗺️ 3. Smart City Incident Map

The platform visualizes saved incidents geographically using an interactive Folium map.

The map provides:

- Incident-specific markers
- Location information
- Severity
- Detection count
- Incident status
- Marker clustering for incidents at nearby locations

Different incident types use different marker colors to make the map easier to interpret.

### 📊 4. Smart City Dashboard

The dashboard provides a high-level view of the current incident data, including:

- Total incidents
- Open incidents
- Severity distribution
- Incident-type breakdown
- Recent incident activity

### 🌫️ 5. AQI Forecasting

UrbanVision AI includes air-quality forecasting models to estimate future AQI conditions and support environmental monitoring.

### 🤖 6. RAG-Based AI Assistant

The platform includes an AI assistant that uses a knowledge base with Retrieval-Augmented Generation (RAG) to answer questions about the Smart City platform.

### 📄 7. AI Report Generation

The platform generates structured incident reports from the saved incident repository.

Reports include:

- Incident summary
- Severity overview
- Incident-type breakdown
- AI recommendations
- Recent incidents

Reports can also be downloaded as text files.

### 📧 8. Automated Incident Alerts

High and Critical severity incidents can trigger automated email notifications.

The alert includes:

- Incident ID
- Incident type
- Location
- Severity
- Detection count
- AI summary
- Recommended action

> **Note:** Email alerts are turned off in the public live demo, because they need private email credentials. They work when you run the app on your own computer with your own credentials (see [Installation & Setup](#️-installation--setup)).

---

## 🏗️ System Architecture

UrbanVision AI follows a modular architecture in which AI models, application services, incident storage, and user-facing modules work together as a single Streamlit application.

### High-Level Architecture

```text
                    User Input
                        │
             ┌──────────┴──────────┐
             │                     │
        Uploaded Images       Prediction Data
             │                     │
             ▼                     ▼
      Computer Vision        Forecasting
        AI Models              Models
             │                     │
             └──────────┬──────────┘
                        │
                        ▼
               Incident Management
                        │
                        ▼
                 incidents.csv
                        │
          ┌─────────────┼─────────────┐
          │             │             │
          ▼             ▼             ▼
      Smart Map     Dashboard      AI Report
          │             │             │
          └─────────────┼─────────────┘
                        │
                        ▼
                 AI Recommendations
                        │
                        ▼
                 Email Notifications
```

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| **Python** | Core programming language and application logic |
| **Streamlit** | Interactive web application and dashboard |
| **YOLOv8** | Computer vision-based incident detection |
| **OpenCV** | Image processing and computer vision operations |
| **Scikit-learn** | Machine learning and classification components |
| **TensorFlow / Keras** | Deep learning and AQI forecasting models |
| **Pandas** | Incident and tabular data processing |
| **NumPy** | Numerical and image-data processing |
| **Folium** | Interactive geographic incident visualization |
| **Streamlit-Folium** | Embedding the interactive map into Streamlit |
| **Gemini / LLM** | Generative AI assistant and recommendations |
| **RAG** | Knowledge-grounded AI responses |
| **Joblib** | Saving and loading trained ML artifacts |
| **SMTP / Gmail** | Automated High/Critical incident notifications |
| **Git / GitHub** | Version control and project collaboration |

### Why These Technologies?

**Python** was used as the primary language because it provides a strong ecosystem for machine learning, computer vision, data processing, and AI application development.

**YOLOv8 and OpenCV** handle the computer vision pipeline, including image processing and object detection.

**Scikit-learn and TensorFlow/Keras** support the machine learning and forecasting components.

**Streamlit** provides the application interface and allows the different AI modules to be integrated into a single interactive platform.

**Folium** provides geographic visualization of saved incidents, while **Streamlit-Folium** connects the map with the Streamlit interface.

**Gemini/LLM and RAG** provide the conversational AI layer, allowing the platform to answer questions using the project's knowledge base.

**Git and GitHub** are used for source-code version control and project management.

---

## 📁 Project Structure

```text
UrbanVision-AI/
│
├── app.py
├── config.py
├── requirements.txt
├── packages.txt
├── README.md
│
├── components/
│   ├── incident_form.py
│   └── sidebar.py
│
├── data/
│   ├── incidents.csv
│   └── locations.csv
│
├── knowledge/
│   └── city_knowledge.txt
│
├── models/
│   ├── forecasting/
│   │   ├── aqi_local_model.keras
│   │   └── aqi_lstm_model.h5
│   │
│   ├── nlp/
│   │   ├── citizen_sentiment_model.pkl
│   │   └── tfidf_vectorizer.pkl
│   │
│   └── yolo/
│       ├── pothole_detection.pt
│       ├── traffic_crowd_accident.pt
│       └── yolov8n.pt
│
├── modules/
│   ├── accident.py
│   ├── aqi.py
│   ├── assistant.py
│   ├── crowd.py
│   ├── dashboard.py
│   ├── home.py
│   ├── incident_manager.py
│   ├── overview.py
│   ├── pothole.py
│   ├── report.py
│   ├── smart_map.py
│   ├── streetlight.py
│   └── traffic.py
│
├── scripts/
│   └── clean_demo_data.py
│
└── services/
    ├── complaint_service.py
    ├── dashboard_service.py
    ├── detection_service.py
    ├── email_service.py
    ├── forecasting_service.py
    ├── incident_service.py
    ├── map_service.py
    ├── rag_service.py
    └── report_service.py
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/priyamurali13pm/UrbanVision-AI.git
cd UrbanVision-AI
```

### 2. Create and activate a virtual environment

For Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

For macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure secrets

Create a file named `.env` in the project folder and add your own values:

```text
GEMINI_API_KEY=your_gemini_api_key
URBANVISION_EMAIL=your_email@gmail.com
URBANVISION_EMAIL_PASSWORD=your_gmail_app_password
URBANVISION_ALERT_EMAIL=receiver_email@gmail.com
```

The Gemini key powers the AI assistant. The email settings are only needed for incident email alerts.

### 5. Run the application

```bash
streamlit run app.py
```

The app opens in your browser at `http://localhost:8501`.

---

## ▶️ How to Use

1. **Open the app** using the live demo link above, or run it locally with `streamlit run app.py`.
2. **Start on the Home page** for an overview, then use the sidebar to move between modules.
3. **Detect an incident:** open a detection module (Accident, Pothole, Streetlight, Traffic or Crowd), upload an image, and review the detected objects and counts.
4. **Save it as an incident:** fill in the location and severity, and register the detection as a structured incident.
5. **See the big picture:** open the **Smart Map** to view saved incidents on the map, and the **Dashboard** for totals, severity and incident-type breakdown.
6. **Generate a report:** open **AI Report** to get a structured summary with recommendations, and download it as a text file.
7. **Ask the assistant:** open the **AI Assistant** and ask questions about the platform.
8. **Check air quality:** open **AQI** to see air-quality forecasting.

---

## 🔐 Security

UrbanVision AI keeps sensitive credentials outside the source code.

Credentials are stored in a local `.env` file and loaded using environment variables. On the hosted app, they are stored in the platform's secrets settings instead.

The repository excludes sensitive and temporary files through `.gitignore`:

```text
.env
.venv/
__pycache__/
*.pyc
```

---

## ⚠️ Current Limitations

- The current incident repository uses CSV-based storage, which is suitable for a prototype but can be replaced with a production database for larger-scale deployments.
- The current application processes uploaded images rather than continuous real-time camera feeds.
- The AQI forecasting models are based on available historical data and should be retrained with continuously updated city-level data for production use.
- The current complaint sentiment model is retained as an existing NLP component but is not treated as a production Smart City citizen complaint model.
- The public live demo runs on a free hosting tier, so it can be slow to start, and email alerts are turned off in it.
- Production-grade cloud deployment (for example on AWS) is a planned future enhancement.

---

## 🔮 Future Enhancements

The following improvements can extend UrbanVision AI toward a more production-ready Smart City platform:

- ☁️ Deploy the application on AWS for cloud-based access and scaling.
- 🗄️ Replace CSV-based incident storage with a production database.
- 📹 Support real-time CCTV and camera-stream analysis.
- 📍 Add richer geospatial analytics and incident heatmaps.
- 🔐 Add user authentication and role-based access control.
- 🤖 Improve the AI assistant with a larger and more domain-specific Smart City knowledge base.
- 💬 Develop a dedicated Smart City citizen-complaint dataset and classification model.
- 📊 Add historical trend analysis and predictive incident analytics.
- 🔔 Expand notification channels beyond email.
- ⚡ Improve model optimization for faster inference and deployment.

---

## 📸 Screenshots

### 🏠 Home

The Home page provides an executive overview of the UrbanVision AI platform and its major capabilities.

![UrbanVision AI Home page](screenshots/home.png.png)

### 📊 Dashboard

The Dashboard provides a consolidated view of incident statistics, severity levels, and recent incident activity.

![UrbanVision AI Dashboard](screenshots/dashboard.png.png)

### 🗺️ Smart City Incident Map

The interactive map displays saved incidents geographically with incident-specific markers and marker clustering.

![UrbanVision AI Incident Map](screenshots/map.png.png)

### 🚨 AI Detection: Accident

The detection modules allow users to upload images and review AI-generated detection results.

![UrbanVision AI Accident Detection](screenshots/accident.png.png)

### 🚗 AI Detection: Traffic

![UrbanVision AI Traffic Detection](screenshots/traffic.png.png)

### 📄 AI Report

The AI Report module generates a structured summary of incidents, severity information, recent activity, and recommendations.

![UrbanVision AI Report](screenshots/report.png.png)

---

## 👩‍💻 Author

**Priyadarshini**

Data Science & AI/ML Enthusiast

- 🔗 LinkedIn: [linkedin.com/in/priyadarshini-b-9828a3339](https://www.linkedin.com/in/priyadarshini-b-9828a3339)
- 💻 GitHub: [github.com/priyamurali13pm](https://github.com/priyamurali13pm)
