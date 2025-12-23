"""
TestTeleporteur.py
Auteur : Susana Granados
------------------------

Spécification des tests pour la classe Teleporteur.
Conformément à la Partie 0, ce document décrit uniquement les tests prévus,
sans implémentation.
"""

import unittest
from model.Teleporteur import Teleporteur
from model.Voiture import Voiture
from model.Place import Place
from model.Placement import Placement

class TestTeleporteur(unittest.TestCase):
    """
    Spécification des tests pour la classe Teleporteur.
    """
    def setUp(self):
        self.teleporteur = Teleporteur()
        
        self.v = Voiture(1.5, 4.2, "ABC123", False, "Jean Dupont")
        self.place = Place(1, 0, 5.0, 2.0, True)
        self.p = None
        self.message_super = None
        self.message_entree = None
        
        self.client = type('Client', (), {'voiture': self.v, 'nom': 'Jean Dupont'})()

    def tearDown(self):
        self.teleporteur = None
        self.v = None
        self.place = None
        self.p = None
        self.message_super = None
        self.message_entree = None
        self.client = None

    def test_teleporterVoiture(self):
        """
        Test : Appel de teleporterVoiture(v, p).

        Objectif :
        ----------
        Vérifier que le téléporteur peut faire entrer une voiture dans le parking
        en lui attribuant une place.
        """
        self.p = self.teleporteur.teleporterVoiture(self.v, self.place)
        self.assertIsInstance(self.p, Placement)
        self.assertEqual(self.p.voiture, self.v)
        self.assertEqual(self.p.place, self.place)
        self.assertTrue(self.v.estDansParking)

    def test_teleporterVoitureSuperAbonne(self):
        """
        Test : Appel de teleporterVoitureSuperAbonne(v).

        Objectif :
        ----------
        Vérifier que le téléporteur gère correctement l'entrée
        d'une voiture appartenant à un client super abonné.
        """
        self.message_super = self.teleporteur.teleporterVoitureSuperAbonne(self.v)
        self.assertIsInstance(self.message_super, str)
        self.assertIn("téléportée", self.message_super)
        self.assertTrue(self.v.estDansParking)

    def test_lancerProcedureEntree(self):
        """
        Test : Appel de lancerProcedureEntree(c).

        Objectif :
        ----------
        Vérifier que le téléporteur exécute correctement la procédure
        d’entrée complète pour un Client donné.
        """
        self.message_entree = self.teleporteur.lancerProcedureEntree(self.client)
        self.assertIsInstance(self.message_entree, str)
        # Ajustement du texte pour correspondre au code de la classe Teleporteur
        self.assertIn("réussie", self.message_entree)
        self.assertTrue(self.v.estDansParking)

if __name__ == "__main__":
    unittest.main()