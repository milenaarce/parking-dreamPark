"""
Telepoteur.py
Auteur: Susana Garandos
-----------------------

Ce module contient La classe Teleporteur.
"""
from model.Placement import Placement 
class Teleporteur():
    """
    Classe représentant une Un Telepoteur.
    """

    def __init__(self):
        """
        Un Telepoteur utilisée dans les accès du parking (relation d’agrégation avec la classe Acces)
        """
        pass

    def teleporterVoiture(self, v, p):
        """
        Permet de faire entrer une voiture dans le parking et de lui attribuer une place.

        Paramètres
        ----------
        v : Voiture
            Objet de la classe Voiture.
        p: Place
            Objet de la classe Place 

        Retourne
        --------
        Placement
             Placement assigné au voiture.
        """
        if v is None or p is None:
            return None
        
        # Simulamos la creación del Placement: no hacemo los mock?
        placement = Placement("2025-01-01", None, True)
        placement.voiture = v
        placement.place = p
        v.estDansParking = True
        return placement
    
    def teleporterVoitureSuperAbonne(self, v):
        """
        Permet de faire entrer une voiture dans le parking pour un client abonné.

        Paramètres
        ----------
        v : Voiture
            Objet de la classe Voiture.
    
        Retourne
        --------
        str
             Placement assigné au voiture.
        """
        if v is None:
            return "Voiture invalide."
        
        v.estDansParking = True
        return f"Voiture {v.immatriculation} téléportée avec succès pour le Super Abonné."
    
    def lancerProcedureEntree(self, c):
        """
        Permet de d´executer l´entree du voiture.

        Paramètres
        ----------
        c : Client
            Objet de la classe Client.

        Retourne
        --------
        Str
             Message indiquant le succès de la téléportation.
        """
        if not hasattr(c, 'voiture'):
            return "Client invalide."
        
        c.voiture.estDansParking = True
        return f"Procédure d'entrée réussie pour le client {getattr(c, 'nom', 'inconnu')}."