"""
Contrat.py
Auteur: Milena Arce
---------------
Ce module définit la classe Contrat, qui représente un contrat lié à un abonnement.
"""

from datetime import date

class Contrat():
    """
    Classe représentant un contrat d'abonnement.
    """
    
    def __init__(self, dateDebut: date, dateFin: date, estEnCours: bool):
        """
        Construit une instance de la classe Contrat.
        
        Args:
            dateDebut (date): Date de début du contrat.
            dateFin (date): Date de fin du contrat.
            estEnCours (bool): Indique si le contrat est actuellement actif.
        """
        pass
    
    def rompreContrat(self):
        """
        Met fin au contrat en cours.
        
            Returns:
            bool: True si le contrat a été rompu, False s'il était déjà inactif.
        """
        pass




