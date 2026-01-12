import tkinter as tk
from model import EmploiDuTempsModel
from view import EmploiDuTempsView
from controller import EmploiDuTempsController

def main():
    # Créer la fenêtre principale
    root = tk.Tk()
    root.title("Gestion d'Emploi du Temps")
    root.geometry("1200x700")
    
    # Centrer la fenêtre
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    # Créer les composants MVC
    model = EmploiDuTempsModel()
    view = EmploiDuTempsView(root)
    controller = EmploiDuTempsController(model, view)
    
    # Configurer la fermeture propre
    def on_closing():
        if view.demander_confirmation("Voulez-vous sauvegarder avant de quitter?"):
            controller.sauvegarder()
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    
    # Lancer l'application
    controller.run()

if __name__ == "__main__":
    main()