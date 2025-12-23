"""
Abonnement.py
Auteur: Milena Arce
---------------
Ce module définit la classe Abonnement, qui représente un abonnement au parking DreamPark.
"""

from model.Contrat import Contrat

class Abonnement():
    """
    Classe représentant un abonnement au parking DreamPark.
    """
    
    def __init__(self, libelle: str, prix: float, estPackGar: bool = False):
        """
        Construit une instance de la classe Abonnement.
        
        Args:
            libelle (str): Type ou nom de l'abonnement (Classique ou Super abonné (type pack-garantie)).
            prix (float): Prix de l'abonnement.
            estPackGar (bool): Indique si le pack garanti est inclus.
        """
        self.libelle = libelle
        self.prix = prix
        self.estPackGar = estPackGar
        self.contrats = []
    
    def addContrat(self, contrat: Contrat):
        """
        Ajouter un contrat de service (entretien, maintenance, livraison).
        
        Args:
            contrat (Contrat): Contrat associé à un service.
        """
        self.contrats.append(contrat)




