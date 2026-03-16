"""
Générateur de formulaire HTML pour l'interface de détection de fraude
À partir des valeurs uniques du dataset, crée un formulaire avec menus déroulants
"""

import pandas as pd
import os
from pathlib import Path

class WebFormGenerator:
    """
    Générateur de formulaire HTML pour l'interface de détection de fraude
    """
    
    def __init__(self, data_path):
        """
        Initialise le générateur avec le chemin du dataset
        
        Args:
            data_path (str): Chemin vers le fichier Excel contenant les données
        """
        self.data_path = data_path
        self.dataset = None
        self.colonnes = [
            'Type_Transaction', 'Secteur_Activite', 'Sous_Secteur_Activite', 
            'activite_economique', 'Facteur_Economique', 'Segment_Client', 
            'secteur', 'Type_Produits_Bancaires', 'Ville', 
            'Secteur_Activite_Beneficiaire', 'Sous_Secteur_Activite_Beneficiaire',
            'Secteur_Beneficiaire', 'Activite_Economique_Beneficiaire', 'ville_Benef'
        ]
        
    def load_data(self):
        """Charge le dataset depuis le fichier Excel"""
        print(f"📂 Chargement des données depuis : {self.data_path}")
        self.dataset = pd.read_excel(self.data_path)
        print(f"✅ Dataset chargé : {self.dataset.shape[0]} lignes, {self.dataset.shape[1]} colonnes")
        return self
    
    def get_unique_values(self, column):
        """
        Récupère les valeurs uniques non vides d'une colonne
        
        Args:
            column (str): Nom de la colonne
            
        Returns:
            set: Ensemble des valeurs uniques triées
        """
        valeurs = set()
        for i in range(len(self.dataset)):
            if pd.notna(self.dataset.at[i, column]):
                valeurs.add(str(self.dataset.at[i, column]).strip())
        return sorted(valeurs)
    
    def generate_html_form(self):
        """
        Génère le code HTML du formulaire
        
        Returns:
            str: Code HTML complet
        """
        html = """<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Formulaire de détection de fraude</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }
        .container { max-width: 800px; margin: auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 0 20px rgba(0,0,0,0.1); }
        h1 { color: #333; text-align: center; margin-bottom: 30px; }
        label { display: block; margin-top: 15px; font-weight: bold; color: #555; }
        select { width: 100%; padding: 10px; margin-top: 5px; border: 1px solid #ddd; border-radius: 5px; font-size: 14px; }
        button { display: block; width: 100%; padding: 15px; margin-top: 30px; background-color: #007bff; color: white; border: none; border-radius: 5px; font-size: 16px; cursor: pointer; }
        button:hover { background-color: #0056b3; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔍 Formulaire de détection de transactions suspectes</h1>
        <form action="/predict" method="POST">
"""
        
        print("🔄 Génération des menus déroulants...")
        
        for col in self.colonnes:
            if col in self.dataset.columns:
                valeurs = self.get_unique_values(col)
                print(f"   - {col}: {len(valeurs)} valeurs uniques")
                
                html += f'\n            <label for="{col}">{col.replace("_", " ")}</label>\n'
                html += f'            <select name="{col}" id="{col}" required>\n'
                html += f'                <option value="">-- Choisir une option --</option>\n'
                
                for item in valeurs:
                    # Échapper les caractères spéciaux pour HTML
                    item_escaped = item.replace('"', '&quot;').replace("'", "&#39;")
                    html += f'                <option value="{item_escaped}">{item_escaped}</option>\n'
                
                html += f'            </select>\n'
            else:
                print(f"⚠️  Colonne {col} non trouvée dans le dataset")
        
        html += """
            <button type="submit">🔎 Analyser la transaction</button>
        </form>
    </div>
</body>
</html>
"""
        return html
    
    def save_html(self, output_path=None):
        """
        Sauvegarde le formulaire HTML dans un fichier
        
        Args:
            output_path (str): Chemin de sortie (par défaut: "../deployment/form.html")
        
        Returns:
            str: Chemin du fichier sauvegardé
        """
        if output_path is None:
            # Chemin relatif par rapport à l'emplacement du script
            output_path = os.path.join(os.path.dirname(__file__), "form.html")
        
        html_content = self.generate_html_form()
        
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(html_content)
        
        print(f"✅ Formulaire HTML sauvegardé : {output_path}")
        return output_path
    
    def save_options_txt(self, output_path=None):
        """
        Sauvegarde uniquement les options (comme dans ton code original)
        
        Args:
            output_path (str): Chemin de sortie
        """
        if output_path is None:
            output_path = os.path.join(os.path.dirname(__file__), "body_site_web.txt")
        
        html_options = ""
        for col in self.colonnes:
            if col in self.dataset.columns:
                valeurs = self.get_unique_values(col)
                
                html_options += f'    <label for="{col}">{col}</label>\n'
                html_options += f'    <select name="{col}" id="{col}" required>\n'
                html_options += f'      <option value="">-- Choisir {col} --</option>\n'
                
                for item in valeurs:
                    item_escaped = item.replace('"', '&quot;').replace("'", "&#39;")
                    html_options += f'      <option value="{item_escaped}">{item_escaped}</option>\n'
                
                html_options += f'    </select>\n\n'
        
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(html_options)
        
        print(f"✅ Options sauvegardées : {output_path}")

# ============================================
# EXEMPLE D'UTILISATION
# ============================================
if __name__ == "__main__":
    # Chemin vers ton dataset
    # À ADAPTER selon ta structure
    base_dir = Path(__file__).parent.parent.parent
    data_path = base_dir / "data" / "processed" / "dataset_score.xlsx"
    
    # Alternative : chemin absolu (à modifier)
    # data_path = "C:/Users/fried/OneDrive/Desktop/ALL/#STB BANK/Codes/dataset_score.xlsx"
    
    # Génération du formulaire
    generator = WebFormGenerator(data_path)
    generator.load_data()
    
    # Générer le fichier HTML complet
    html_file = generator.save_html()
    
    # Générer aussi le fichier texte (comme dans ton code original)
    generator.save_options_txt()
    
    print("\n" + "="*50)
    print("🎉 GÉNÉRATION TERMINÉE")
    print("="*50)
    print(f"📁 Fichiers créés :")
    print(f"   - {html_file}")
    print(f"   - {os.path.join(os.path.dirname(__file__), 'body_site_web.txt')}")