import joblib
from ml.rag import retrieve_bible, retrieve_quran
from ml.llm import generate_explanation
import pandas as pd

# load models once
topic_model = joblib.load("ml/models/topic_model.pkl")
source_model = joblib.load("ml/models/source_model.pkl")


def answer_question(question):

    # 1. classify
    topic = topic_model.predict([question])[0]
    source = source_model.predict([question])[0]

    # 2. retrieve
    if source == "bible":
        verses = retrieve_bible(question)
    elif source == "quran":
        verses = retrieve_quran(question)
    else:
        verses = pd.concat([
            retrieve_bible(question),
            retrieve_quran(question)
        ])

    # 3. convert for LLM
    verses_list = verses.to_dict(orient="records")

    # 4. generate explanation
    explanation = generate_explanation(question, verses_list)

    return {
        "question": question,
        "topic": topic,
        "source": source,
        "answer": explanation,
        "verses": verses_list

    }