"""
Maintenance.py
Auteur: Milena Arce
---------------
Ce module définit la classe Maintenance, dérivée de Service,
permettant d’effectuer un service de maintenance sur une voiture.
"""

from model.Service import Service
from model.Voiture import Voiture
from datetime import date

class Maintenance(Service):
    """
    Classe pour effectuer le service de maintenance.
    Hérite de la classe Service.
    """
    
    def __init__(self, dateDemande: date, dateService: date, rapport: str = ""):
        """
        Construit une instance de la classe Maintenance.
        
        Args:
            dateDemande (date): Date à laquelle le service a été demandé.
            dateService (date): Date prévue pour la maintenance.
            rapport (str): Compte-rendu du service.
        """
        pass

    def executer_service(self):
        """
        Implémentation de la méthode abstraite pour effectuer la maintenance.
        Met à jour le rapport du service.
        """
        pass

    def effectuerMaintenance(self, v: Voiture):
        """
        Effectuer la maintenance du véhicule spécifié.
        
        Args:
            v (Voiture): Le véhicule à entretenir.
        
        Returns:
            Maintenance : service de type maintenance.
        """
        pass
