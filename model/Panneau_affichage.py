"""
Panneau_affichage.py
Auteur: Susana Garandos
-----------------------

Ce module contient La classe Panneau_affichage.
"""

class Panneau_affichage():
    """
    Classe représentant une Un Panneau_affichage.
    """

    def __init__(self):
        """
        Un Panneau_affichage utilisée dans les accès du parking (relation d’agrégation avec la classe Acces)
        """
        pass

    def afficherNbPlacesDisponibles(self, p):
        """
        Permet d´afficher le nombre des places que sont Disponibles dans le parking.

        Paramètres
        ----------
        p : Parking
            Objet de la classe Parking.
        
        Retourne
        --------
        String
             Message avec le nombre des places qui sont disponibles.
        """
        if not hasattr(p, 'places'):
            return "Parking invalide."
        nb_libres = sum(1 for place in p.places if getattr(place, 'estLibre', False))
        return f"Nombre de places disponibles : {nb_libres}"