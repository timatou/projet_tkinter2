import tkinter as tk
import os
import sys

# Ajout du répertoire courant au chemin de recherche des modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import du contrôleur de l'application
from controleur import ApplicationOrganisationRepas


def main():

    # Création de la fenêtre principale
    root = tk.Tk()

    # Création de l'application
    app = ApplicationOrganisationRepas(root)

    # Lancement de la boucle principale
    root.mainloop()


if __name__ == "__main__":
    main()
