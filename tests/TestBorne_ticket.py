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
    def setUp(self):
        self.borne = Borne_ticket()
        self.client = type('Client', (), {'nom': 'TestClient', 'carte_valide': True})()
        self.parking = type('Parking', (), {'abonnements': ['mensuel', 'annuel']})()
        self.message_ticket = None
        self.message_services = None
        self.message_abonnements = None
        self.message_carte = None
        self.message_paiement = None

    def tearDown(self):
        self.borne = None
        self.client = None
        self.parking = None
        self.message_ticket = None
        self.message_services = None
        self.message_abonnements = None
        self.message_carte = None
        self.message_paiement = None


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
        self.message_ticket = self.borne.delivrerTicket(self.client)
        self.assertIsInstance(self.message_ticket, str)
        self.assertIn("ticket", self.message_ticket.lower())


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
        self.message_services = self.borne.proposerServices()
        self.assertIsInstance(self.message_services, str)
        self.assertTrue(len(self.message_services) > 0)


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
        self.message_abonnements = self.borne.proposerAbonnements(self.client, self.parking)
        self.assertIsInstance(self.message_abonnements, str)
        for abo in self.parking.abonnements:
            self.assertIn(abo, self.message_abonnements)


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
        self.message_carte = self.borne.recupererInfosCarte(self.client)
        self.assertIsInstance(self.message_carte, str)
        self.assertIn("carte", self.message_carte.lower())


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
        self.message_paiement = self.borne.proposerTypePaiement()
        self.assertIsInstance(self.message_paiement, str)
        self.assertTrue(any(option in self.message_paiement.lower() for option in ["carte", "espèces", "abonnement"]))
if __name__ == "__main__":
    unittest.main()