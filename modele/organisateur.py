class OrganisateurRepas:

    def __init__(self):
        """Initialise l'organisateur de repas"""
        self.participants = []
        self.categories = {}

        # Initialisation des catégories par défaut
        self._initialiser_categories()

    def _initialiser_categories(self):
        """Initialise les catégories par défaut pour le repas"""
        from .categorie import Categorie

        # Création des catégories par défaut avec leurs seuils
        categories_default = [
            ("Entrée", 5, 10),
            ("Plat", 5, 10),
            ("Dessert", 5, 10),
            ("Boisson", 10, 15),
            ("Apéritif", 3, 7),
        ]

        for nom, seuil_min, seuil_opt in categories_default:
            self.categories[nom] = Categorie(nom, seuil_min, seuil_opt)

    def ajouter_participant(self, participant):

        self.participants.append(participant)

    def ajouter_categorie(self, categorie):

        self.categories[categorie.nom] = categorie

    def supprimer_participant(self, index):

        if 0 <= index < len(self.participants):
            del self.participants[index]

    def modifier_participant(self, index, nom, prenom, categorie, quantite):

        if 0 <= index < len(self.participants):
            self.participants[index].nom = nom
            self.participants[index].prenom = prenom
            self.participants[index].categorie = categorie
            self.participants[index].quantite = quantite

    def obtenir_total_par_categorie(self):

        totaux = {categorie: 0 for categorie in self.categories}

        for participant in self.participants:
            if participant.categorie in totaux:
                totaux[participant.categorie] += participant.quantite

        return totaux

    def obtenir_statut_categories(self):

        totaux = self.obtenir_total_par_categorie()
        statuts = {}

        for nom_categorie, categorie in self.categories.items():
            total = totaux.get(nom_categorie, 0)
            statuts[nom_categorie] = categorie.evaluer_statut(total)

        return statuts

    def est_repas_equilibre(self):

        statuts = self.obtenir_statut_categories()

        # Vérifie qu'il n'y a pas de catégorie en statut critique
        if "critique" in statuts.values():
            return False

        # Vérifie qu'au moins 3 catégories ont un statut suffisant ou optimal
        categories_ok = sum(
            1 for statut in statuts.values() if statut in ["suffisant", "optimal"]
        )

        return categories_ok >= 3
