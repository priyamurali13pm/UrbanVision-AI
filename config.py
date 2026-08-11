from pathlib import Path
import os
from dotenv import load_dotenv

#load_dotenv()
BASE_DIR = Path(__file__).resolve().parent
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_DIR = BASE_DIR / "models"
YOLO_MODEL_DIR = MODEL_DIR / "yolo"
FORECAST_MODEL_DIR = MODEL_DIR / "forecasting"
NLP_MODEL_DIR = MODEL_DIR / "nlp"


ACCIDENT_MODEL = YOLO_MODEL_DIR / "traffic_crowd_accident.pt"
POTHOLE_MODEL = YOLO_MODEL_DIR / "pothole_detection.pt"
STREETLIGHT_MODEL = YOLO_MODEL_DIR / "yolov8n.pt"
CROWD_MODEL = YOLO_MODEL_DIR / "yolov8n.pt"
TRAFFIC_MODEL = YOLO_MODEL_DIR / "yolov8n.pt"
AQI_MODEL = FORECAST_MODEL_DIR / "aqi_local_model.keras"
TFIDF_MODEL = NLP_MODEL_DIR / "tfidf_vectorizer.pkl"
SENTIMENT_MODEL = NLP_MODEL_DIR / "citizen_sentiment_model.pkl"

OUTPUT_DIR = BASE_DIR / "outputs"