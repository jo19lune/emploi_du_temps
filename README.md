# Gestion d'Emploi du Temps (v1.0.0)

Une application de bureau développée en Python (Tkinter) permettant de créer, gérer et visualiser un emploi du temps hebdomadaire interactif avec un système de code couleur.

## 🚀 Fonctionnalités

### Gestion Hebdomadaire

- Affichage d'une grille interactive pour les jours de la semaine
- Visualisation claire des plannings avec possibilité d'édition directe

### Personnalisation Complète

- Définition des heures de début et de fin
- Ajustement de l'intervalle des créneaux (ex: 30 min, 60 min)
- Choix des jours à afficher (Semaine, Week-end, ou jours spécifiques)

### Code Couleur & Catégories

- Catégories par défaut (Travail, Réunion, Pause, etc.)
- Création de catégories personnalisées avec choix de couleurs
- Mode "Pinceau" : Sélectionnez une couleur et cliquez sur les cases

### Sélection Multiple & Édition Rapide

- Utilisez Ctrl + Clic pour sélectionner plusieurs cellules
- Appliquez une couleur simultanément à toutes les cellules sélectionnées

### Persistance des Données

- Sauvegarde automatique dans le dossier utilisateur
- Structure JSON robuste pour la sauvegarde des données

### Export

- Exportation des données au format CSV compatible Excel

### Architecture

- Conception modulaire MVC (Modèle-Vue-Contrôleur) pour une maintenance facile

## 📋 Prérequis

- **Python 3.x** installé sur votre machine
- **Bibliothèque Tkinter** (généralement incluse avec l'installation standard de Python)

## 🛠️ Installation et Lancement

### Étape 1 : Téléchargement

Cloner ou télécharger les fichiers du projet dans un dossier.

### Étape 2 : Vérification des fichiers

Assurez-vous d'avoir les 5 fichiers suivants dans le même répertoire :

```text
main.py
controller.py
model.py
view.py
database.py
```

### Étape 3 : Lancement

Lancer l'application via le terminal :

```bash
python main.py
```

## 📖 Guide d'Utilisation

### Édition de base

1. Cliquez simplement sur une case pour saisir du texte (Activité, Note, etc.)
2. La modification est automatiquement sauvegardée

### Utilisation des Couleurs

#### Mode simple

1. Cliquez sur un bouton de couleur (ex: "Travail")
2. Cliquez sur une case dans l'emploi du temps pour la colorier

#### Mode Sélection Multiple

1. Maintenez la touche **Ctrl** enfoncée
2. Cliquez sur plusieurs cases pour les sélectionner (elles seront entourées de bleu)
3. Cliquez sur un bouton de couleur pour appliquer la couleur à toutes les cases sélectionnées

### Paramètres

1. Cliquez sur le bouton **"Paramètres"**
2. Modifiez la plage horaire (00h-23h ou personnalisé)
3. Ajustez l'intervalle de temps (30 min, 60 min, etc.)

**⚠️ Attention** : Changer les paramètres temporels peut réinitialiser la grille visuelle.

### Sauvegarde

- Les données sont sauvegardées automatiquement dans `data.json`
- **Emplacement Windows** : `C:\Users\VotreNom\AppData\Local\GestionEmploiDuTemps\data.json`
- **Export CSV** : Disponible via le menu pour ouvrir dans Excel

## 📂 Structure du Projet (MVC)

L'application suit scrupuleusement le patron de conception **Modèle-Vue-Contrôleur** :

```text
GestionEmploiDuTemps/
├── main.py              # Point d'entrée de l'application
├── controller.py        # Fait le lien entre Modèle et Vue
├── model.py             # Gère la logique métier et les données
├── view.py              # Gère l'interface graphique
└── database.py          # Gère les opérations d'entrée/sortie
```

### Description des fichiers

- **`main.py`** : Initialise les composants et lance la boucle principale
- **`model.py`** : Gère la logique métier (manipulation des heures, des jours, structure de l'emploi du temps)
- **`view.py`** : Gère l'interface graphique (Fenêtres, Widgets, Tableau, Événements souris/clavier)
- **`controller.py`** : Contient la logique de réaction aux actions de l'utilisateur
- **`database.py`** : Gère les opérations de sauvegarde/chargement et export CSV

## 💾 Données

### Fichier de sauvegarde

- Le fichier `data.json` est généré automatiquement au premier lancement
- Format structuré avec les plannings, couleurs et paramètres utilisateur

### Réinitialisation

Si vous souhaitez réinitialiser complètement l'application :

1. Utilisez le menu **Édition > Réinitialiser complètement**
2. **OU** Supprimez manuellement le fichier `data.json`

## 🐛 Dépannage

### Problèmes courants

1. **Application ne démarre pas** : Vérifiez que Python 3.x est installé
2. **Message d'erreur Tkinter** : Réinstallez Python avec l'option "Tcl/Tk"
3. **Données non sauvegardées** : Vérifiez les permissions du dossier `AppData\Local`

## 🔄 Versions futures (Roadmap)

- [ ] Synchronisation cloud
- [ ] Rappels et notifications
- [ ] Interface thème sombre/clair
- [ ] Partage d'emploi du temps
- [ ] Statistiques d'utilisation du temps

## 👤 Auteur

Développé pour la gestion personnelle et professionnelle du temps.

**Version** : 1.0.0  
**Dernière mise à jour** : 12 janvier 2026  
**Licence** : aucun

---

> **Note** : Cette application est conçue pour être simple, intuitive et efficace pour la gestion de votre temps quotidien.
