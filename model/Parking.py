"""
Parking.py
Auteur: Susana Garandos
-----------------------

Ce module contient la classe Parking.
"""

class Parking:
    """
    Classe représentant un parking.

    il ne peut exister qu’une seule
    instance du parking dans le système.

    """
    
    
    def __new__(cls, *args, **kwargs):
        pass

    def __init__(self):
        """
        Construit une instance de la classe Parking.

        Relations :
        ------------
        - Agrégation avec la classe Abonnement (un parking peut contenir plusieurs abonnements)
        - Association avec la classe Place (les places appartiennent au parking)

        Attributs
        ---------
        nbPlacesParNiveau : int
            Nombre total de places disponibles par niveau du parking.

        nbPlacesLibres : int
            Nombre de places actuellement libres dans le parking.

        prix : int
            Prix appliqué pour le stationnement ou pour les abonnements.

        nbNiveaux : int
            Nombre total de niveaux que comporte le parking.
        """
        pass
    
    def rechercherPlace(self, v):
        """
        Permet de rechercher une place libre pour une voiture donnée.

        Paramètres
        ----------
        v : Voiture
            Objet de la classe Voiture cherchant à se garer.

        Retourne
        --------
        Place
            Objet représentant la place attribuée à la voiture.
        """
        pass

    def nbPlacesLibresParNiveau(self, niveau):
        """
        Retourne le nombre de places libres pour un niveau spécifique du parking.

        Paramètres
        ----------
        niveau : char
            Lettre ou identifiant du niveau concerné.

        Retourne
        --------
        int
            Nombre de places disponibles à ce niveau.
        """
        pass

    def addAbonnement(self, ab):
        """
        Ajoute un abonnement au parking.

        Paramètres
        ----------
        ab : Abonnement
            Objet de la classe Abonnement à ajouter à la liste des abonnements.

        Retourne
        --------
        None
        """
        pass