# Ce fichier est nécessaire pour faire du dossier un package Python
# Il permet d'importer facilement les classes du modèle

from .participant import Participant
from .categorie import Categorie
from .organisateur import OrganisateurRepas

# Pour faciliter l'import des classes du modèle
__all__ = ["Participant", "Categorie", "OrganisateurRepas"]
