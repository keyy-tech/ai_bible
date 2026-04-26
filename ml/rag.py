import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

scripture_df = pd.read_csv("ai_data training/scripture_dataset.csv")

bible_df = scripture_df[scripture_df["source"] == "bible"]
quran_df = scripture_df[scripture_df["source"] == "quran"]

bible_vectorizer = TfidfVectorizer()
bible_matrix = bible_vectorizer.fit_transform(bible_df["text"])

quran_vectorizer = TfidfVectorizer()
quran_matrix = quran_vectorizer.fit_transform(quran_df["text"])


def retrieve_bible(query, top_k=5):
    vec = bible_vectorizer.transform([query])
    scores = cosine_similarity(vec, bible_matrix)[0]

    idx = scores.argsort()[-top_k:][::-1]
    return bible_df.iloc[idx]


def retrieve_quran(query, top_k=5):
    vec = quran_vectorizer.transform([query])
    scores = cosine_similarity(vec, quran_matrix)[0]

    idx = scores.argsort()[-top_k:][::-1]
    return quran_df.iloc[idx]