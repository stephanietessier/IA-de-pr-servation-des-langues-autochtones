
"""
Module IA simple pour la préservation linguistique.

Important :
- Les données fournies sont fictives.
- Ce projet ne prétend pas représenter une langue autochtone réelle.
- Pour travailler avec une langue réelle, il faut obtenir le consentement,
  la gouvernance et la participation active de la communauté concernée.
"""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def load_lexicon(path="data/lexique_fictif.csv"):
    return pd.read_csv(path)


def search_word(query, lexicon):
    query = query.lower().strip()
    mask = (
        lexicon["mot"].str.lower().str.contains(query, na=False)
        | lexicon["traduction_fr"].str.lower().str.contains(query, na=False)
        | lexicon["categorie"].str.lower().str.contains(query, na=False)
    )
    return lexicon[mask]


def recommend_words(theme, lexicon, top_n=5):
    texts = (
        lexicon["categorie"].astype(str)
        + " "
        + lexicon["traduction_fr"].astype(str)
        + " "
        + lexicon["note_culturelle"].astype(str)
    )

    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(texts)
    query_vec = vectorizer.transform([theme])
    scores = cosine_similarity(query_vec, matrix).flatten()

    ranked = lexicon.copy()
    ranked["score_pertinence"] = scores
    return ranked.sort_values("score_pertinence", ascending=False).head(top_n)


def build_learning_card(row):
    return {
        "langue": row["langue"],
        "mot": row["mot"],
        "traduction": row["traduction_fr"],
        "exemple": row["phrase_exemple"],
        "note": row["note_culturelle"],
    }
