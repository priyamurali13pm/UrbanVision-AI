import numpy as np
from tensorflow.keras.models import load_model
from sklearn.preprocessing import MinMaxScaler
import matplotlib.pyplot as plt

from config import AQI_MODEL

model = load_model(str(AQI_MODEL), compile=False)


def predict_aqi(values):

    data = np.array(values).reshape(-1, 1)

    scaler = MinMaxScaler()

    scaled = scaler.fit_transform(data)

    X = scaled.reshape(1, 10, 1)

    prediction_scaled = model.predict(X, verbose=0)

    prediction = scaler.inverse_transform(prediction_scaled)

    return float(prediction[0][0])