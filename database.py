import json
import os
from typing import Dict, Any

class Database:
    def __init__(self, fichier: str = "data.json"):
        self.fichier = fichier
        self.donnees_par_defaut = {
            "jours" : ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"],
            "intervalle" : 30,
            "heure_debut" : "08:00",
            "heure_fin" : "18:00",
            "couleurs_defaut" : {
                "cours" : "#63BCFC",
                "travail" : "#7DFC87",
                "pause" : "#FFF3F0",
                "loisir" : "#F0E10F",
                "autre" : "#FCA21B"
            },
            "emploi_du_temps" : {}
        }
    
    def sauvegarder(self, donnees: Dict[str, Any]) -> bool:
        try:
            with open(self.fichier, 'w', encoding='utf-8') as f:
                json.dump(donnees, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Erreur de sauvegarde de données: \n{e}")
            return False
    
    def init_fichier(self) -> Dict[str, Any]:
        self.sauvegarder(self.donnees_par_defaut)
        return self.donnees_par_defaut.copy()
        
    def charger(self) -> Dict[str, Any]:
        if not os.path.exists(self.fichier):
            return self.init_fichier()

        try:
            with open(self.fichier, 'r', encoding='utf-8') as f:
                donnees = json.load()
            
            for cle in self.donnees_par_defaut.keys():
                if cle not in donnees:
                    donnees[cle] = self.donnees_par_defaut[cle]
            
            if "emploi_du_temps" not in donnees:
                donnees["emploi_du_temps"] = {}
            
            return donnees
        except Exception as e:
            print(f"Erreur de chargement de donnée : \n{e}")
            return self.init_fichier()
    