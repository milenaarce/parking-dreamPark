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
        super().__init__(dateDemande, dateService, rapport)
        self.heure = heure
        self.adresseLiv = adresseLiv
        self.monVoiturier = voiturier 
        self.voitureALivrer = voitureALivrer
    
    def executer_service(self):
        """
        Implémentation de la méthode abstraite pour effectuer le service de livraison du véhicule.
        Met à jour le rapport pour indiquer que la livraison a été effectuée.
        """
        if self.monVoiturier and self.voitureALivrer:
            succes = self.monVoiturier.livrerVoiture(self.voitureALivrer, self.dateService, self.heure)
            
            if succes:
                self.rapport = f"Livraison effectuée avec succès par le Voiturier {self.monVoiturier.numVoiturier} à {self.adresseLiv} le {self.dateService}."
                return True
            else:
                self.rapport = "Échec de la livraison."
                return False
        
        self.rapport = "Impossible d'exécuter la livraison : Voiturier ou Voiture non assigné(e)."
        return False
    
    def effectuerLivraison(self):
        """
        Effectuer le service de livraison du véhicule.
        """
        return self.executer_service()
