"""
Acces.py
Auteur: Susana Garandos
-----------------------

Ce module contient La classe Acces.
"""

class Acces():
    """
    Classe représentant une Une Acces.
    """

    def __init__(self, camera, borne, panneau, telEntree, telSortie):
        """
        Un accès du parking agrège plusieurs composants :
        - une Camera
        - deux Teleporteur (TelEntree et TelSortie)
        - une BorneTicket 
        - un  Panneau Afichage

        Attributs
        ---------
        """
        pass

    def actionerCamera(self, c):
        """
        Permet de d´activer la camera.

        Paramètres
        ----------
        c : Client
            Objet de la classe Client.

        Retourne
        --------
        Voiture
             Voiture qui accède au parking.
        """
        pass
    
    def actionerPanneau(self):
        """
        Permet de d´activer la panneau.

        Paramètres
        ----------
        Retourne
        --------
        String
             L´affichage du panneau.
        """
        pass

    def lancerProcedureEntree(self, c):
        """
        Permet de d´executer l´entreedu voiture.

        Paramètres
        ----------
        c : Client
            Objet de la classe Client.

        Retourne
        --------
        String
             resultat attendue de la procedureEntree.
        """
        pass
    