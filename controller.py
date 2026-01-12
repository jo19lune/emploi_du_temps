from typing import Dict
from model import EmploiDuTempsModel
from view import EmploiDuTempsView

class EmploiDuTempsController:
    def __init__(self, model: EmploiDuTempsModel, view: EmploiDuTempsView):
        self.model = model
        self.view = view
        
        # Initialisation
        self.initialiser()
    
    def initialiser(self):
        self.setup_commandes()
        self.mettre_a_jour_affichage()
    
    def setup_commandes(self):
        # Commandes des boutons principaux
        self.view.configurer_commandes_boutons({
            'parametres': self.ouvrir_parametres,
            'sauvegarder': self.sauvegarder,
            'actualiser': self.actualiser,
            'exporter': self.exporter_csv,
            'reinitialiser': self.reinitialiser_emploi,
            'couleur_perso': self.choisir_couleur_personnalisee,
            'appliquer_couleur': self.appliquer_couleur_selectionnee
        })
        
        # Commandes des boutons de couleur
        self.maj_commandes_couleurs()
        
        # Commandes du menu
        commandes_menu = {
            'fichier': {
                'Sauvegarder': self.sauvegarder,
                'Actualiser': self.actualiser,
                'Exporter en CSV...': self.exporter_csv,
                'Quitter': self.quitter
            },
            'edition': {
                'Réinitialiser emploi du temps': self.reinitialiser_emploi,
                'Réinitialiser complètement': self.reinitialiser_complet,
            },
            'affichage': {
                'Plein écran': self.toggle_plein_ecran
            },
            'aide': {
                'À propos': self.ouvrir_a_propos
            }
        }
        
        self.view.ajouter_commandes_menu(commandes_menu)
        
    def maj_commandes_couleurs(self):
        commandes_couleurs = {}
        categories = self.model.get_categories()
        for cat in categories:
            commandes_couleurs[cat["nom"]] = lambda c=cat["couleur"], n=cat["nom"]: self.selectionner_categorie(c, n)
        
        self.view.configurer_commandes_couleurs(commandes_couleurs)

    def mettre_a_jour_affichage(self):
        # Mettre à jour le tableau
        self.mettre_a_jour_tableau()
        
        # Mettre à jour les boutons de couleur
        categories = self.model.get_categories()
        self.view.mettre_a_jour_boutons_couleur(categories)
        self.maj_commandes_couleurs()
        
        # Initialiser l'aperçu de couleur
        self.view.set_couleur_apercu("#FFFFFF")
    
    def mettre_a_jour_tableau(self):
        jours = self.model.jours_semaine
        creneaux = self.model.generer_creneaux()
        
        self.view.afficher_tableau(jours, creneaux)
        
        # Remplir avec les données du modèle
        for jour in jours:
            for creneau in creneaux:
                data = self.model.obtenir_activite(jour, creneau)
                self.view.set_valeur_case(jour, creneau, data["activite"])
                self.view.set_couleur_case(jour, creneau, data["couleur"])
    
    def selectionner_categorie(self, couleur: str, nom: str):
        # Mettre à jour l'aperçu
        self.view.set_couleur_apercu(couleur)
        
        # Vérifier si des cellules sont sélectionnées
        if self.view.cellules_selectionnees:
            count = len(self.view.cellules_selectionnees)
            # Appliquer directement la couleur aux cellules sélectionnées
            for jour, creneau in self.view.cellules_selectionnees:
                self.view.set_couleur_case(jour, creneau, couleur)
                # On sauvegarde temporairement dans le modèle pour ne pas perdre l'info si on scroll
                # Mais la vraie sauvegarde se fait au bouton Sauvegarder
            
            self.view.stats_var.set(f"Couleur '{nom}' appliquée à {count} cellules sélectionnées.")
        else:
            self.view.afficher_info(f"Catégorie '{nom}' sélectionnée. Cliquez sur une case (ou sélectionnez-en plusieurs avec Ctrl) pour l'appliquer.")
    
    def ouvrir_parametres(self):
        # Créer la fenêtre de paramètres
        parametres_window = self.view.ouvrir_parametres()
        
        # Charger les paramètres actuels
        heure_debut_str = self.model.heure_debut.strftime("%H:%M")
        heure_fin_str = self.model.heure_fin.strftime("%H:%M")
        
        parametres_window.charger_parametres(
            intervalle=self.model.intervalle,
            heure_debut=heure_debut_str,
            heure_fin=heure_fin_str,
            jours_semaine=self.model.jours_semaine,
            plage_complete=self.model.plage_complete,
            categories=self.model.get_categories()
        )
        
        # Afficher la fenêtre et attendre le résultat
        result = parametres_window.show()
        
        if result:
            # Appliquer les nouveaux paramètres
            self.appliquer_parametres(result)
    
    def appliquer_parametres(self, parametres: Dict):
        # Sauvegarder les données actuelles avant de changer les paramètres
        self.sauvegarder_donnees_tableau()
        
        # Demander confirmation si des données existent
        if any(self.model.emploi_du_temps.values()):
            if not self.view.demander_confirmation(
                "Changer les paramètres peut affecter les données existantes. Continuer?"
            ):
                return
        
        # Mettre à jour le modèle
        self.model.mettre_a_jour_parametres(
            intervalle=parametres["intervalle"],
            heure_debut=parametres["heure_debut"],
            heure_fin=parametres["heure_fin"],
            jours_semaine=parametres["jours_semaine"],
            plage_complete=parametres["plage_complete"]
        )
        
        # Mettre à jour les catégories
        self.model.categories = parametres["categories"]
        self.model.sauvegarder()
        
        # Mettre à jour l'affichage
        self.mettre_a_jour_affichage()
        
        self.view.afficher_info("Paramètres appliqués avec succès.")
    
    def ouvrir_a_propos(self):
        self.view.ouvrir_a_propos()

    def sauvegarder_donnees_tableau(self):
        for jour in self.model.jours_semaine:
            for creneau in self.model.generer_creneaux():
                activite = self.view.get_valeur_case(jour, creneau)
                couleur = self.view.get_couleur_case(jour, creneau)
                self.model.definir_activite(jour, creneau, activite, couleur)
    
    def sauvegarder(self):
        try:
            # Sauvegarder les données du tableau
            self.sauvegarder_donnees_tableau()
            
            # Sauvegarder dans le fichier
            if self.model.sauvegarder():
                self.view.afficher_info(f"Données sauvegardées avec succès.\n({self.model.db.fichier_donnees})")
            else:
                self.view.afficher_erreur("Erreur lors de la sauvegarde.")
        except Exception as e:
            self.view.afficher_erreur(f"Erreur: {str(e)}")
    
    def actualiser(self):
        if self.view.demander_confirmation(
            "Actualiser va perdre les modifications non sauvegardées. Continuer?"
        ):
            self.model.charger_donnees()
            self.mettre_a_jour_affichage()
            self.view.afficher_info("Données actualisées.")
    
    def reinitialiser_emploi(self):
        if self.view.demander_confirmation(
            "Voulez-vous vraiment réinitialiser l'emploi du temps? Toutes les données seront effacées."
        ):
            self.model.reinitialiser_emploi()
            self.mettre_a_jour_affichage()
            self.view.afficher_info("Emploi du temps réinitialisé.")
    
    def reinitialiser_complet(self):
        if self.view.demander_confirmation(
            "ATTENTION: Cette action va réinitialiser TOUTES les données et paramètres. Continuer?"
        ):
            self.model.reinitialiser_complet()
            self.mettre_a_jour_affichage()
            self.view.afficher_info("Application réinitialisée aux paramètres par défaut.")
    
    def appliquer_couleur_selectionnee(self):
        couleur = self.view.couleur_selectionnee.get()
        if not couleur or couleur == "#FFFFFF":
            self.view.afficher_erreur("Veuillez d'abord sélectionner une couleur.")
            return
        
        # Vérifier si des cellules sont sélectionnées
        if self.view.cellules_selectionnees:
            count = len(self.view.cellules_selectionnees)
            for jour, creneau in self.view.cellules_selectionnees:
                self.view.set_couleur_case(jour, creneau, couleur)
            self.view.stats_var.set(f"Couleur appliquée à {count} cellules.")
        else:
            self.view.afficher_info(f"Couleur {couleur} active. Cliquez sur une case pour l'appliquer.")
    
    def choisir_couleur_personnalisee(self):
        couleur = self.view.choisir_couleur()
        if couleur:
            self.view.set_couleur_apercu(couleur)
            # Si des cellules sont sélectionnées, appliquer direct
            if self.view.cellules_selectionnees:
                self.appliquer_couleur_selectionnee()
            else:
                self.view.afficher_info(f"Couleur personnalisée {couleur} sélectionnée.")
    
    def exporter_csv(self):
        # Sauvegarder les données actuelles
        self.sauvegarder_donnees_tableau()
        
        # Demander le fichier de destination
        fichier = self.view.demander_fichier_export()
        if not fichier:
            return
        
        # Exporter
        if self.model.export_csv(fichier):
            self.view.afficher_info(f"Export réussi: {fichier}")
        else:
            self.view.afficher_erreur("Erreur lors de l'export.")
    
    def toggle_plein_ecran(self):
        etat = self.view.root.attributes('-fullscreen')
        self.view.root.attributes('-fullscreen', not etat)
    
    def quitter(self):
        if self.view.demander_confirmation(
            "Voulez-vous sauvegarder avant de quitter?"
        ):
            self.sauvegarder()
        self.view.root.quit()
    
    def run(self):
        self.view.root.mainloop()