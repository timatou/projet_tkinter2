class Participant:

    def __init__(self, nom, prenom, categorie=None, quantite=0):

        self.nom = nom
        self.prenom = prenom
        self.categorie = categorie
        self.quantite = quantite

    def __str__(self):
        """Représentation textuelle du participant"""
        if self.categorie:
            return f"{self.prenom} {self.nom} - {self.categorie} (x{self.quantite})"
        else:
            return f"{self.prenom} {self.nom} - Rien de prévu"

    def get_identite(self):
        """Retourne l'identité complète du participant"""
        return f"{self.prenom} {self.nom}"

    def modifier_apport(self, categorie, quantite):

        self.categorie = categorie
        self.quantite = quantite
