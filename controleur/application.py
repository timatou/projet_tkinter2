import tkinter as tk
from tkinter import ttk, messagebox

from modele import Participant, OrganisateurRepas
from vue import (
    FormulaireParticipant,
    TableauParticipants,
    IndicateursEtat,
    GraphiquesRepas,
)


class ApplicationOrganisationRepas:

    def __init__(self, root):
        self.root = root
        self.root.title("Organisation de Repas")
        self.root.geometry("900x700")
        self.root.minsize(800, 600)

        # Création du modèle
        self.organisateur = OrganisateurRepas()

        # Configuration du style
        self._configurer_style()

        # Création des widgets
        self._creer_widgets()

        # Mise à jour initiale de l'interface
        self.mettre_a_jour_interface()

    def _configurer_style(self):
        """Configure le style de l'application"""
        style = ttk.Style()

        # Configuration du thème
        if "clam" in style.theme_names():
            style.theme_use("clam")

        # Configuration des styles personnalisés
        style.configure("TFrame", background="#f5f5f5")
        style.configure("TLabel", background="#f5f5f5")
        style.configure("TLabelframe", background="#f5f5f5")
        style.configure(
            "TLabelframe.Label", background="#f5f5f5", font=("Arial", 10, "bold")
        )

    def _creer_widgets(self):
        """Crée les widgets de l'application"""
        # Création du panneau principal
        panneau_principal = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        panneau_principal.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Création du panneau de gauche (formulaire + tableau)
        panneau_gauche = ttk.Frame(panneau_principal)
        panneau_principal.add(panneau_gauche, weight=1)

        # Création du panneau de droite (indicateurs + graphiques)
        panneau_droite = ttk.Frame(panneau_principal)
        panneau_principal.add(panneau_droite, weight=1)

        # Création du panneau pour le formulaire
        self.formulaire = FormulaireParticipant(
            panneau_gauche, self.organisateur.categories, self.gerer_participant
        )
        self.formulaire.pack(fill=tk.X, padx=5, pady=5)

        # Création du panneau pour le tableau
        self.tableau = TableauParticipants(
            panneau_gauche, self.modifier_participant, self.supprimer_participant
        )
        self.tableau.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Création du panneau pour les indicateurs
        self.indicateurs = IndicateursEtat(panneau_droite)
        self.indicateurs.pack(fill=tk.X, padx=5, pady=5)

        # Création du panneau pour les graphiques
        self.graphiques = GraphiquesRepas(panneau_droite)
        self.graphiques.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Création du menu
        self._creer_menu()

    def _creer_menu(self):
        """Crée le menu de l'application"""
        menu_bar = tk.Menu(self.root)

        # Menu Fichier
        menu_fichier = tk.Menu(menu_bar, tearoff=0)
        menu_fichier.add_command(label="Nouveau", command=self.nouveau_repas)
        menu_fichier.add_separator()
        menu_fichier.add_command(label="Quitter", command=self.root.quit)
        menu_bar.add_cascade(label="Fichier", menu=menu_fichier)

        # Menu Aide
        menu_aide = tk.Menu(menu_bar, tearoff=0)
        menu_aide.add_command(label="À propos", command=self.afficher_a_propos)
        menu_bar.add_cascade(label="Aide", menu=menu_aide)

        self.root.config(menu=menu_bar)

    def mettre_a_jour_interface(self):
        """Met à jour l'interface utilisateur"""
        # Mise à jour du tableau
        self.tableau.mettre_a_jour(self.organisateur.participants)

        # Calcul des totaux et statuts
        totaux = self.organisateur.obtenir_total_par_categorie()
        statuts = self.organisateur.obtenir_statut_categories()
        repas_equilibre = self.organisateur.est_repas_equilibre()

        # Mise à jour des indicateurs
        self.indicateurs.mettre_a_jour(
            self.organisateur.categories, totaux, statuts, repas_equilibre
        )

        # Mise à jour des graphiques
        self.graphiques.mettre_a_jour(self.organisateur.categories, totaux)

    def gerer_participant(self, index, nom, prenom, categorie, quantite):

        if index is None:
            # Ajout d'un nouveau participant
            participant = Participant(nom, prenom, categorie, quantite)
            self.organisateur.ajouter_participant(participant)
        else:
            # Modification d'un participant existant
            self.organisateur.modifier_participant(
                index, nom, prenom, categorie, quantite
            )

        # Mise à jour de l'interface
        self.mettre_a_jour_interface()

    def modifier_participant(self, index):
        if 0 <= index < len(self.organisateur.participants):
            participant = self.organisateur.participants[index]
            self.formulaire.modifier_participant(index, participant)

    def supprimer_participant(self, index):

        if 0 <= index < len(self.organisateur.participants):
            participant = self.organisateur.participants[index]

            # Demande de confirmation
            reponse = messagebox.askyesno(
                "Confirmation",
                f"Voulez-vous vraiment supprimer {participant.get_identite()} de la liste?",
            )

            if reponse:
                self.organisateur.supprimer_participant(index)
                self.mettre_a_jour_interface()

    def nouveau_repas(self):
        # Demande de confirmation
        reponse = messagebox.askyesno(
            "Confirmation",
            "Voulez-vous vraiment créer un nouveau repas? Toutes les données actuelles seront perdues.",
        )

        if reponse:
            # Réinitialisation du modèle
            self.organisateur = OrganisateurRepas()

            # Mise à jour de l'interface
            self.formulaire.mettre_a_jour_categories()
            self.mettre_a_jour_interface()

    def afficher_a_propos(self):
        """Affiche la boîte de dialogue 'À propos'"""
        messagebox.showinfo(
            "À propos",
            "Organisation de Repas\n"
            "Version 1.0\n\n"
            "Application pour organiser des repas collaboratifs.",
        )
