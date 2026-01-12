import tkinter as tk
from tkinter import ttk, messagebox, colorchooser, filedialog
from datetime import time
from typing import Dict, List, Callable, Optional, Tuple

class AProposWindow:
    def __init__(self, parent):
        self.window = tk.Toplevel(parent)
        self.window.title("À propos")
        self.window.geometry("400x300")
        self.window.resizable(False, False)
        self.window.transient(parent)
        self.window.grab_set()
        
        # Contenu
        content_frame = ttk.Frame(self.window, padding="20")
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Titre
        ttk.Label(content_frame, text="Gestion d'Emploi du Temps", 
                 font=("Arial", 16, "bold")).pack(pady=(0, 10))
        
        ttk.Label(content_frame, text="Version 1.0.0", 
                 font=("Arial", 10)).pack(pady=(0, 20))
        
        # Description
        desc = ("Cette application permet de gérer votre emploi du temps "
               "hebdomadaire, d'attribuer des couleurs par catégories "
               "et d'exporter vos données.")
        
        msg = tk.Message(content_frame, text=desc, width=350, justify=tk.CENTER)
        msg.pack(pady=10)
        
        # Footer
        ttk.Label(content_frame, text="Développé avec Python & Tkinter", 
                 font=("Arial", 8, "italic")).pack(side=tk.BOTTOM, pady=10)
        
        # Bouton OK
        ttk.Button(content_frame, text="Fermer", 
                  command=self.window.destroy).pack(side=tk.BOTTOM, pady=20)
        
        # Centrer la fenêtre
        self.window.update_idletasks()
        x = parent.winfo_x() + (parent.winfo_width() // 2) - (self.window.winfo_width() // 2)
        y = parent.winfo_y() + (parent.winfo_height() // 2) - (self.window.winfo_height() // 2)
        self.window.geometry(f"+{x}+{y}")

class ParametresWindow:
    def __init__(self, parent):
        self.parent = parent
        self.window = tk.Toplevel(parent)
        self.window.title("Paramètres de l'emploi du temps")
        self.window.geometry("600x600")
        self.window.transient(parent)
        self.window.grab_set()
        
        # Empêcher la fermeture accidentelle
        self.window.protocol("WM_DELETE_WINDOW", self.annuler)
        
        # Variables
        self.intervalle_var = tk.IntVar(value=60)
        self.heure_debut_var = tk.StringVar(value="08:00")
        self.heure_fin_var = tk.StringVar(value="19:00")
        self.plage_complete_var = tk.BooleanVar(value=False)
        
        # Variables pour les jours
        self.jours_vars = {
            "Lundi": tk.BooleanVar(value=True),
            "Mardi": tk.BooleanVar(value=True),
            "Mercredi": tk.BooleanVar(value=True),
            "Jeudi": tk.BooleanVar(value=True),
            "Vendredi": tk.BooleanVar(value=True),
            "Samedi": tk.BooleanVar(value=False),
            "Dimanche": tk.BooleanVar(value=False)
        }
        
        # Variables pour les catégories
        self.categories = []
        self.couleur_var = tk.StringVar(value="#FFFFFF")
        
        self.result = None
        self.creer_widgets()
        
        # Centrer la fenêtre
        self.window.update_idletasks()
        x = parent.winfo_x() + (parent.winfo_width() // 2) - (self.window.winfo_width() // 2)
        y = parent.winfo_y() + (parent.winfo_height() // 2) - (self.window.winfo_height() // 2)
        self.window.geometry(f"+{x}+{y}")
    
    def creer_widgets(self):
        main_frame = ttk.Frame(self.window, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Titre
        ttk.Label(main_frame, text="Paramètres de l'emploi du temps", 
                 font=("Arial", 14, "bold")).pack(pady=(0, 20))
        
        # Notebook pour les onglets
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=tk.BOTH, expand=True)
        
        # Onglet Général
        tab_general = ttk.Frame(notebook)
        notebook.add(tab_general, text="Général")
        self.creer_onglet_general(tab_general)
        
        # Onglet Jours
        tab_jours = ttk.Frame(notebook)
        notebook.add(tab_jours, text="Jours")
        self.creer_onglet_jours(tab_jours)
        
        # Onglet Catégories
        tab_categories = ttk.Frame(notebook)
        notebook.add(tab_categories, text="Catégories")
        self.creer_onglet_categories(tab_categories)
        
        # Boutons en bas
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(pady=20)
        
        ttk.Button(btn_frame, text="Annuler", 
                  command=self.annuler).pack(side=tk.LEFT, padx=5)
        # ttk.Button(btn_frame, text="Appliquer", 
        #           command=self.appliquer).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="OK", 
                  command=self.ok).pack(side=tk.LEFT, padx=5)
    
    def creer_onglet_general(self, parent):
        frame = ttk.LabelFrame(parent, text="Plage horaire", padding="15")
        frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Option plage complète
        ttk.Checkbutton(frame, text="Plage horaire complète (00:00 - 23:59)", 
                       variable=self.plage_complete_var,
                       command=self.toggle_plage_complete).pack(anchor=tk.W, pady=(0, 10))
        
        # Frame pour les heures personnalisées
        self.heures_frame = ttk.Frame(frame)
        self.heures_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(self.heures_frame, text="Heure de début:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_debut = ttk.Entry(self.heures_frame, textvariable=self.heure_debut_var, width=10)
        self.entry_debut.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(self.heures_frame, text="Heure de fin:").grid(row=0, column=2, padx=5, pady=5)
        self.entry_fin = ttk.Entry(self.heures_frame, textvariable=self.heure_fin_var, width=10)
        self.entry_fin.grid(row=0, column=3, padx=5, pady=5)
        
        # Intervalle
        intervalle_frame = ttk.LabelFrame(parent, text="Intervalle", padding="15")
        intervalle_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(intervalle_frame, text="Intervalle entre les créneaux (minutes):").pack(anchor=tk.W)
        self.spinbox_intervalle = ttk.Spinbox(intervalle_frame, from_=5, to=240, increment=5,
                                             textvariable=self.intervalle_var, width=10)
        self.spinbox_intervalle.pack(anchor=tk.W, pady=5)
        
        # Exemples d'intervalles
        exemples_frame = ttk.Frame(intervalle_frame)
        exemples_frame.pack(fill=tk.X, pady=5)
        
        exemples = [("15 min", 15), ("30 min", 30), ("60 min", 60), ("120 min", 120)]
        for i, (texte, valeur) in enumerate(exemples):
            btn = ttk.Button(exemples_frame, text=texte, 
                            command=lambda v=valeur: self.intervalle_var.set(v))
            btn.pack(side=tk.LEFT, padx=2)
    
    def creer_onglet_jours(self, parent):
        frame = ttk.LabelFrame(parent, text="Jours de la semaine", padding="15")
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        ttk.Label(frame, text="Sélectionnez les jours à afficher:").pack(anchor=tk.W, pady=(0, 10))
        
        # Checkbuttons pour les jours
        jours_frame = ttk.Frame(frame)
        jours_frame.pack(fill=tk.X)
        
        row = 0
        col = 0
        for i, (jour, var) in enumerate(self.jours_vars.items()):
            cb = ttk.Checkbutton(jours_frame, text=jour, variable=var)
            cb.grid(row=row, column=col, padx=10, pady=5, sticky=tk.W)
            col += 1
            if col > 2:  # 3 colonnes
                col = 0
                row += 1
        
        # Boutons rapides
        boutons_frame = ttk.Frame(frame)
        boutons_frame.pack(pady=20)
        
        ttk.Button(boutons_frame, text="Tous les jours", 
                  command=self.selectionner_tous_jours).pack(side=tk.LEFT, padx=5)
        ttk.Button(boutons_frame, text="Jours de semaine", 
                  command=self.selectionner_semaine).pack(side=tk.LEFT, padx=5)
        ttk.Button(boutons_frame, text="Week-end", 
                  command=self.selectionner_weekend).pack(side=tk.LEFT, padx=5)
    
    def creer_onglet_categories(self, parent):
        # Liste des catégories
        list_frame = ttk.LabelFrame(parent, text="Catégories existantes", padding="10")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Treeview pour afficher les catégories
        columns = ('nom', 'couleur')
        self.tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=6)
        
        self.tree.heading('nom', text='Nom')
        self.tree.heading('couleur', text='Couleur')
        self.tree.column('nom', width=200)
        self.tree.column('couleur', width=100)
        
        self.tree.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Boutons pour gérer les catégories
        btn_frame = ttk.Frame(list_frame)
        btn_frame.pack(fill=tk.X)
        
        self.btn_supprimer = ttk.Button(btn_frame, text="Supprimer", 
                                       command=self.supprimer_categorie)
        self.btn_supprimer.pack(side=tk.LEFT, padx=5)
        
        # Ajout de catégorie
        add_frame = ttk.LabelFrame(parent, text="Ajouter une catégorie", padding="10")
        add_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(add_frame, text="Nom:").grid(row=0, column=0, padx=5, pady=5)
        self.nom_categorie_var = tk.StringVar()
        self.entry_nom_categorie = ttk.Entry(add_frame, textvariable=self.nom_categorie_var, width=20)
        self.entry_nom_categorie.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(add_frame, text="Couleur:").grid(row=0, column=2, padx=5, pady=5)
        self.couleur_preview = tk.Label(add_frame, text="    ", bg="#FFFFFF", relief="solid", width=10)
        self.couleur_preview.grid(row=0, column=3, padx=5, pady=5)
        
        self.btn_choisir_couleur = ttk.Button(add_frame, text="Choisir...", 
                                             command=self.choisir_couleur)
        self.btn_choisir_couleur.grid(row=0, column=4, padx=5, pady=5)
        
        self.btn_ajouter = ttk.Button(add_frame, text="Ajouter", 
                                     command=self.ajouter_categorie)
        self.btn_ajouter.grid(row=0, column=5, padx=5, pady=5)
    
    def toggle_plage_complete(self):
        etat = 'disabled' if self.plage_complete_var.get() else 'normal'
        self.entry_debut.configure(state=etat)
        self.entry_fin.configure(state=etat)
    
    def selectionner_tous_jours(self):
        for var in self.jours_vars.items():
            var[1].set(True)
    
    def selectionner_semaine(self):
        jours_semaine = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi"]
        for jour, var in self.jours_vars.items():
            var.set(jour in jours_semaine)
    
    def selectionner_weekend(self):
        jours_weekend = ["Samedi", "Dimanche"]
        for jour, var in self.jours_vars.items():
            var.set(jour in jours_weekend)
    
    def choisir_couleur(self):
        couleur = colorchooser.askcolor(title="Choisir une couleur", 
                                       initialcolor=self.couleur_var.get())
        if couleur[1]:  # couleur[1] contient le code hex
            self.couleur_var.set(couleur[1])
            self.couleur_preview.config(bg=couleur[1])
    
    def ajouter_categorie(self):
        nom = self.nom_categorie_var.get().strip()
        couleur = self.couleur_var.get()
        
        if not nom:
            messagebox.showwarning("Attention", "Veuillez entrer un nom pour la catégorie.")
            return
        
        if couleur == "#FFFFFF":
            messagebox.showwarning("Attention", "Veuillez choisir une couleur.")
            return
        
        # Vérifier si le nom existe déjà
        for cat in self.categories:
            if cat["nom"].lower() == nom.lower():
                messagebox.showwarning("Attention", "Une catégorie avec ce nom existe déjà.")
                return
        
        # Ajouter à la liste
        self.categories.append({"nom": nom, "couleur": couleur})
        
        # Mettre à jour le Treeview
        self.tree.insert('', 'end', values=(nom, couleur))
        
        # Réinitialiser les champs
        self.nom_categorie_var.set("")
        self.couleur_var.set("#FFFFFF")
        self.couleur_preview.config(bg="#FFFFFF")
        
        messagebox.showinfo("Succès", f"Catégorie '{nom}' ajoutée avec succès!")
    
    def supprimer_categorie(self):
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Attention", "Veuillez sélectionner une catégorie à supprimer.")
            return
        
        # Demander confirmation
        for item in selection:
            values = self.tree.item(item)['values']
            nom = values[0]
            if not messagebox.askyesno("Confirmation", f"Voulez-vous vraiment supprimer la catégorie '{nom}'?"):
                continue
            
            # Supprimer de la liste des catégories
            self.categories = [cat for cat in self.categories if cat["nom"] != nom]
            # Supprimer du Treeview
            self.tree.delete(item)
    
    def charger_parametres(self, intervalle, heure_debut, heure_fin, jours_semaine, plage_complete, categories):
        self.intervalle_var.set(intervalle)
        self.heure_debut_var.set(heure_debut)
        self.heure_fin_var.set(heure_fin)
        self.plage_complete_var.set(plage_complete)
        
        # Jours
        for jour, var in self.jours_vars.items():
            var.set(jour in jours_semaine)
        
        # Catégories
        self.categories = categories.copy()
        # Nettoyer le Treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        # Ajouter les catégories
        for cat in categories:
            self.tree.insert('', 'end', values=(cat["nom"], cat["couleur"]))
        
        # Mettre à jour l'état des champs d'heures
        self.toggle_plage_complete()
    
    def get_parametres(self):
        try:
            intervalle = self.intervalle_var.get()
            
            if intervalle < 5 or intervalle > 240:
                messagebox.showerror("Erreur", "L'intervalle doit être entre 5 et 240 minutes")
                return None
            
            # Heures
            heure_debut = None
            heure_fin = None
            
            if not self.plage_complete_var.get():
                try:
                    heure_debut = time.fromisoformat(self.heure_debut_var.get())
                    heure_fin = time.fromisoformat(self.heure_fin_var.get())
                    
                    if heure_debut >= heure_fin:
                        messagebox.showerror("Erreur", "L'heure de début doit être avant l'heure de fin")
                        return None
                except ValueError:
                    messagebox.showerror("Erreur", "Format d'heure invalide. Utilisez HH:MM (ex: 08:30)")
                    return None
            else:
                heure_debut = time(0, 0)
                heure_fin = time(23, 59)
            
            # Jours sélectionnés
            jours_selectionnes = [jour for jour, var in self.jours_vars.items() if var.get()]
            
            if not jours_selectionnes:
                messagebox.showerror("Erreur", "Sélectionnez au moins un jour")
                return None
            
            return {
                "intervalle": intervalle,
                "heure_debut": heure_debut,
                "heure_fin": heure_fin,
                "jours_semaine": jours_selectionnes,
                "plage_complete": self.plage_complete_var.get(),
                "categories": self.categories
            }
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur inattendue: {str(e)}")
            return None
    
    def appliquer(self):
        parametres = self.get_parametres()
        if parametres:
            self.result = parametres
            return True
        return False
    
    def ok(self):
        if self.appliquer():
            self.window.destroy()
    
    def annuler(self):
        self.result = None
        self.window.destroy()
    
    def show(self):
        self.window.wait_window()
        return self.result

class EmploiDuTempsView:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Gestion d'Emploi du Temps - Professional Edition")
        self.root.geometry("1400x800")
        
        # Variables pour les couleurs
        self.couleur_selectionnee = tk.StringVar(value="#FFFFFF")
        
        # Dictionnaires pour stocker les widgets
        self.entries: Dict[str, Dict[str, tk.Text]] = {}
        self.frames: Dict[str, Dict[str, tk.Frame]] = {} # Pour bordure selection
        self.colors: Dict[str, Dict[str, str]] = {}
        
        # Gestion de la sélection multiple
        self.cellules_selectionnees = set() # Set of tuples (jour, creneau)
        
        # Variables pour les statistiques
        self.stats_var = tk.StringVar(value="Prêt")
        
        # Liste des boutons de couleur
        self.boutons_couleur = {}
        
        # Liste des catégories par défaut
        self.categories_par_defaut = [
            {"nom": "Travail", "couleur": "#E3F2FD"},
            {"nom": "Réunion", "couleur": "#E8F5E9"},
            {"nom": "Pause", "couleur": "#FFF3E0"},
            {"nom": "Personnel", "couleur": "#F3E5F5"},
            {"nom": "Formation", "couleur": "#FFF9C4"},
            {"nom": "Autre", "couleur": "#F5F5F5"}
        ]
        
        # Références aux widgets
        self.btn_couleur_perso = None
        self.btn_appliquer_couleur = None
        self.apercu_couleur = None
        self.couleur_frame = None
        
        # Créer les widgets
        self.creer_menu()
        self.creer_widgets()
        
    def creer_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # Menu Fichier
        menu_fichier = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Fichier", menu=menu_fichier)
        self.menu_fichier = menu_fichier
        
        # Menu Edition
        menu_edition = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Édition", menu=menu_edition)
        self.menu_edition = menu_edition
        
        # Menu Affichage
        menu_affichage = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Affichage", menu=menu_affichage)
        self.menu_affichage = menu_affichage

        # Menu Aide
        menu_aide = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Aide", menu=menu_aide)
        self.menu_aide = menu_aide
    
    def ajouter_commandes_menu(self, commandes: Dict[str, Dict[str, Callable]]):
        # Nettoyer les menus existants
        self.menu_fichier.delete(0, tk.END)
        self.menu_edition.delete(0, tk.END)
        self.menu_affichage.delete(0, tk.END)
        self.menu_aide.delete(0, tk.END)
        
        # Commandes Fichier
        if 'fichier' in commandes:
            for label, command in commandes['fichier'].items():
                self.menu_fichier.add_command(label=label, command=command)
        
        # Commandes Edition
        if 'edition' in commandes:
            for label, command in commandes['edition'].items():
                self.menu_edition.add_command(label=label, command=command)
        
        # Commandes Affichage
        if 'affichage' in commandes:
            for label, command in commandes['affichage'].items():
                self.menu_affichage.add_command(label=label, command=command)
        
        # Commandes Aide
        if 'aide' in commandes:
            for label, command in commandes['aide'].items():
                self.menu_aide.add_command(label=label, command=command)
    
    def creer_widgets(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="5")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Barre d'outils supérieure
        toolbar = ttk.Frame(main_frame)
        toolbar.pack(fill=tk.X, pady=(0, 5))
        
        # Bouton Paramètres
        self.btn_parametres = ttk.Button(toolbar, text="Paramètres")
        self.btn_parametres.pack(side=tk.LEFT, padx=2)
        
        # Bouton Sauvegarder
        self.btn_sauvegarder = ttk.Button(toolbar, text="Sauvegarder")
        self.btn_sauvegarder.pack(side=tk.LEFT, padx=2)
        
        # Bouton Actualiser
        self.btn_charger = ttk.Button(toolbar, text="Actualiser")
        self.btn_charger.pack(side=tk.LEFT, padx=2)
        
        # Bouton Export
        self.btn_export = ttk.Button(toolbar, text="Exporter CSV")
        self.btn_export.pack(side=tk.LEFT, padx=2)
        
        # Bouton Réinitialiser
        self.btn_reinit = ttk.Button(toolbar, text="Réinitialiser")
        self.btn_reinit.pack(side=tk.LEFT, padx=2)
        
        # Séparateur
        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, padx=10, fill=tk.Y)
        
        # Panneau des couleurs rapides
        couleur_frame = ttk.LabelFrame(main_frame, text="Couleurs rapides (Sélectionnez des cases puis cliquez sur une couleur)", padding="5")
        couleur_frame.pack(fill=tk.X, pady=(0, 5))
        
        # Créer les boutons de couleur par défaut
        self.couleur_frame = couleur_frame
        
        # D'abord créer les boutons spéciaux
        self.btn_couleur_perso = ttk.Button(couleur_frame, text="Personnalisée...")
        self.btn_couleur_perso.pack(side=tk.LEFT, padx=5)
        
        self.apercu_couleur = tk.Label(couleur_frame, text="#FFFFFF", 
                                      bg="#FFFFFF", relief="solid", bd=1, width=15)
        self.apercu_couleur.pack(side=tk.LEFT, padx=5)
        
        self.btn_appliquer_couleur = ttk.Button(couleur_frame, text="Appliquer aux sélections")
        self.btn_appliquer_couleur.pack(side=tk.LEFT, padx=5)
        
        # Maintenant créer les boutons de couleur
        self.creer_boutons_couleur_par_defaut()
        
        # Réorganiser l'ordre d'affichage
        for btn in self.boutons_couleur.values():
            btn.pack_forget()
            btn.pack(side=tk.LEFT, padx=2, before=self.btn_couleur_perso)
        
        # Info sélection
        ttk.Label(main_frame, text="Astuce: Maintenez Ctrl + Clic pour sélectionner plusieurs cases").pack(anchor=tk.W, padx=5)

        # Frame pour le tableau avec scrollbars
        tableau_container = ttk.Frame(main_frame)
        tableau_container.pack(fill=tk.BOTH, expand=True)
        
        # Création du tableau
        self.creer_tableau(tableau_container)
        
        # Barre de statut
        statusbar = ttk.Frame(main_frame)
        statusbar.pack(fill=tk.X, pady=(5, 0))
        
        ttk.Label(statusbar, textvariable=self.stats_var).pack(side=tk.LEFT, padx=5)
        ttk.Label(statusbar, text="© Emploi du Temps v1.0.0").pack(side=tk.RIGHT, padx=5)
    
    def creer_boutons_couleur_par_defaut(self):
        # Supprimer les anciens boutons si existants
        for nom in list(self.boutons_couleur.keys()):
            self.boutons_couleur[nom].destroy()
            del self.boutons_couleur[nom]
        
        # Créer les boutons de couleur par défaut
        for cat in self.categories_par_defaut:
            nom = cat["nom"]
            couleur = cat["couleur"]
            
            btn = tk.Button(self.couleur_frame, bg=couleur, text=nom,
                           relief="raised", bd=1, width=12, height=1,
                           font=("Arial", 9), cursor="hand2")
            self.boutons_couleur[nom] = btn
    
    def mettre_a_jour_boutons_couleur(self, categories: List[Dict[str, str]]):
        # Supprimer les anciens boutons
        for nom in list(self.boutons_couleur.keys()):
            self.boutons_couleur[nom].destroy()
            del self.boutons_couleur[nom]
        
        # Recréer les boutons avec les catégories
        for cat in categories:
            nom = cat["nom"]
            couleur = cat["couleur"]
            
            btn = tk.Button(self.couleur_frame, bg=couleur, text=nom,
                           relief="raised", bd=1, width=12, height=1,
                           font=("Arial", 9), cursor="hand2")
            btn.pack(side=tk.LEFT, padx=2, before=self.btn_couleur_perso)
            self.boutons_couleur[nom] = btn
    
    def creer_tableau(self, parent):
        # Canvas et scrollbars
        self.canvas = tk.Canvas(parent, borderwidth=0, bg="white", highlightthickness=0)
        scrollbar_y = ttk.Scrollbar(parent, orient="vertical", command=self.canvas.yview)
        scrollbar_x = ttk.Scrollbar(parent, orient="horizontal", command=self.canvas.xview)
        
        self.tableau_frame = ttk.Frame(self.canvas)
        
        self.canvas.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)
        
        # Placement
        scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)
        scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Fenêtre dans le canvas
        self.window_id = self.canvas.create_window((0, 0), window=self.tableau_frame, anchor="nw")
        
        # Configuration des événements
        self.tableau_frame.bind("<Configure>", self._on_frame_configure)
        self.canvas.bind("<Configure>", self._on_canvas_configure)
        
        # Bind la molette de la souris
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind_all("<Shift-MouseWheel>", self._on_shift_mousewheel)
    
    def _on_frame_configure(self, event=None):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
    
    def _on_canvas_configure(self, event):
        self.canvas.itemconfig(self.window_id, width=event.width)
    
    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    def _on_shift_mousewheel(self, event):
        self.canvas.xview_scroll(int(-1*(event.delta/120)), "units")
    
    def afficher_tableau(self, jours: List[str], creneaux: List[str]):
        # Nettoyer le tableau
        for widget in self.tableau_frame.winfo_children():
            widget.destroy()
        
        # Reset sélection
        self.cellules_selectionnees.clear()
        
        if not jours or not creneaux:
            self.stats_var.set("Aucune donnée à afficher")
            return
        
        # Réinitialiser les dictionnaires
        self.entries = {}
        self.frames = {}
        self.colors = {}
        
        # Configuration de la grille
        for i in range(len(jours) + 1):
            self.tableau_frame.columnconfigure(i, weight=1, minsize=150)
        
        # En-tête des heures (première colonne)
        header_time = tk.Label(self.tableau_frame, text="HEURES", borderwidth=2,
                               relief="solid", padx=10, pady=5, anchor="center",
                               font=("Arial", 10, "bold"), bg="#f0f0f0")
        header_time.grid(row=0, column=0, sticky="nsew")
        
        # En-tête des jours
        for i, jour in enumerate(jours, 1):
            header = tk.Label(self.tableau_frame, text=jour.upper(), borderwidth=2,
                              relief="solid", padx=10, pady=5, anchor="center",
                              font=("Arial", 10, "bold"), bg="#f0f0f0")
            header.grid(row=0, column=i, sticky="nsew")
        
        # Contenu du tableau
        for row, creneau in enumerate(creneaux, 1):
            # Label de l'heure (première colonne)
            time_label = tk.Label(self.tableau_frame, text=creneau, borderwidth=1,
                                  relief="solid", padx=5, pady=2, anchor="center",
                                  bg="#f8f8f8")
            time_label.grid(row=row, column=0, sticky="nsew")
            
            # Cases pour chaque jour
            for col, jour in enumerate(jours, 1):
                # Frame pour contenir le Text (et faire la bordure de sélection)
                cell_frame = tk.Frame(self.tableau_frame, borderwidth=1, relief="solid", bg="white")
                cell_frame.grid(row=row, column=col, sticky="nsew", padx=1, pady=1)
                cell_frame.grid_propagate(False)
                
                # Widget Text pour l'activité
                text_widget = tk.Text(cell_frame, height=3, width=15,
                                     borderwidth=0, wrap="word", font=("Arial", 9),
                                     relief="flat", highlightthickness=0)
                text_widget.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
                
                # Binding pour la sélection
                text_widget.bind("<Button-1>", lambda e, j=jour, c=creneau: self.clic_cellule(e, j, c))
                text_widget.bind("<Control-Button-1>", lambda e, j=jour, c=creneau: self.ctrl_clic_cellule(e, j, c))
                
                # Stocker la référence
                if jour not in self.entries:
                    self.entries[jour] = {}
                    self.frames[jour] = {}
                    self.colors[jour] = {}
                
                self.entries[jour][creneau] = text_widget
                self.frames[jour][creneau] = cell_frame
                self.colors[jour][creneau] = "#FFFFFF"
        
        # Mettre à jour les statistiques
        total_cases = len(jours) * len(creneaux)
        self.stats_var.set(f"{len(jours)} jours × {len(creneaux)} créneaux = {total_cases} cases")
        
        # Forcer la mise à jour du scrollregion
        self._on_frame_configure()

    def clic_cellule(self, event, jour, creneau):
        # Si Ctrl n'est pas appuyé, on efface les autres sélections, sauf si on clique sur une déjà sélectionnée pour éditer
        # Pour simplifier l'édition, un clic simple ne fait que focus le widget, 
        # mais on peut aussi l'enregistrer comme "dernière cellule active"
        
        # Focus est géré par tk par défaut. On met à jour la sélection visuelle.
        if (jour, creneau) not in self.cellules_selectionnees:
             self.vider_selection()
             self.ajouter_selection(jour, creneau)
        else:
             # Déjà sélectionné, on ne fait rien (permet d'éditer le texte)
             pass

    def ctrl_clic_cellule(self, event, jour, creneau):
        # Toggle sélection
        if (jour, creneau) in self.cellules_selectionnees:
            self.retirer_selection(jour, creneau)
        else:
            self.ajouter_selection(jour, creneau)
        
        # Empêcher le focus complet de supprimer la sélection visuelle (un peu hacky)
        return "break"

    def ajouter_selection(self, jour, creneau):
        self.cellules_selectionnees.add((jour, creneau))
        if jour in self.frames and creneau in self.frames[jour]:
            # Bordure bleue pour indiquer la sélection
            self.frames[jour][creneau].config(bg="#2196F3", padx=3, pady=3) 

    def retirer_selection(self, jour, creneau):
        if (jour, creneau) in self.cellules_selectionnees:
            self.cellules_selectionnees.remove((jour, creneau))
            if jour in self.frames and creneau in self.frames[jour]:
                # Retour bordure normale (blanche ou grise selon le thème, ici white pour frame container)
                self.frames[jour][creneau].config(bg="white", padx=1, pady=1)

    def vider_selection(self):
        to_remove = list(self.cellules_selectionnees)
        for jour, creneau in to_remove:
            self.retirer_selection(jour, creneau)
    
    def get_valeur_case(self, jour: str, creneau: str) -> str:
        if jour in self.entries and creneau in self.entries[jour]:
            return self.entries[jour][creneau].get("1.0", "end-1c").strip()
        return ""
    
    def set_valeur_case(self, jour: str, creneau: str, valeur: str):
        if jour in self.entries and creneau in self.entries[jour]:
            text_widget = self.entries[jour][creneau]
            text_widget.delete("1.0", "end")
            if valeur:
                text_widget.insert("1.0", valeur)
    
    def set_couleur_case(self, jour: str, creneau: str, couleur: str):
        if jour in self.entries and creneau in self.entries[jour]:
            text_widget = self.entries[jour][creneau]
            text_widget.config(bg=couleur)
            self.colors[jour][creneau] = couleur
    
    def get_couleur_case(self, jour: str, creneau: str) -> str:
        if jour in self.colors and creneau in self.colors[jour]:
            return self.colors[jour][creneau]
        return "#FFFFFF"
    
    def choisir_couleur(self) -> Optional[str]:
        couleur = colorchooser.askcolor(title="Choisir une couleur", initialcolor=self.couleur_selectionnee.get())
        if couleur and couleur[1]:
            self.set_couleur_apercu(couleur[1])
            return couleur[1]
        return None
    
    def set_couleur_apercu(self, couleur: str):
        self.couleur_selectionnee.set(couleur)
        self.apercu_couleur.config(bg=couleur, text=couleur)
    
    def afficher_erreur(self, message: str):
        messagebox.showerror("Erreur", message)
    
    def afficher_info(self, message: str):
        messagebox.showinfo("Information", message)
    
    def demander_confirmation(self, message: str) -> bool:
        return messagebox.askyesno("Confirmation", message)
    
    def demander_fichier_export(self) -> Optional[str]:
        return filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("Fichiers CSV", "*.csv"), ("Tous les fichiers", "*.*")],
            title="Exporter l'emploi du temps"
        )
    
    def ouvrir_parametres(self) -> ParametresWindow:
        return ParametresWindow(self.root)
    
    def ouvrir_a_propos(self):
        AProposWindow(self.root)
    
    def configurer_commandes_couleurs(self, commandes: Dict[str, Callable]):
        for nom, btn in self.boutons_couleur.items():
            if nom in commandes:
                btn.config(command=commandes[nom])
    
    def configurer_commandes_boutons(self, commandes: Dict[str, Callable]):
        if 'parametres' in commandes:
            self.btn_parametres.config(command=commandes['parametres'])
        if 'sauvegarder' in commandes:
            self.btn_sauvegarder.config(command=commandes['sauvegarder'])
        if 'actualiser' in commandes:
            self.btn_charger.config(command=commandes['actualiser'])
        if 'exporter' in commandes:
            self.btn_export.config(command=commandes['exporter'])
        if 'reinitialiser' in commandes:
            self.btn_reinit.config(command=commandes['reinitialiser'])
        if 'couleur_perso' in commandes:
            self.btn_couleur_perso.config(command=commandes['couleur_perso'])
        if 'appliquer_couleur' in commandes:
            self.btn_appliquer_couleur.config(command=commandes['appliquer_couleur'])