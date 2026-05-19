
# 🌿 IA de préservation des langues autochtones

Prototype progressiste d'IA pour soutenir la préservation linguistique, la transmission culturelle et l'apprentissage communautaire.

## Objectif

Ce projet propose une petite application capable de :

- explorer un lexique fictif ;
- rechercher des mots par thème, catégorie ou traduction ;
- recommander des mots d'apprentissage selon un thème ;
- générer des cartes pédagogiques simples ;
- fonctionner dans Google Colab ou en application Streamlit.

## Éthique et respect culturel

⚠️ Les données fournies sont entièrement fictives.

Pour travailler avec une langue autochtone réelle, il faut impérativement :

- obtenir le consentement libre, préalable et éclairé ;
- respecter la souveraineté des données autochtones ;
- collaborer avec les communautés et les gardien·nes du savoir ;
- prévoir une rémunération équitable ;
- permettre le retrait, la modification et le contrôle des données ;
- ne pas publier de contenus sacrés, sensibles ou réservés.

Ce projet est un modèle technique, pas une extraction culturelle.

## Structure

```text
ia_preservation_langues_autochtones/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   ├── lexique_fictif.csv
│   └── phrases_fictives.csv
├── src/
│   └── language_ai.py
└── notebooks/
    └── IA_preservation_langues_autochtones_Colab.ipynb
```

## Installation locale

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Utilisation sur Google Colab

1. Ouvrir Google Colab.
2. Importer le fichier `IA_preservation_langues_autochtones_Colab.ipynb`.
3. Exécuter les cellules.
4. Modifier ou enrichir les données fictives.

## Idées d'amélioration

- Ajouter un mode hors ligne.
- Ajouter l'enregistrement audio avec consentement.
- Ajouter un module de transcription humaine supervisée.
- Ajouter une interface d'administration communautaire.
- Ajouter une licence de données contrôlée par la communauté.
- Ajouter un export pédagogique PDF.
- Ajouter une base vectorielle locale.
- Ajouter un système de rôles : apprenant·e, enseignant·e, gardien·ne du savoir.

## Licence suggérée

Code : MIT  
Données : fictives, démonstration uniquement.
