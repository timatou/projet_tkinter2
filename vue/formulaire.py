import tkinter as tk
from tkinter import ttk, messagebox


class FormulaireParticipant(ttk.Frame):

    # Gère le formulaire d'ajout et de modification des participants

    def __init__(self, parent, categories, callback_ajouter=None):

        super().__init__(parent)
        self.categories = categories
        self.callback_ajouter = callback_ajouter
        self.participant_a_modifier = None
        self.index_modification = None

        self._creer_widgets()

    def _creer_widgets(self):
        # Crée les widgets du formulaire
        # Frame avec bordure pour le formulaire
        formulaire_frame = ttk.LabelFrame(self, text="Ajouter un participant")
        formulaire_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Champs pour le nom
        ttk.Label(formulaire_frame, text="Nom :").grid(
            row=0, column=0, sticky=tk.W, padx=5, pady=5
        )
        self.nom_var = tk.StringVar()
        ttk.Entry(formulaire_frame, textvariable=self.nom_var).grid(
            row=0, column=1, sticky=tk.EW, padx=5, pady=5
        )

        # Champs pour le prénom
        ttk.Label(formulaire_frame, text="Prénom :").grid(
            row=1, column=0, sticky=tk.W, padx=5, pady=5
        )
        self.prenom_var = tk.StringVar()
        ttk.Entry(formulaire_frame, textvariable=self.prenom_var).grid(
            row=1, column=1, sticky=tk.EW, padx=5, pady=5
        )

        # Liste déroulante pour la catégorie
        ttk.Label(formulaire_frame, text="Catégorie :").grid(
            row=2, column=0, sticky=tk.W, padx=5, pady=5
        )
        self.categorie_var = tk.StringVar()
        self.categorie_combobox = ttk.Combobox(
            formulaire_frame, textvariable=self.categorie_var
        )
        self.categorie_combobox.grid(row=2, column=1, sticky=tk.EW, padx=5, pady=5)
        self.mettre_a_jour_categories()

        # Spinner pour la quantité
        ttk.Label(formulaire_frame, text="Quantité :").grid(
            row=3, column=0, sticky=tk.W, padx=5, pady=5
        )
        self.quantite_var = tk.IntVar(value=1)
        ttk.Spinbox(
            formulaire_frame, from_=1, to=20, textvariable=self.quantite_var
        ).grid(row=3, column=1, sticky=tk.EW, padx=5, pady=5)

        # Boutons
        boutons_frame = ttk.Frame(formulaire_frame)
        boutons_frame.grid(row=4, column=0, columnspan=2, pady=10)

        self.bouton_ajouter = ttk.Button(
            boutons_frame, text="Ajouter", command=self.ajouter_participant
        )
        self.bouton_ajouter.pack(side=tk.LEFT, padx=5)

        self.bouton_annuler = ttk.Button(
            boutons_frame, text="Annuler", command=self.annuler
        )
        self.bouton_annuler.pack(side=tk.LEFT, padx=5)
        self.bouton_annuler.config(state=tk.DISABLED)

        # Configuration du grid
        formulaire_frame.columnconfigure(1, weight=1)

    def mettre_a_jour_categories(self):
        """Met à jour la liste des catégories dans le combobox"""
        noms_categories = list(self.categories.keys())
        self.categorie_combobox["values"] = noms_categories
        if noms_categories:
            self.categorie_combobox.current(0)

    def ajouter_participant(self):
        """Ajoute ou modifie un participant"""
        nom = self.nom_var.get().strip()
        prenom = self.prenom_var.get().strip()
        categorie = self.categorie_var.get()
        quantite = self.quantite_var.get()

        # Validation
        if not nom or not prenom:
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs")
            return

        if self.participant_a_modifier is not None:
            # Mode modification
            if self.callback_ajouter:
                self.callback_ajouter(
                    self.index_modification, nom, prenom, categorie, quantite
                )
            self.reinitialiser()
        else:
            # Mode ajout
            if self.callback_ajouter:
                self.callback_ajouter(None, nom, prenom, categorie, quantite)
            self.reinitialiser()

    def modifier_participant(self, index, participant):

        self.participant_a_modifier = participant
        self.index_modification = index

        # Remplir le formulaire avec les données du participant
        self.nom_var.set(participant.nom)
        self.prenom_var.set(participant.prenom)
        if participant.categorie in self.categories:
            self.categorie_var.set(participant.categorie)
        self.quantite_var.set(participant.quantite)

        # Changer le texte du bouton
        self.bouton_ajouter.config(text="Modifier")
        self.bouton_annuler.config(state=tk.NORMAL)

    def annuler(self):
        """Annule la modification en cours"""
        self.reinitialiser()

    def reinitialiser(self):
        """Réinitialise le formulaire"""
        self.nom_var.set("")
        self.prenom_var.set("")
        if self.categorie_combobox["values"]:
            self.categorie_combobox.current(0)
        self.quantite_var.set(1)

        self.participant_a_modifier = None
        self.index_modification = None

        self.bouton_ajouter.config(text="Ajouter")
        self.bouton_annuler.config(state=tk.DISABLED)
