import pickle
import numpy as np

from tensorflow.keras.models import load_model

model = load_model("model/ann_model.h5")

with open("model/scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

def predict_grade(features):

    features = np.array(features).reshape(1, -1)

    features = scaler.transform(features)

    prediction = model.predict(features)

    predicted_class = prediction.argmax()

    confidence = prediction.max()

    return predicted_class, confidence