
def calcul_score_suspicion(row, stats_sector, seuils,
                           referentiel_secteurs,
                           referentiel_sous_secteurs,
                           referentiel_activites_economiques,
                           df_transactions):

    def interaction_suspecte(val1, val2, referentiel):
        return val1 not in referentiel or val2 not in referentiel[val1]

    score = 0.0

    # 1. INCOHÉRENCE ÉCONOMIQUE (max 0.45)
    incoherence = 0.0
    if interaction_suspecte(row['Secteur_Activite'], row['Secteur_Activite_Beneficiaire'], referentiel_secteurs):
        incoherence += 0.14
    if interaction_suspecte(row['Sous_Secteur_Activite'], row['Sous_Secteur_Activite_Beneficiaire'], referentiel_sous_secteurs):
        incoherence += 0.14
    if interaction_suspecte(row['activite_economique'], row['Activite_Economique_Beneficiaire'], referentiel_activites_economiques):
        incoherence += 0.14
    score += min(incoherence, 0.45)

    # 2. MOYEN DE TRANSACTION INHABITUEL (max 0.15)
    moyen = 0.0
    freq_type = stats_sector.get((row['Secteur_Activite'], row['Type_Transaction']), 0)
    if freq_type < 0.05:
        moyen += 0.04
    
    score += min(moyen, 0.15)

    # 3. SIGNES TEMPORELS SUSPECTS (max 0.15)
    temporel = 0.0
    df_subset = df_transactions[
        (df_transactions["Tiers_Key"] == row["Tiers_Key"]) &
        (df_transactions["RIB_Beneficiaire_encoded"] == row["RIB_Beneficiaire_encoded"])
    ]

    # Je vérifie que Date_Transaction est au format datetime
    df_subset["Date_Transaction"] = pd.to_datetime(df_subset["Date_Transaction"])
    df_subset = df_subset.sort_values("Date_Transaction")

    # J'analyse les transactions 2 mois avant et apres
    current_date = pd.to_datetime(row["Date_Transaction"])
    window = df_subset[
        (df_subset["Date_Transaction"] >= current_date - pd.Timedelta(days=60)) &
        (df_subset["Date_Transaction"] <= current_date + pd.Timedelta(days=60))
    ]
    if len(window) > 120:
        temporel += 0.04

    # Analyse de montants identiques
    count_montant = df_subset[df_subset["Montant_Operation"] == row["Montant_Operation"]]
    if len(count_montant) > 100:
        temporel += 0.04

    score += min(temporel, 0.15)

    # 4. COMPORTEMENT DU COMPTE ÉMETTEUR (max 0.10)
    comportement = 0.0
    if row['Anciennete_Compte'] < 5 and row['Montant_Operation'] > seuils['montant_haut']:
        comportement += 0.04
    if row['Frequence_Transactions'] > seuils['frequence_haute']:
        comportement += 0.04
    score += min(comportement, 0.10)

    # 5. PROFIL DE L’ENTREPRISE ÉMETTRICE (max 0.15)
    profil = 0.0
    if row['Segment_Client'] == 'TPE' and row['Montant_Operation'] > seuils['tpe_max']:
        profil += 0.04
    if row['capital_b'] < seuils['capital_bas'] and row['Montant_Operation'] > seuils['montant_haut']:
        profil += 0.04
    score += min(profil, 0.15)

    return round(min(score, 1.0), 3)


# Charger le dataset
df = pd.read_excel("C:/Users/fried/OneDrive/Desktop/ALL/#STB BANK/Base de données/dataset_final.xlsx")

                   
# Calcul des fréquences de Type_Transaction par Secteur_Activite
# Étape 1 : Je compte le nombre d’occurrences pour chaque couple (secteur, type)
counts = df.groupby(["Secteur_Activite", "Type_Transaction"]).size()

# Étape 2 : total des transactions par secteur
totals = df.groupby("Secteur_Activite").size()

# Étape 3 : calcul de la fréquence par division
stats_sector = {
    (secteur, type_transac): round(count / totals[secteur], 4)
    for (secteur, type_transac), count in counts.items()
}



# Seuils utilisés dans le scoring
    
seuils = {
    "montant_haut": 500000,
    "frequence_haute": 100,
    "tpe_max": 50000,
    "capital_bas": 5000
}


# Application du score à chaque ligne
df["score"] = df.apply(
    lambda row: calcul_score_suspicion(row, stats_sector, seuils,
                                       referentiel_secteurs,
                                       referentiel_sous_secteurs,
                                       referentiel_activites_economiques, df),
    axis = 1
)

# Enregistrer le fichier avec score 
df.to_excel("dataset_score.xlsx", index=False)