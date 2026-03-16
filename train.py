# 📦 Importation des bibliothèques
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import (
    classification_report, confusion_matrix,
    roc_curve, auc, roc_auc_score
)
from xgboost import XGBClassifier
from sklearn.ensemble import AdaBoostClassifier
from catboost import CatBoostClassifier

# 📁 Chargement du dataset
df = pd.read_excel("C:/Users/fried/OneDrive/Desktop/ALL/#STB BANK/Codes/dataset_score.xlsx")

# 🎯 Création de la variable cible
df["target"] = (df["score"] >= 0.5).astype(int)

# 🔍 Définition des variables
variables_quantitatives = [
    'Montant_Operation', 'Nombre_Comptes', 'Anciennete_Compte',
    'Frequence_Transactions', 'Nombre_Transactions_Beneficiaire',
    'Montant_Moyen', 'Montant_Somme', 'capital_c', 'capital_b'
]

# Je retire 'Code_Operation' ici
variables_qualitatives = [
    'Type_Transaction', 'Secteur_Activite',
    'Sous_Secteur_Activite', 'activite_economique', 'Facteur_Economique',
    'Segment_Client', 'Type_Produits_Bancaires', 'Ville',
    'Secteur_Activite_Beneficiaire', 'Sous_Secteur_Activite_Beneficiaire',
    'Activite_Economique_Beneficiaire', 'ville_Benef'
]

# 🔢 Encodage des variables qualitatives pour XGBoost et AdaBoost
X = df[variables_quantitatives + variables_qualitatives].copy()
y = df["target"]
encoders = {}
for col in variables_qualitatives:
    le = LabelEncoder()
    X[col] = le.fit_transform(X[col].astype(str))
    encoders[col] = le

# 🔀 Split des données
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# ============================
# 🔸 XGBoost
# ============================
xgb_model = XGBClassifier(
    n_estimators=200, max_depth=5, learning_rate=0.1,
    subsample=0.8, colsample_bytree=0.8,
    use_label_encoder=False, eval_metric='logloss',
    random_state=42
)
xgb_model.fit(X_train, y_train)
xgb_pred = xgb_model.predict(X_test)
xgb_proba = xgb_model.predict_proba(X_test)[:, 1]

print("📊 Rapport de classification - XGBoost :")
print(classification_report(y_test, xgb_pred))
print("📊 Matrice de confusion - XGBoost :")
print(confusion_matrix(y_test, xgb_pred))
print(f"📈 ROC AUC Score - XGBoost : {roc_auc_score(y_test, xgb_proba):.4f}")

# 📊 Importance des variables
importances = xgb_model.feature_importances_
features = X.columns
importance_df = pd.DataFrame({
    'Feature': features,
    'Importance': importances
}).sort_values(by='Importance', ascending=False)

plt.figure(figsize=(10, 6))
sns.barplot(x='Importance', y='Feature', data=importance_df.head(20), palette="viridis")
plt.title('💡 Top 20 des variables les plus influentes - XGBoost')
plt.tight_layout()
plt.show()

# ============================
# 🔸 AdaBoost
# ============================
ada_model = AdaBoostClassifier(
    n_estimators=100, learning_rate=0.5, random_state=42
)
ada_model.fit(X_train, y_train)
ada_pred = ada_model.predict(X_test)
ada_proba = ada_model.predict_proba(X_test)[:, 1]

print("📊 Rapport de classification - AdaBoost :")
print(classification_report(y_test, ada_pred))
print("📊 Matrice de confusion - AdaBoost :")
print(confusion_matrix(y_test, ada_pred))
print(f"📈 ROC AUC Score - AdaBoost : {roc_auc_score(y_test, ada_proba):.4f}")

# ============================
# 🔸 CatBoost
# ============================
X_catboost = df[variables_quantitatives + variables_qualitatives]
y_catboost = df["target"]
X_train_cb, X_test_cb, y_train_cb, y_test_cb = train_test_split(
    X_catboost, y_catboost, test_size=0.25, random_state=42, stratify=y_catboost
)
cat_features = variables_qualitatives

cb_model = CatBoostClassifier(
    iterations=200, learning_rate=0.1, depth=5,
    eval_metric='AUC', verbose=False, random_state=42
)
cb_model.fit(X_train_cb, y_train_cb, cat_features=cat_features)
cb_pred = cb_model.predict(X_test_cb)
cb_proba = cb_model.predict_proba(X_test_cb)[:, 1]

print("📊 Rapport de classification - CatBoost :")
print(classification_report(y_test_cb, cb_pred))
print("📊 Matrice de confusion - CatBoost :")
print(confusion_matrix(y_test_cb, cb_pred))
print(f"📈 ROC AUC Score - CatBoost : {roc_auc_score(y_test_cb, cb_proba):.4f}")

# ============================
# 📈 Comparaison des courbes ROC
# ============================
fpr_xgb, tpr_xgb, _ = roc_curve(y_test, xgb_proba)
roc_auc_xgb = auc(fpr_xgb, tpr_xgb)

fpr_ada, tpr_ada, _ = roc_curve(y_test, ada_proba)
roc_auc_ada = auc(fpr_ada, tpr_ada)

fpr_cb, tpr_cb, _ = roc_curve(y_test_cb, cb_proba)
roc_auc_cb = auc(fpr_cb, tpr_cb)

plt.figure(figsize=(9, 6))
plt.plot(fpr_xgb, tpr_xgb, color='darkorange', lw=2, label=f'XGBoost (AUC = {roc_auc_xgb:.4f})')
plt.plot(fpr_ada, tpr_ada, color='royalblue', lw=2, label=f'AdaBoost (AUC = {roc_auc_ada:.4f})')
plt.plot(fpr_cb, tpr_cb, color='green', lw=2, label=f'CatBoost (AUC = {roc_auc_cb:.4f})')
plt.plot([0, 1], [0, 1], color='gray', linestyle='--', label='Aléatoire')
plt.xlabel('Taux de faux positifs (FPR)')
plt.ylabel('Taux de vrais positifs (TPR)')
plt.title('📊 Courbes ROC comparées : XGBoost / AdaBoost / CatBoost')
plt.legend(loc="lower right")
plt.grid(True)
plt.tight_layout()
plt.show()

# ============================
# 📋 Affichage des scores AUC
# ============================
print("\n📈 Scores AUC comparatifs :")
print(f"🟠 XGBoost  : {roc_auc_xgb:.4f}")
print(f"🔵 AdaBoost : {roc_auc_ada:.4f}")
print(f"🟢 CatBoost : {roc_auc_cb:.4f}")
