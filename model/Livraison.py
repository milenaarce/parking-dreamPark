"""
Livraison.py
Auteur: Milena Arce
---------------
Ce module définit la classe Livraison, dérivée de Service,
permettant d’effectuer le service de livraison d’un véhicule.
"""

from model.Service import Service
from model.Voiturier import Voiturier
from model.Voiture import Voiture 
from datetime import date

class Livraison(Service):
    """
    Classe pour effectuer le service de livraison.
    Cette classe est herité de la classe Service.
    """
    
    def __init__(self, dateDemande: date, dateService: date, heure: int, adresseLiv: str, rapport: str = "", voiturier: Voiturier = None, voitureALivrer: Voiture = None):
        """
        Construit une instance de la classe Livraison.
        
        Parameters:
            dateDemande (date): Date à laquelle le service a été demandé.
            dateService (date): Date prévue pour la livraison.
            heure (int): Heure prévue pour la livraison.
            adresseLiv (str): Adresse de livraison.
            rapport (str): Compte-rendu du service.
            voiturier ( Voiturier): Voiturier qui fera la livraison du vehicule.
            voitureALivrer (Voiture): Voiture à livrer.
        """
        pass
    
    def executer_service(self):
        """
        Implémentation de la méthode abstraite pour effectuer le service de livraison du véhicule.
        Met à jour le rapport pour indiquer que la livraison a été effectuée.
        """
        pass
    
    def effectuerLivraison(self):
        """
        Effectuer le service de livraison du véhicule.
        """
        pass