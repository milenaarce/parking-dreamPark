"""
Camera.py
Auteur: Susana Garandos
-----------------------

Ce module contient La classe Camera existant dans les acces du parking.
"""

from model.Voiture import Voiture 
class Camera():
    """
    Classe représentant une Une caméra appartient à un accès.
    """
    
    def __init__(self):
        """
        Construit une instance de la classe Camera.

        Param:
        ---------
        """
        pass

    def capturerHauteur(self, v):
        """
        Permet de capturer hauteur d´une voiture.

        Paramètres
        ----------
        v : Voiture
            Objet de la classe Voiture.

        Retourne
        --------
        float
            Valeur de la hauteur de hauteur. 
        """
        return v.hauteur
 
    def capturerLongueur(self, v):
        """
        Permet de capturer longeur d´une voiture.

        Paramètres
        ----------
        v : Voiture
            Objet de la classe Voiture.

        Retourne
        --------
        float
            Valeur de la longeur de hauteur. 
        """
        return v.longueur

    def capturerImmatr(self, v):
         """
        Permet de capturer le numero  d´inmmatriculation.

        Paramètres
        ----------
        v : Voiture
            Objet de la classe Voiture.

        Retourne
        --------
        string
            le numero d´inmatriculation. 
        """
         return v.immatriculation

