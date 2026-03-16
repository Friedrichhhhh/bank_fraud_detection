# 🏦 STB BANK - Détection de Fraude Bancaire

[![Python](https://img.shields.io/badge/Python-3.9-blue)](https://www.python.org/)
[![XGBoost](https://img.shields.io/badge/XGBoost-1.7.6-orange)](https://xgboost.readthedocs.io/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

## 📋 Table des matières
- [Description du projet](#-description-du-projet)
- [Architecture](#-architecture)
- [Installation](#-installation)
- [Utilisation](#-utilisation)
- [Résultats](#-résultats)
- [Auteur](#-auteur)

## 🎯 Description du projet

Projet de **détection d'interactions suspectes** entre activités économiques à partir de flux de transactions bancaires, réalisé lors d'un stage de 3 mois à la **Société Tunisienne de Banque (STB BANK)**.

### 🚀 Fonctionnalités
- ✅ Nettoyage et prétraitement de 35 000 transactions bancaires
- ✅ Création d'un **score de suspicion** basé sur des règles métier
- ✅ Comparaison de modèles ML : **XGBoost, AdaBoost, CatBoost**
- ✅ Interface web générée automatiquement pour la prédiction

## 🏗️ Architecture du projet
bank-fraud-detection/
├── 📁 data/ # Données
│ ├── 📁 raw/ # Dataset.xlsx original
│ └── 📁 processed/ # dataset_score.xlsx
├── 📁 src/ # Code source
│ ├── 📄 preprocessing.py # Nettoyage des données
│ ├── 📁 features/
│ │ ├── 📄 referentials.py # Référentiels sectoriels
│ │ └── 📄 suspicion_score.py # Algorithme de scoring
│ ├── 📁 models/
│ │ └── 📄 train.py # Entraînement XGBoost/CatBoost
│ └── 📁 deployment/
│ ├── 📄 web_generator.py # Générateur de formulaire HTML
│ ├── 📄 form.html # Interface web stylisée
│ └── 📄 body_site_web.txt # Menus déroulants
├── 📁 notebooks/
│ └── 📄 analysis.ipynb # Analyses exploratoires
├── 📁 reports/
│ └── 📁 figures/ # Graphiques générés
└── 📄 README.md # Vous êtes ici


python src/deployment/web_generator.py