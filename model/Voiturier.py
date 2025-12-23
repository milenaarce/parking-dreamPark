"""
Voiturier.py
Auteur: Milena Arce
---------------
Ce module définit la classe Voiturier, responsable des livraisons de véhicules.
"""

from model.Voiture import Voiture
from datetime import date

class Voiturier():
    """
    Classe représentant un voiturier du parking DreamPark.
    """
    
    def __init__(self, numVoiturier: int):
        """
        Construit une instance de la classe Voiturier.
        
        Args:
            numVoiturier (int): Numéro identifiant le voiturier.
        """
        self.numVoiturier = numVoiturier
    
    def livrerVoiture(self, v: Voiture, dateLiv: date, heure: int) -> bool:
        """
        Effectuer le service de livraison de la voiture.
                
        Args: 
            v (Voiture): Voiture à livrer.
            date (date): Date prévue pour la livraison.
            heure (int): Heure prévue pour la livraison.
        
        Returns:
            bool: True si la livraison est simulée comme réussie.
            str: état de livraison de la voiture
        """
        if v.estDansParking:
            v.estDansParking = False
            infos = f"Voiturier {self.numVoiturier} livre la voiture {v.immatriculation} à l'heure prévue ({dateLiv} à {heure}h)."
            return True, infos
        else:
            infos = f"Erreur : La voiture {v.immatriculation} n'est pas dans le parking pour être livrée."
            return False, infos
        



