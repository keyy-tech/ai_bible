import joblib
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Model paths
TOPIC_MODEL_PATH = os.path.join(BASE_DIR, "ml/models/topic_model.pkl")
SOURCE_MODEL_PATH = os.path.join(BASE_DIR, "ml/models/source_model.pkl")

# Load models
topic_model = joblib.load(TOPIC_MODEL_PATH)
source_model = joblib.load(SOURCE_MODEL_PATH)


def predict_topic(question: str):
    """
    Predict only topic
    Example: baptism, prayer, forgiveness
    """
    if not question:
        return None

    prediction = topic_model.predict([question])
    return prediction[0]


def predict_source(question: str):
    """
    Predict only source
    Example: bible or quran
    """
    if not question:
        return None

    prediction = source_model.predict([question])
    return prediction[0]


def predict_all(question: str):
    """
    Predict topic + source together
    Returns:
    {
        "topic": "...",
        "source": "..."
    }
    """
    if not question:
        return {
            "topic": None,
            "source": None
        }

    topic = topic_model.predict([question])[0]
    source = source_model.predict([question])[0]

    return {
        "topic": topic,
        "source": source
    }