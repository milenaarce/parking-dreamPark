"""
Place.py
Auteur: Susana Garandos
-----------------------

Ce module contient La classe Place qui représente un emplacement de stationnement dans le parking.
"""

class Place():
    """
    Classe représentant une Place existante dans le parking.
    """

    def __init__(self, numero, niveau, longeur, hauteur, estLibre):
        """
        Construit une instance de la classe Place.

        Attributs
        ---------
        numero: int
            numero de la place.
        niveau: int
            niveau ou la place se situe.
        longeur : float 
            longeur de la place
        hauteur: float
            hauteur de la place
        estLibre: bool
            verfie s'il est libre
        """
        self.numero = numero
        self.niveau = niveau
        self.longeur = longeur
        self.hauteur = hauteur
        self.estLibre = estLibre
        self.placement = None


    def addPlacementP(self, placement):
        """
        Attribue le placement pris pour une voiture à la place.

        Paramètres
        ----------
        place : Placement
            Objet de la classe Placement représentant la voiture aassocie.

        Retourne
        --------
        bool
            True si la voiture est dans le parking, False sinon.
        """
        if self.estLibre:
            self.placement = placement
            self.estLibre = False
            return True
        else:
            return False
