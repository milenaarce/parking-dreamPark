"""
Service.py
Auteur: Milena Arce
---------------
Ce module définit la classe Service, classe abstraite des différents services proposés
aux abonnés du parking (livraison, entretien, maintenance).
"""
from datetime import date

class Service():
    """
    Classe mère pour définir l'ensemble des services offerts par le parking pour les abonnés.
    """
    
    
    def __init__(self, dateDemande: date, dateService: date, rapport: str):
        """
        Construit une instance de la classe Service.
        
        Parameters:
            dateDemande (date): La date à laquelle le service a été demandé.
            dateService (date): La date à laquelle le service sera effectué.
            rapport (str): Compte-rendu du service une fois terminé.
        """
        pass
    
    def executer_service(self):
        """
        Méthode abstraite que chaque classe fille doit implémenter pour 
        définir la logique spécifique du service (livraison, entretien, etc.).
        """
        pass

   