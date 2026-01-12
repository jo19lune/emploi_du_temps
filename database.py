import json
import os
from datetime import time, datetime, timedelta
from typing import Dict, List, Any, Optional
import copy

class Database:
    def __init__(self):
        # Configuration du chemin LOCALAPPDATA
        app_data = os.getenv('LOCALAPPDATA')
        if app_data:
            self.dossier_app = os.path.join(app_data, "GestionEmploiDuTemps")
            if not os.path.exists(self.dossier_app):
                try:
                    os.makedirs(self.dossier_app)
                    print(f"Dossier créé : {self.dossier_app}")
                except OSError as e:
                    print(f"Erreur création dossier: {e}")
                    self.dossier_app = "."
            self.fichier_donnees = os.path.join(self.dossier_app, "data.json")
        else:
            # Fallback si LOCALAPPDATA n'existe pas
            self.fichier_donnees = "data.json"

        print(f"Base de données située ici : {self.fichier_donnees}")

        self.donnees_par_defaut = {
            "version": "1.0.0",
            "jours_semaine": ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi"],
            "intervalle": 60,  # 60 minutes par défaut
            "heure_debut": "08:00",  # Par défaut 8h
            "heure_fin": "19:00",    # Par défaut 19h
            "plage_complete": False,  # False = plage restreinte, True = 00:00-23:59
            "couleurs_defaut": {
                "travail": "#E3F2FD",    # Bleu clair
                "reunion": "#E8F5E9",    # Vert clair
                "pause": "#FFF3E0",      # Orange clair
                "personnel": "#F3E5F5",  # Violet clair
                "formation": "#FFF9C4",  # Jaune clair
                "autre": "#F5F5F5"       # Gris clair
            },
            "categories": [
                {"nom": "Travail", "couleur": "#E3F2FD"},
                {"nom": "Réunion", "couleur": "#E8F5E9"},
                {"nom": "Pause", "couleur": "#FFF3E0"},
                {"nom": "Personnel", "couleur": "#F3E5F5"},
                {"nom": "Formation", "couleur": "#FFF9C4"},
                {"nom": "Autre", "couleur": "#F5F5F5"}
            ],
            "emploi_du_temps": {}
        }
    
    def charger(self) -> Dict[str, Any]:
        # Si le fichier n'existe pas, créer avec données par défaut
        if not os.path.exists(self.fichier_donnees):
            print(f"Fichier {self.fichier_donnees} non trouvé. Création avec données par défaut...")
            return self.creer_fichier_par_defaut()
        
        try:
            # Vérifier si le fichier est vide
            if os.path.getsize(self.fichier_donnees) == 0:
                print(f"Fichier {self.fichier_donnees} vide. Création avec données par défaut...")
                return self.creer_fichier_par_defaut()
            
            with open(self.fichier_donnees, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # S'assurer que toutes les clés nécessaires existent
            for key in self.donnees_par_defaut.keys():
                if key not in data:
                    data[key] = copy.deepcopy(self.donnees_par_defaut[key])
            
            # S'assurer que emploi_du_temps a la bonne structure
            if "emploi_du_temps" not in data:
                data["emploi_du_temps"] = {}
            
            # S'assurer que toutes les catégories par défaut existent
            if "categories" not in data or not data["categories"]:
                data["categories"] = copy.deepcopy(self.donnees_par_defaut["categories"])
            
            return data
        except json.JSONDecodeError as e:
            print(f"Erreur JSON lors du chargement: {e}. Création avec données par défaut...")
            return self.creer_fichier_par_defaut()
        except Exception as e:
            print(f"Erreur lors du chargement: {e}. Création avec données par défaut...")
            return self.creer_fichier_par_defaut()
    
    def sauvegarder(self, data: Dict[str, Any]) -> bool:
        try:
            data["version"] = "1.0.0"
            
            with open(self.fichier_donnees, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            print(f"Données sauvegardées dans {self.fichier_donnees}")
            return True
        except Exception as e:
            print(f"Erreur lors de la sauvegarde: {e}")
            return False
    
    def creer_fichier_par_defaut(self) -> Dict[str, Any]:
        print("Création du fichier avec données par défaut...")
        data = copy.deepcopy(self.donnees_par_defaut)
        self.sauvegarder(data)
        return data
    
    def exporter_csv(self, data: Dict[str, Any], nom_fichier: str) -> bool:
        try:
            creneaux = self.generer_creneaux_export(data)
            
            with open(nom_fichier, 'w', encoding='utf-8') as f:
                # En-tête
                jours = data.get("jours_semaine", [])
                f.write("Heure," + ",".join(jours) + "\n")
                
                # Données
                emploi = data.get("emploi_du_temps", {})
                for creneau in creneaux:
                    ligne = [creneau]
                    for jour in jours:
                        if jour in emploi and creneau in emploi[jour]:
                            activite = emploi[jour][creneau].get("activite", "")
                            # Échapper les virgules
                            activite = activite.replace('"', '""')
                            ligne.append(f'"{activite}"')
                        else:
                            ligne.append("")
                    f.write(",".join(ligne) + "\n")
            
            print(f"Export CSV réussi: {nom_fichier}")
            return True
        except Exception as e:
            print(f"Erreur lors de l'export CSV: {e}")
            return False
    
    def generer_creneaux_export(self, data: Dict[str, Any]) -> List[str]:
        heure_debut = time.fromisoformat(data.get("heure_debut", "08:00"))
        heure_fin = time.fromisoformat(data.get("heure_fin", "19:00"))
        intervalle = data.get("intervalle", 60)
        plage_complete = data.get("plage_complete", False)
        
        if plage_complete:
            heure_debut = time(0, 0)  # 00:00
            heure_fin = time(23, 59)  # 23:59
        
        creneaux = []
        heure_courante = datetime.combine(datetime.today(), heure_debut)
        heure_fin_dt = datetime.combine(datetime.today(), heure_fin)
        
        while heure_courante <= heure_fin_dt:
            creneaux.append(heure_courante.strftime("%H:%M"))
            heure_courante += timedelta(minutes=intervalle)
            
            # Si on dépasse 23:59, ajuster
            if heure_courante.time() > time(23, 59):
                break
        
        return creneaux
    
    def reinitialiser(self) -> Dict[str, Any]:
        print("Réinitialisation des données...")
        return self.creer_fichier_par_defaut()