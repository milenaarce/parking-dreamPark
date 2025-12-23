"""
TestCamera.py
Auteur : Susana Granados
------------------------

Spécification des tests pour la classe Camera.
Conformément à la Partie 0, ce document décrit uniquement les tests prévus,
sans implémentation.
"""

import unittest
from model.Camera import Camera
from model.Voiture import Voiture

class TestCamera(unittest.TestCase):
    """
    Spécification des tests pour la classe Camera.
    """
    def setUp(self):
        self.v = Voiture(1.5, 4.2, "ABC123", False, "Propriétaire Test")
        self.camera = Camera()
        self.hauteur = None
        self.longeur = None
        self.immatr = None

    def tearDown(self):
        self.v = None
        self.camera = None
        self.hauteur = None
        self.longeur = None
        self.immatr = None

    def test_capturerHauteur(self):
        """
        Test : Appel de capturerHauteur sur une Voiture.

        Objectif :
        ----------
        Vérifier que la méthode retourne correctement la hauteur d'une voiture.
        """
        self.hauteur = self.camera.capturerHauteur(self.v)
        self.assertEqual(self.hauteur, 1.5)

    def test_capturerLongeur(self):
        """
        Test : Appel de capturerLongueur sur une Voiture.

        Objectif :
        ----------
        Vérifier que la méthode retourne correctement la longueur d'une voiture.
        """
       
        self.longeur = self.camera.capturerLongueur(self.v)
        self.assertEqual(self.longeur, 4.2)

    def test_capturerImmatr(self):
        """
        Test : Appel de capturerImmatr sur une Voiture.

        Objectif :
        ----------
        Vérifier que la méthode retourne correctement le numéro d'immatriculation.
        """
        self.immatr = self.camera.capturerImmatr(self.v)
        self.assertEqual(self.immatr, "ABC123")

if __name__ == "__main__":
    unittest.main()