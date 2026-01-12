from datetime import time, datetime, timedelta
from typing import List, Dict, Any, Tuple, Optional
from database import Database

class EmploiDuTempsModel:
    def __init__(self):
        self.db = Database()
        self.charger_donnees()
    
    def charger_donnees(self):
        data = self.db.charger()
        
        self.jours_semaine = data.get("jours_semaine", [])
        self.intervalle = data.get("intervalle", 60)
        self.heure_debut = time.fromisoformat(data.get("heure_debut", "08:00"))
        self.heure_fin = time.fromisoformat(data.get("heure_fin", "19:00"))
        self.plage_complete = data.get("plage_complete", False)
        self.couleurs_defaut = data.get("couleurs_defaut", {})
        self.categories = data.get("categories", [])
        self.emploi_du_temps = data.get("emploi_du_temps", {})
        
        # Si plage_complete est True, ajuster les heures
        if self.plage_complete:
            self.heure_debut = time(0, 0)   # 00:00
            self.heure_fin = time(23, 59)   # 23:59
        
        # S'assurer que tous les jours existent dans les données
        for jour in self.jours_semaine:
            if jour not in self.emploi_du_temps:
                self.emploi_du_temps[jour] = {}
    
    def sauvegarder(self) -> bool:
        data = {
            "jours_semaine": self.jours_semaine,
            "intervalle": self.intervalle,
            "heure_debut": self.heure_debut.strftime("%H:%M"),
            "heure_fin": self.heure_fin.strftime("%H:%M"),
            "plage_complete": self.plage_complete,
            "couleurs_defaut": self.couleurs_defaut,
            "categories": self.categories,
            "emploi_du_temps": self.emploi_du_temps
        }
        
        return self.db.sauvegarder(data)
    
    def generer_creneaux(self) -> List[str]:
        creneaux = []
        
        # Si plage complète, de 00:00 à 23:59
        if self.plage_complete:
            heure_debut = time(0, 0)
            heure_fin = time(23, 59)
        else:
            heure_debut = self.heure_debut
            heure_fin = self.heure_fin
        
        heure_courante = datetime.combine(datetime.today(), heure_debut)
        heure_fin_dt = datetime.combine(datetime.today(), heure_fin)
        
        # Ajouter un peu de marge pour inclure l'heure de fin exacte
        marge = timedelta(seconds=1)
        
        while heure_courante <= heure_fin_dt + marge:
            # Formater l'heure
            heure_str = heure_courante.strftime("%H:%M")
            creneaux.append(heure_str)
            
            # Passer au créneau suivant
            heure_courante += timedelta(minutes=self.intervalle)
            
            # Si on dépasse 23:59, arrêter
            if heure_courante.time() > time(23, 59):
                break
        
        return creneaux
    
    def obtenir_activite(self, jour: str, creneau: str) -> Dict[str, str]:
        if jour in self.emploi_du_temps and creneau in self.emploi_du_temps[jour]:
            return self.emploi_du_temps[jour][creneau]
        return {"activite": "", "couleur": "#FFFFFF"}
    
    def definir_activite(self, jour: str, creneau: str, activite: str, couleur: str = "#FFFFFF"):
        if jour not in self.emploi_du_temps:
            self.emploi_du_temps[jour] = {}
        
        self.emploi_du_temps[jour][creneau] = {
            "activite": activite,
            "couleur": couleur
        }
    
    def definir_couleur(self, jour: str, creneau: str, couleur: str):
        if jour not in self.emploi_du_temps:
            self.emploi_du_temps[jour] = {}
        
        if creneau not in self.emploi_du_temps[jour]:
            self.emploi_du_temps[jour][creneau] = {"activite": "", "couleur": couleur}
        else:
            self.emploi_du_temps[jour][creneau]["couleur"] = couleur
    
    def mettre_a_jour_parametres(self, intervalle: int, heure_debut: time, heure_fin: time, jours_semaine: List[str], plage_complete: bool):
        self.intervalle = intervalle
        self.heure_debut = heure_debut
        self.heure_fin = heure_fin
        self.jours_semaine = jours_semaine
        self.plage_complete = plage_complete
        
        # Si plage complète, ajuster les heures
        if plage_complete:
            self.heure_debut = time(0, 0)
            self.heure_fin = time(23, 59)
        
        # Réorganiser les données pour les nouveaux jours
        nouvel_emploi = {}
        for jour in jours_semaine:
            if jour in self.emploi_du_temps:
                # Filtrer les créneaux selon la nouvelle plage
                nouvel_emploi[jour] = {}
                for creneau, data in self.emploi_du_temps[jour].items():
                    # Convertir le créneau en time pour vérification
                    try:
                        creneau_time = datetime.strptime(creneau, "%H:%M").time()
                        if self.plage_complete or (heure_debut <= creneau_time <= heure_fin):
                            nouvel_emploi[jour][creneau] = data
                    except ValueError:
                        # Garder le créneau même si le format est invalide
                        nouvel_emploi[jour][creneau] = data
            else:
                nouvel_emploi[jour] = {}
        
        self.emploi_du_temps = nouvel_emploi
        self.sauvegarder()
    
    def reinitialiser_emploi(self):
        for jour in self.jours_semaine:
            self.emploi_du_temps[jour] = {}
        self.sauvegarder()
    
    def export_csv(self, nom_fichier: str) -> bool:
        data = {
            "jours_semaine": self.jours_semaine,
            "heure_debut": self.heure_debut.strftime("%H:%M"),
            "heure_fin": self.heure_fin.strftime("%H:%M"),
            "plage_complete": self.plage_complete,
            "intervalle": self.intervalle,
            "emploi_du_temps": self.emploi_du_temps
        }
        
        return self.db.exporter_csv(data, nom_fichier)
    
    def reinitialiser_complet(self):
        data = self.db.reinitialiser()
        self.charger_donnees()
        return data
    
    def ajouter_categorie(self, nom: str, couleur: str):
        self.categories.append({"nom": nom, "couleur": couleur})
        self.sauvegarder()
    
    def supprimer_categorie(self, index: int):
        if 0 <= index < len(self.categories):
            del self.categories[index]
            self.sauvegarder()
    
    def get_categories(self) -> List[Dict[str, str]]:
        return self.categories