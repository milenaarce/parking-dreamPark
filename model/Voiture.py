from model.Placement import Placement

"""
Voiture.py
Auteur: Susana Garandos
-----------------------

Ce module contient la définition de la classe Voiture,
qui représente un véhicule pouvant accéder au parking.
"""

class Voiture:
    """
    Classe représentant une voiture qui peut accéder ou non au parking.

    """

    def __init__(self, hauteur, longueur, immatriculation, estDansParking, proprietaire):
        """
        Construit une instance de la classe Voiture.

        Paramètres
        ----------
        hauteur : float
            Hauteur du véhicule.
        longueur : float
            Longueur du véhicule.
        immatriculation : str
            Numéro d'immatriculation du véhicule.
        estDansParking : bool
            Indique si la voiture est actuellement dans le parking.
        """
        self.hauteur = hauteur
        self.longueur = longueur
        self.immatriculation = immatriculation
        self.estDansParking = estDansParking
        self.proprietaire = proprietaire
        self.placements = []

    def addPlacementV(self, place):
        """
        Attribue un placement à une voiture.

        Paramètres
        ----------
        place : Placement
            Objet de la classe Placement représentant la place attribuée à la voiture.

        Retourne
        --------
        bool
            True si la voiture est dans le parking, False sinon.
        """
        if self.estDansParking:
            self.placements.append(place)
            return True
        return False
