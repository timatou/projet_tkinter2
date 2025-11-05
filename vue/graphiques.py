import tkinter as tk
from tkinter import ttk
import math


class GraphiquesRepas(ttk.Frame):

    # Gère l'affichage des graphiques de répartition des catégories

    def __init__(self, parent):

        super().__init__(parent)

        # Dictionnaire pour stocker les widgets de graphiques
        self.graphiques = {}

        # Dictionnaire des couleurs par catégorie
        self.couleurs = {
            "Entrée": "#FF5733",
            "Plat": "#33FF57",
            "Dessert": "#5733FF",
            "Boisson": "#33B5FF",
            "Apéritif": "#FFD733",
        }

        # Couleurs alternatives pour les catégories non définies
        self.couleurs_alternatives = [
            "#8B008B",
            "#006400",
            "#800000",
            "#483D8B",
            "#2F4F4F",
        ]

        self._creer_widgets()

    def _creer_widgets(self):
        """Crée les widgets des graphiques"""
        # Frame avec bordure pour les graphiques
        graphiques_frame = ttk.LabelFrame(self, text="Répartition des catégories")
        graphiques_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Frame pour le diagramme circulaire
        self.camembert_frame = ttk.Frame(graphiques_frame)
        self.camembert_frame.pack(
            side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10
        )

        # Canvas pour le diagramme circulaire
        self.camembert_canvas = tk.Canvas(
            self.camembert_frame, width=200, height=200, bg="white"
        )
        self.camembert_canvas.pack(fill=tk.BOTH, expand=True)

        # Frame pour la légende
        self.legende_frame = ttk.Frame(graphiques_frame)
        self.legende_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)

    def mettre_a_jour(self, categories, totaux):

        # Effacer le canvas et la légende
        self.camembert_canvas.delete("all")
        for widget in self.legende_frame.winfo_children():
            widget.destroy()

        # Calculer le total général
        total_general = sum(totaux.values())

        # Si aucun élément, afficher un message
        if total_general == 0:
            self.camembert_canvas.create_text(
                100, 100, text="Aucune donnée à afficher", font=("Arial", 12)
            )
            return

        # Dessiner le diagramme circulaire
        centre_x, centre_y = 100, 100
        rayon = 80
        angle_debut = 0

        # Pour chaque catégorie avec une valeur > 0
        index_couleur = 0
        for nom_categorie, total in totaux.items():
            if total > 0:
                # Calcul de l'angle
                angle_fin = angle_debut + (total / total_general) * 360

                # Détermination de la couleur
                if nom_categorie in self.couleurs:
                    couleur = self.couleurs[nom_categorie]
                else:
                    couleur = self.couleurs_alternatives[
                        index_couleur % len(self.couleurs_alternatives)
                    ]
                    index_couleur += 1

                # Dessin du secteur
                self.camembert_canvas.create_arc(
                    centre_x - rayon,
                    centre_y - rayon,
                    centre_x + rayon,
                    centre_y + rayon,
                    start=angle_debut,
                    extent=(angle_fin - angle_debut),
                    fill=couleur,
                    outline="white",
                    width=1,
                )

                # Mise à jour de l'angle de début pour le prochain secteur
                angle_debut = angle_fin

                # Ajout à la légende
                legende_item = ttk.Frame(self.legende_frame)
                legende_item.pack(fill=tk.X, padx=2, pady=2)

                # Carré de couleur
                canvas = tk.Canvas(
                    legende_item,
                    width=15,
                    height=15,
                    bg=couleur,
                    bd=1,
                    relief=tk.RAISED,
                )
                canvas.pack(side=tk.LEFT, padx=2)

                # Texte de la légende
                pourcentage = (total / total_general) * 100
                ttk.Label(
                    legende_item, text=f"{nom_categorie}: {total} ({pourcentage:.1f}%)"
                ).pack(side=tk.LEFT, padx=2)

        # Affichage du total général
        ttk.Label(self.legende_frame, text=f"Total: {total_general}").pack(pady=10)
