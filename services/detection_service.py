from ultralytics import YOLO
from config import ( 
    ACCIDENT_MODEL, 
    POTHOLE_MODEL, 
    STREETLIGHT_MODEL,
    CROWD_MODEL,
    TRAFFIC_MODEL
)

# Load models only once
accident_model = YOLO(str(ACCIDENT_MODEL))
pothole_model = YOLO(str(POTHOLE_MODEL))
streetlight_model = YOLO(str(STREETLIGHT_MODEL))
crowd_model = YOLO(str(CROWD_MODEL))
traffic_model = YOLO(str(TRAFFIC_MODEL))

def detect_accident(image, confidence=0.25):
    return accident_model.predict(image, conf=confidence)


def detect_pothole(image, confidence=0.25):
    return pothole_model.predict(image, conf=confidence)

def detect_streetlight(image, confidence=0.25):
    return streetlight_model.predict(image, conf=confidence)

def detect_crowd(image, confidence=0.25):
    return crowd_model.predict(image, conf=confidence)

def detect_traffic(image, confidence=0.25):
    return traffic_model.predict(image, conf=confidence)