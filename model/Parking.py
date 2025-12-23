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
    _instance = None  # Singleton
    
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(Parking, cls).__new__(cls)
        return cls._instance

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
        self.places = []         
        self.abonnements = []     
        self.nbPlacesParNiveau = {}  
        self.nbPlacesLibres = {}     
        self.prix = 0
        self.nbNiveaux = 0
    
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
        for place in self.places:
            if place.estLibre and v.longueur <= place.longeur and v.hauteur <= place.hauteur:
                place.estLibre = False
                return place
        return None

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
        return sum(1 for place in self.places if place.niveau == niveau and place.estLibre)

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
        self.abonnements.append(ab)