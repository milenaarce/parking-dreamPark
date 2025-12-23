"""
Borne_ticket.py
Auteur: Susana Garandos
-----------------------

Ce module contient La classe Borne_ticket.
"""

class Borne_ticket():
    """
    Classe représentant une Une Borne_ticket
.
    """

    def __init__(self):
        """
        Un Borne_ticket utilisée dans d´un accès du parking (relation d’agrégation avec la classe Acces)
        """
        pass

    def delivrerTicket(self, c):

        """
        Permet de délivrer un ticket au client à son arrivée.

        Paramètres
        ----------
        c : Client
            Objet de la classe Client pour lequel le ticket est généré.

        Retourne
        --------
        str
            Message confirmant la délivrance du ticket.
        """
        pass

    def proposerServices(self):
        """
        Affiche ou retourne la liste des services disponibles au niveau de la borne.

        Retourne
        --------
        str
            Message contenant la description des services proposés.
        """
        pass
    
    def proposerAbonnements(self, c, p):
        """
        Propose au client les abonnements disponibles dans le parking.

        Paramètres
        ----------
        c : Client
            Objet de la classe Client.
        p : Parking
            Objet de la classe Parking où les abonnements sont disponibles.

        Retourne
        --------
        str
            Message décrivant les options d’abonnement proposées.
        """
        pass

    def recupererInfosCarte(self, c):
        """
        Permet de récupérer les informations de la carte du client

        Paramètres
        ----------
        c : Client
            Objet de la classe Client dont on lit la carte.

        Retourne
        --------
        str
            Message confirmant la récupération ou indiquant les informations extraites.
        """
        pass

    def proposerTypePaiement(self):
        """
        Propose au client les différents types de paiement disponibles
        (ex. carte, espèces, abonnement).

        Retourne
        --------
        str
            Message décrivant les options de paiement disponibles.
        """
        pass