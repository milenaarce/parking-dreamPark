"""
TestParking.py
Auteur : Susana Granados
------------------------

Spécification des tests pour la classe Parking.
"""

import unittest


try:
    from model.Abonnement import Abonnement
except ImportError:
    class Abonnement:
        def __init__(self, libelle, prix):
            self.libelle = libelle
            self.prix = prix

class TestParking(unittest.TestCase):
    """
    Spécification des tests pour la classe Parking.
    """
    def setUp(self):
        pass

    def tearDown(self):
        pass

    def test_rechercherPlace(self):
        """
        Test : Appel de rechercherPlace(v).
        """
        pass

    def test_nbPlacesLibresParNiveau(self):
        """
        Test : Appel de nbPlacesLibresParNiveau(niveau).
        """
        
        pass

    def test_addAbonnement(self):
        """
        Test : Appel de addAbonnement(ab).
        """
        pass

if __name__ == "__main__":
    unittest.main()