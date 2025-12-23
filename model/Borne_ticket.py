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
        self.services = ["location voiture", "recharge électrique", "lavage"]
        self.types_paiement = ["carte", "espèces", "abonnement"]
    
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
        return f"Ticket délivré pour le client {getattr(c, 'nom', 'inconnu')}."
    def proposerServices(self):
        """
        Affiche ou retourne la liste des services disponibles au niveau de la borne.

        Retourne
        --------
        str
            Message contenant la description des services proposés.
        """
        return "Services disponibles : " + ", ".join(self.services)
    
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
        abonnements = getattr(p, 'abonnements', [])
        if not abonnements:
            return "Aucun abonnement disponible."
        return "Abonnements disponibles : " + ", ".join([str(a) for a in abonnements])
    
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
        if getattr(c, 'carte_valide', False):
            return f"Carte du client {getattr(c, 'nom', 'inconnu')} lue avec succès."
        return f"Carte du client {getattr(c, 'nom', 'inconnu')} invalide."

    def proposerTypePaiement(self):
        """
        Propose au client les différents types de paiement disponibles
        (ex. carte, espèces, abonnement).

        Retourne
        --------
        str
            Message décrivant les options de paiement disponibles.
        """
        return "Types de paiement disponibles : " + ", ".join(self.types_paiement)

