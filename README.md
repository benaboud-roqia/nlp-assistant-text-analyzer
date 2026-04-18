# NLP Assistant — Text Analyzer

> Mini-projet : Traitement de Langues Naturelles (TLN)  
> Spécialité : Intelligence Artificielle et Science des Données

---

## Équipe

| Nom | Prénom |
|-----|--------|
| BENABOUD | Roqia |
| GAGAA | Imane |
| ROUABEH | Niamat Allah |

---

## Description

NLP Assistant est un outil Python modulaire pour l'analyse et la transformation de textes.  
Il intègre les techniques fondamentales du traitement automatique du langage naturel :
prétraitement, représentation vectorielle TF-IDF, et ressources lexicales WordNet.

---

## Fonctionnalités

### 1. Résumé Extractif
Extrait automatiquement les **k phrases les plus importantes** d'un texte en se basant sur les scores TF-IDF.

### 2. Extraction de Mots-clés
Identifie les **n mots les plus représentatifs** d'un texte grâce à la pondération TF-IDF.

### 3. Reformulation (Synonymes WordNet)
Remplace les noms, verbes et adjectifs d'une phrase par leurs **synonymes issus de WordNet**.

### 4. Comparateur de Similarité Cosinus
Calcule un **score de similarité entre 0 et 1** entre deux textes via la similarité cosinus.

---

## Interface Graphique

L'application dispose d'une interface graphique moderne (Tkinter) avec 4 onglets interactifs.

![Interface](https://img.shields.io/badge/Interface-Tkinter-blue?style=flat-square)

---

## Installation

### Prérequis
- Python 3.8+

### Installer les dépendances
```bash
pip install -r requirements.txt
```

---

## Lancement

### Interface graphique
```bash
python app_gui.py
```

### Script en ligne de commande
```bash
python nlp_assistant.py
```

---

## Structure du projet

```
nlp-assistant-text-analyzer/
│
├── nlp_assistant.py     # Logique NLP : prétraitement, résumé, mots-clés, reformulation, similarité
├── app_gui.py           # Interface graphique Tkinter
├── requirements.txt     # Dépendances Python
└── README.md            # Documentation
```

---

## Pipeline de Traitement

```
Texte brut
    │
    ▼
Prétraitement
(minuscules → suppression ponctuation/chiffres → tokenisation → stopwords → lemmatisation)
    │
    ▼
Vectorisation TF-IDF
    │
    ├──► Résumé extractif (top-k phrases)
    ├──► Extraction mots-clés (top-n mots)
    ├──► Reformulation (synonymes WordNet)
    └──► Similarité cosinus (score 0-1)
```

---

## Technologies utilisées

| Bibliothèque | Usage |
|---|---|
| `nltk` | Tokenisation, stopwords, lemmatisation, POS tagging, WordNet |
| `scikit-learn` | Vectorisation TF-IDF, similarité cosinus |
| `numpy` | Calcul des scores |
| `tkinter` | Interface graphique |

---

## Contraintes respectées

- Aucune API externe (OpenAI, Google, etc.)
- Aucun modèle de deep learning pré-entraîné
- Traitement 100% local

---

*Université — Mini-projet TLN | Intelligence Artificielle et Science des Données*
