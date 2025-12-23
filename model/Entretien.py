"""
Entretien.py
Auteur: Milena Arce
---------------
Ce module définit la classe Entretien, dérivée de Service,
permettant d’effectuer un service d’entretien pour une voiture.
"""

from model.Service import Service
from datetime import date


class Entretien(Service):
    """
    Classe pour effectuer le service d'entretien.
    Hérite de la classe Service.
    """
    
    def __init__(self, dateDemande: date, dateService: date, rapport: str = ""):
        """
        Construit une instance de la classe Entretien.
        
        Args:
            dateDemande (date): Date à laquelle le service a été demandé.
            dateService (date): Date prévue pour l'entretien.
            rapport (str): Compte-rendu du service.
        """
        super().__init__(dateDemande, dateService, rapport)
    
    def executer_service(self):
        """
        Implémentation de la méthode abstraite pour effectuer l'entretien.
        Met à jour le rapport du service.
        """
        self.rapport = "Entretien effectué avec succès."
        return True
    
    def effectuerEntretien(self):
        """
        Effectuer le service d'entretien de la voiture.
        """
        return self.executer_service()
    
    
    