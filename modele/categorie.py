class Categorie:

    def __init__(self, nom, seuil_minimum=5, seuil_optimal=10):

        self.nom = nom
        self.seuil_minimum = seuil_minimum
        self.seuil_optimal = seuil_optimal

    def __str__(self):
        """Représentation textuelle de la catégorie"""
        return self.nom

    def evaluer_statut(self, quantite_actuelle):

        if quantite_actuelle == 0:
            return "critique"
        elif quantite_actuelle < self.seuil_minimum:
            return "insuffisant"
        elif quantite_actuelle < self.seuil_optimal:
            return "suffisant"
        else:
            return "optimal"
