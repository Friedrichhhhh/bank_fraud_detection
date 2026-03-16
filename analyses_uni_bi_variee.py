"""
ANALYSES UNIVARIÉES ET BIVARIÉES

"""

# ============================================
# 1. IMPORTS
# ============================================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Configuration des graphiques
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("viridis")

# ============================================
# 2. CHARGEMENT DES DONNÉES
# ============================================
print("="*50)
print("CHARGEMENT DES DONNÉES")
print("="*50)

df = pd.read_excel("data/processed/dataset_score.xlsx")
print(f"Shape: {df.shape}")
print(f"Colonnes: {df.columns.tolist()}")

# ============================================
# 3. ANALYSE UNIVARIÉE
# ============================================
print("\n" + "="*50)
print("ANALYSE UNIVARIÉE")
print("="*50)

# Séparation des types de variables
var_quantitative = df.select_dtypes(include=[np.number]).columns.tolist()
var_qualitative = df.select_dtypes(include=['object']).columns.tolist()

print(f"\nVariables quantitatives ({len(var_quantitative)}): {var_quantitative}")
print(f"Variables qualitatives ({len(var_qualitative)}): {var_qualitative}")

# 3.1 Statistiques descriptives
print("\n--- Statistiques descriptives ---")
print(df[var_quantitative].describe())

# 3.2 Distribution des variables quantitatives
for col in var_quantitative:
    fig, axes = plt.subplots(1, 2, figsize=(14, 4))
    
    # Histogramme
    sns.histplot(df[col].dropna(), kde=True, ax=axes[0], color='steelblue')
    axes[0].set_title(f'Distribution de {col}')
    
    # Boxplot
    sns.boxplot(x=df[col].dropna(), ax=axes[1], color='coral')
    axes[1].set_title(f'Boxplot de {col}')
    
    plt.tight_layout()
    plt.savefig(f'reports/figures/{col}_distribution.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Stats
    print(f"\n{col}:")
    print(f"  Moyenne: {df[col].mean():.2f}")
    print(f"  Médiane: {df[col].median():.2f}")
    print(f"  Écart-type: {df[col].std():.2f}")

# 3.3 Analyse des variables qualitatives
for col in var_qualitative:
    print(f"\n--- {col} ---")
    print(f"  Valeurs manquantes: {df[col].isnull().sum()}")
    print(f"  Modalités uniques: {df[col].nunique()}")
    
    # Top 10
    top10 = df[col].value_counts().head(10)
    print("  Top 10 modalités:")
    for val, count in top10.items():
        print(f"    {val}: {count} ({count/len(df)*100:.1f}%)")
    
    # Graphique
    plt.figure(figsize=(12, 5))
    top10.plot(kind='bar', color='teal')
    plt.title(f'Top 10 - {col}')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig(f'reports/figures/{col}_top10.png', dpi=300, bbox_inches='tight')
    plt.show()

# ============================================
# 4. ANALYSE BIVARIÉE
# ============================================
print("\n" + "="*50)
print("ANALYSE BIVARIÉE")
print("="*50)

# 4.1 Matrice de corrélation
plt.figure(figsize=(12, 10))
corr_matrix = df[var_quantitative].corr()
sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
            linewidths=0.5, square=True)
plt.title('Matrice de corrélation')
plt.tight_layout()
plt.savefig('reports/figures/correlation_matrix.png', dpi=300, bbox_inches='tight')
plt.show()

# 4.2 Analyse du score
print("\n--- Analyse du score de suspicion ---")
print(f"Score moyen: {df['score'].mean():.3f}")
print(f"Score médian: {df['score'].median():.3f}")
print(f"Transactions suspectes (score ≥ 0.5): {(df['score'] >= 0.5).sum()} ({(df['score'] >= 0.5).mean()*100:.1f}%)")

# Distribution du score
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
sns.histplot(df['score'], bins=30, kde=True, ax=axes[0])
axes[0].set_title('Distribution des scores')
axes[0].axvline(x=0.5, color='red', linestyle='--', label='Seuil 0.5')
axes[0].legend()

sns.boxplot(x=df['target'], y=df['score'], ax=axes[1])
axes[1].set_title('Score par classe')
axes[1].set_xlabel('Classe (0=normal, 1=suspect)')
plt.tight_layout()
plt.savefig('reports/figures/score_analysis.png', dpi=300, bbox_inches='tight')
plt.show()

# 4.3 Corrélations avec le score
corr_score = df[var_quantitative + ['score']].corr()['score'].sort_values(ascending=False)
print("\nCorrélations avec le score:")
print(corr_score)

plt.figure(figsize=(10, 6))
corr_score.drop('score').plot(kind='bar', color='darkblue')
plt.title('Corrélation des variables avec le score')
plt.axhline(y=0, color='red', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('reports/figures/corr_with_score.png', dpi=300, bbox_inches='tight')
plt.show()

# ============================================
# 5. SYNTHÈSE
# ============================================
print("\n" + "="*50)
print("SYNTHÈSE DES ANALYSES")
print("="*50)

print("\n✅ Analyses univariées terminées")
print(f"   - {len(var_quantitative)} variables quantitatives analysées")
print(f"   - {len(var_qualitative)} variables qualitatives analysées")
print(f"   - Graphiques sauvegardés dans 'reports/figures/'")

print("\n✅ Analyses bivariées terminées")
print(f"   - Matrice de corrélation générée")
print(f"   - Distribution du score analysée")

print("\n📊 Points clés:")
print(f"   - Taux de transactions suspectes: {(df['score'] >= 0.5).mean()*100:.1f}%")
top_corr = corr_score.drop('score').head(3)
for var, corr in top_corr.items():
    print(f"   - {var}: corrélation {corr:.3f} avec le score")