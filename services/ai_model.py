import joblib
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "ml/topic_model.pkl")

model = joblib.load(MODEL_PATH)


def predict_topic(question: str):
    prediction = model.predict([question])
    return prediction[0]