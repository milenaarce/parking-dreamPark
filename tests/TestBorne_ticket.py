"""
TestBorneTicket.py
Auteur : Susana Granados
------------------------

Spécification des tests pour la classe Borne_ticket.
Conformément à la Partie 0, ce document décrit uniquement les tests prévus,
sans implémentation.
"""

import unittest
from model.Borne_ticket import Borne_ticket

class TestBorneTicket(unittest.TestCase):
    """
    Spécification des tests pour la classe Borne_ticket.
    """


    def test_delivrerTicket(self):
        """
        Test : Appel de delivrerTicket(c).

        Objectif :
        ----------
        Vérifier que la borne délivre correctement un ticket
        lorsqu’un client arrive au parking.

        Préconditions :
        ---------------
        - une Borne_ticket est créée ;
        - un Client valide est fourni.

        Postconditions attendues :
        --------------------------
        - la méthode retourne un string confirmant la délivrance du ticket (ex: "ticket délivré").
        """
       
    def test_proposerServices(self):
        """
        Test : Appel de proposerServices().

        Objectif :
        ----------
        Vérifier que la borne retourne correctement la liste
        des services disponibles.

        Préconditions :
        ---------------
        - une Borne_ticket est créée.

        Postconditions attendues :
        --------------------------
        - la méthode retourne un string ;
        - ce string doit contenir la description des services proposés.
        """
       

    def test_proposerAbonnements(self):
        """
        Test : Appel de proposerAbonnements(c, p).

        Objectif :
        ----------
        Vérifier que la borne propose correctement les abonnements disponibles
        dans le parking.

        Préconditions :
        ---------------
        - une Borne_ticket est créée ;
        - un Client est fourni ;
        - un Parking contenant différents abonnements est fourni.

        Postconditions attendues :
        --------------------------
        - la méthode retourne un string décrivant les abonnements disponibles ;
        - le message doit être cohérent avec les abonnements du Parking p.
        """
      

    def test_recupererInfosCarte(self):
        """
        Test : Appel de recupererInfosCarte(c).

        Objectif :
        ----------
        Vérifier que la borne lit correctement les informations
        de la carte du client.

        Préconditions :
        ---------------
        - une Borne_ticket est créée ;
        - un Client avec une carte valide est fourni.

        Postconditions attendues :
        --------------------------
        - la méthode retourne un string confirmant la récupération
          ou contenant les informations extraites ;
        - le message doit indiquer clairement que la carte a été lue.
        """
       

    def test_proposerTypePaiement(self):
        """
        Test : Appel de proposerTypePaiement().

        Objectif :
        ----------
        Vérifier que la borne propose les types de paiement disponibles.

        Préconditions :
        ---------------
        - une Borne_ticket est créée.

        Postconditions attendues :
        --------------------------
        - la méthode retourne un string listant les types de paiement
          (carte, espèces, abonnement, etc.) ;
        - le message doit mentionner au moins une option de paiement.
        """
       
if __name__ == "__main__":
    unittest.main()