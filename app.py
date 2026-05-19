
import streamlit as st
import pandas as pd
from src.language_ai import load_lexicon, search_word, recommend_words, build_learning_card

st.set_page_config(
    page_title="IA de préservation des langues autochtones",
    page_icon="🌿",
    layout="wide"
)

st.title("🌿 IA de préservation des langues autochtones")
st.caption("Prototype éducatif avec données fictives, conçu pour respecter la souveraineté culturelle et les données communautaires.")

st.warning(
    "Les données de démonstration sont fictives. "
    "Pour une langue réelle, ce type de projet doit être construit avec consentement, gouvernance communautaire, "
    "contrôle des données et rémunération équitable des détenteurs du savoir."
)

lexicon = load_lexicon()

tab1, tab2, tab3 = st.tabs(["🔎 Rechercher", "✨ Recommander", "📚 Cartes d'apprentissage"])

with tab1:
    st.subheader("Recherche dans le lexique")
    query = st.text_input("Entrez un mot, une traduction ou une catégorie :", "eau")
    results = search_word(query, lexicon)
    st.dataframe(results, use_container_width=True)

with tab2:
    st.subheader("Recommandation par thème")
    theme = st.text_input("Thème :", "nature mémoire famille")
    top_n = st.slider("Nombre de mots recommandés", 1, 10, 5)
    recs = recommend_words(theme, lexicon, top_n)
    st.dataframe(recs, use_container_width=True)

with tab3:
    st.subheader("Cartes d'apprentissage")
    selected = st.selectbox("Choisir un mot :", lexicon["mot"].tolist())
    row = lexicon[lexicon["mot"] == selected].iloc[0]
    card = build_learning_card(row)

    st.markdown(f"### {card['mot']} — {card['traduction']}")
    st.write(f"**Langue :** {card['langue']}")
    st.write(f"**Exemple :** {card['exemple']}")
    st.info(card["note"])
