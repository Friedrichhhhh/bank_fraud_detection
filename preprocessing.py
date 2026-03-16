import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sea
import warnings
from scipy.stats import kurtosis, skew
from scipy.stats import pearsonr, spearmanr
from sklearn.linear_model import LinearRegression

warnings.simplefilter(action='ignore', category=FutureWarning)
# %%



dataset = pd.read_excel("data/raw/Dataset.xlsx")



#_____________________________________________________________________________________________________

# NETTOYAGE DE LA BASE DE DONNEES

#_____________________________________________________________________________________________________

# Aperçu du dataset
print(dataset.shape)
print(dataset.info())
print(dataset.head())



# Je fais une analyse détaillée des valeurs manquantes
total_lignes = len(dataset)

print("\nRésumé des valeurs manquantes :\n")
resume = pd.DataFrame({
    "Total cellules": total_lignes,
    "Non vides": dataset.count(),
    "Vides": dataset.isnull().sum(),
})
resume["% Vides"] = 100 * resume["Vides"] / total_lignes
resume["% Vides"] = resume["% Vides"].round(1).astype(str) + '%'

print(resume)


# Liste des colonnes critiques
colonnes_critiques = [
    'Secteur_Activite_Beneficiaire',
    'Sous_Secteur_Activite_Beneficiaire',
    'Secteur_Beneficiaire',
    'Activite_Economique_Beneficiaire',
    'capital_b'
]


# Je remplis les valeurs manquantes catégorielle avec l'occurence dominante 
for col in dataset.columns:
    if dataset[col].dtype != 'object':  # variable numérique
        dataset[col].fillna(dataset[col].median(), inplace=True)
    else:
        dataset[col].fillna(dataset[col].mode()[0], inplace=True)  # variable catégorielle



# Je sépare le dataset en fichier utile et fichier rejeté
dataset_filtre = dataset.dropna(subset=colonnes_critiques)
dataset_rejete = dataset[~dataset.index.isin(dataset_filtre.index)]

# Je sauvegarde les fichiers au format Excel
dataset_filtre.to_excel("dataset_filtre.xlsx", index=False)
dataset_rejete.to_excel("dataset_rejete.xlsx", index=False)

# Je précise :
print(f"Lignes conservées : {dataset_filtre.shape[0]}")
print(f"Lignes rejetées : {dataset_rejete.shape[0]}")




#  Nombre de valeurs vides par colonne
print("=== Nombre de valeurs vides par colonne ===")
print(dataset.isna().sum())


#  Nombre total de doublons (lignes identiques qui se répètent)
nb_doublons = dataset.duplicated().sum()
print("\n=== Nombre total de doublons ===")
print(nb_doublons)