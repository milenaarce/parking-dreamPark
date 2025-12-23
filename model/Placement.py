from datetime import datetime

"""
Placement.py
Auteur: Susana Garandos
-----------------------

Ce module contient la définition de la classe Placement,
qui représente la place pris par une voiture.
"""

class Placement:
    """
    Classe représentant une Placement pris par une voiture.

    """

    def __init__(self, dateDebout, dateFin=None, estEnCours=True):
        """
        Construit une instance de la classe Placement

        Attributs
        ---------
        dateDebut: Date
            Date debout d´utilisation.
        dateFin: Date
            Date final d´utilisation.
        estEnCours : bool
            Verification s´il est en cours
            """
        
        pass

    def partirPlace(self):
        """
        Méthode qui met fin à un placement en cours.
        En fixant la dateFin et en changeant l’état estEnCours à False.

    Actions :
        ----------
        - Définit la date de fin comme la date actuelle.
        - Change l’attribut `estEnCours` à False.
        """
        pass