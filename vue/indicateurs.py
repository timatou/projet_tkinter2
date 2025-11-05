import tkinter as tk
from tkinter import ttk


class IndicateursEtat(ttk.Frame):

    # Gère l'affichage des indicateurs d'état des catégories

    def __init__(self, parent):

        super().__init__(parent)

        # Dictionnaire pour stocker les widgets d'indicateurs par catégorie
        self.indicateurs = {}

        # Dictionnaire des couleurs par statut
        self.couleurs = {
            "critique": "#FF0000",
            "insuffisant": "#FFA500",
            "suffisant": "#FFFF00",
            "optimal": "#00FF00",
        }

        self._creer_widgets()

    def _creer_widgets(self):

        # Frame avec bordure pour les indicateurs
        indicateurs_frame = ttk.LabelFrame(self, text="État des catégories")
        indicateurs_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Frame pour le statut général
        statut_frame = ttk.Frame(indicateurs_frame)
        statut_frame.pack(fill=tk.X, padx=5, pady=5)

        ttk.Label(statut_frame, text="Statut du repas:").pack(side=tk.LEFT, padx=5)
        self.statut_label = ttk.Label(statut_frame, text="")
        self.statut_label.pack(side=tk.LEFT, padx=5)

        # Frame pour la légende
        legende_frame = ttk.Frame(indicateurs_frame)
        legende_frame.pack(fill=tk.X, padx=5, pady=5)

        ttk.Label(legende_frame, text="Légende:").pack(side=tk.LEFT, padx=5)

        for statut, couleur in self.couleurs.items():
            canvas = tk.Canvas(
                legende_frame, width=15, height=15, bg=couleur, bd=1, relief=tk.RAISED
            )
            canvas.pack(side=tk.LEFT, padx=2)
            ttk.Label(legende_frame, text=statut.capitalize()).pack(
                side=tk.LEFT, padx=2
            )

        # Séparateur
        ttk.Separator(indicateurs_frame, orient=tk.HORIZONTAL).pack(
            fill=tk.X, padx=5, pady=5
        )

        # Conteneur pour les indicateurs de catégories
        self.indicateurs_container = ttk.Frame(indicateurs_frame)
        self.indicateurs_container.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

    def mettre_a_jour(self, categories, totaux, statuts, repas_equilibre):

        # Mise à jour du statut général
        if repas_equilibre:
            self.statut_label.config(text="ÉQUILIBRÉ", foreground="green")
        else:
            self.statut_label.config(text="NON ÉQUILIBRÉ", foreground="red")

        # Suppression des indicateurs existants
        for widget in self.indicateurs_container.winfo_children():
            widget.destroy()
        self.indicateurs.clear()

        # Création des indicateurs pour chaque catégorie
        for i, (nom_categorie, categorie) in enumerate(categories.items()):
            frame = ttk.Frame(self.indicateurs_container)
            frame.pack(fill=tk.X, padx=5, pady=2)

            # Nom de la catégorie
            ttk.Label(frame, text=f"{nom_categorie}:").pack(side=tk.LEFT, padx=5)

            # Quantité actuelle
            total = totaux.get(nom_categorie, 0)
            ttk.Label(frame, text=f"{total}/{categorie.seuil_optimal}").pack(
                side=tk.LEFT, padx=5
            )

            # Indicateur visuel
            statut = statuts.get(nom_categorie, "critique")
            couleur = self.couleurs.get(statut, "#CCCCCC")

            canvas = tk.Canvas(
                frame, width=100, height=20, bg="#EEEEEE", bd=1, relief=tk.SUNKEN
            )
            canvas.pack(side=tk.LEFT, padx=5)

            # Calcul du remplissage en fonction de l'optimal
            if categorie.seuil_optimal > 0:
                ratio = min(1.0, total / categorie.seuil_optimal)
                largeur = int(100 * ratio)
                canvas.create_rectangle(0, 0, largeur, 20, fill=couleur, outline="")

            # Message de conseil
            message = self._generer_message_conseil(statut)
            ttk.Label(frame, text=message).pack(side=tk.LEFT, padx=5)

            # Stockage de l'indicateur
            self.indicateurs[nom_categorie] = canvas

    def _generer_message_conseil(self, statut):

        if statut == "critique":
            return "Urgent! Besoin de contributions"
        elif statut == "insuffisant":
            return "Plus de contributions nécessaires"
        elif statut == "suffisant":
            return "Quantité acceptable"
        elif statut == "optimal":
            return "Parfait!"
        else:
            return ""
