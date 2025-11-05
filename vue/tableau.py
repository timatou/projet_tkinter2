import tkinter as tk
from tkinter import ttk


class TableauParticipants(ttk.Frame):

    def __init__(self, parent, callback_modifier=None, callback_supprimer=None):

        super().__init__(parent)
        self.callback_modifier = callback_modifier
        self.callback_supprimer = callback_supprimer

        self._creer_widgets()

    def _creer_widgets(self):
        # Frame avec bordure pour le tableau
        tableau_frame = ttk.LabelFrame(self, text="Liste des participants")
        tableau_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Création du Treeview
        colonnes = ("nom", "prenom", "categorie", "quantite")
        self.tableau = ttk.Treeview(tableau_frame, columns=colonnes, show="headings")

        # Configuration des en-têtes
        self.tableau.heading("nom", text="Nom")
        self.tableau.heading("prenom", text="Prénom")
        self.tableau.heading("categorie", text="Catégorie")
        self.tableau.heading("quantite", text="Quantité")

        # Configuration des colonnes
        self.tableau.column("nom", width=150)
        self.tableau.column("prenom", width=150)
        self.tableau.column("categorie", width=100)
        self.tableau.column("quantite", width=80)

        # Ajout des barres de défilement
        scrollbar_y = ttk.Scrollbar(
            tableau_frame, orient=tk.VERTICAL, command=self.tableau.yview
        )
        self.tableau.configure(yscrollcommand=scrollbar_y.set)

        # Placement des widgets
        self.tableau.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)

        # Création du menu contextuel
        self.menu_contextuel = tk.Menu(self, tearoff=0)
        self.menu_contextuel.add_command(
            label="Modifier", command=self.modifier_selection
        )
        self.menu_contextuel.add_command(
            label="Supprimer", command=self.supprimer_selection
        )

        # Liaison des événements
        self.tableau.bind("<Button-3>", self.afficher_menu_contextuel)
        self.tableau.bind("<Double-1>", lambda e: self.modifier_selection())

    def mettre_a_jour(self, participants):

        # Suppression des éléments existants
        for item in self.tableau.get_children():
            self.tableau.delete(item)

        # Ajout des nouveaux éléments
        for i, participant in enumerate(participants):
            self.tableau.insert(
                "",
                tk.END,
                values=(
                    participant.nom,
                    participant.prenom,
                    participant.categorie if participant.categorie else "Non défini",
                    participant.quantite,
                ),
                iid=str(i),
            )

    def afficher_menu_contextuel(self, event):
        """Affiche le menu contextuel lors d'un clic droit"""
        # Sélection de l'élément sous le curseur
        item = self.tableau.identify_row(event.y)
        if item:
            self.tableau.selection_set(item)
            self.menu_contextuel.post(event.x_root, event.y_root)

    def obtenir_selection(self):

        selection = self.tableau.selection()
        if selection:
            return int(selection[0])
        return None

    def modifier_selection(self):
        """Appelle le callback de modification pour l'élément sélectionné"""
        index = self.obtenir_selection()
        if index is not None and self.callback_modifier:
            self.callback_modifier(index)

    def supprimer_selection(self):
        """Appelle le callback de suppression pour l'élément sélectionné"""
        index = self.obtenir_selection()
        if index is not None and self.callback_supprimer:
            self.callback_supprimer(index)
