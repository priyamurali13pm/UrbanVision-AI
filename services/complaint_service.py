import joblib

from config import TFIDF_MODEL, SENTIMENT_MODEL

print("Loading TF-IDF...")
vectorizer = joblib.load(TFIDF_MODEL)

print("Loading Sentiment Model...")
model = joblib.load(SENTIMENT_MODEL)

print("Models Loaded Successfully")


# IMPORTANT:
# We will confirm these mappings using the original training data.
CLASS_LABELS = {
    0: "Unknown",
    1: "Unknown",
    2: "Unknown",
    3: "Unknown",
    4: "Unknown",
    5: "Unknown",
    6: "Unknown",
    7: "Unknown"
}


def analyze_complaint(text):

    print("Transforming...")

    X = vectorizer.transform([text])

    print("Predicting...")

    prediction = model.predict(X)

    print("Prediction completed.")

    class_id = int(prediction[0])

    return {
        "class_id": class_id,
        "category": CLASS_LABELS.get(class_id, "Unknown")
    }