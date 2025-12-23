"""
TestParking.py
Auteur : Susana Granados
------------------------

Spécification des tests pour la classe Parking.
"""

import unittest
from model.Parking import Parking
from model.Place import Place
from model.Voiture import Voiture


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
        
        self.v1 = Voiture(1.5, 4.2, "ABC123", False, "Propriétaire 1")
        self.v2 = Voiture(1.6, 4.5, "DEF456", False, "Propriétaire 2")
        
        self.place1 = Place(1, 0, 5.0, 2.0, True)
        self.place2 = Place(2, 0, 5.0, 2.0, True)
        self.place3 = Place(3, 1, 5.0, 2.0, True)
        
        
        self.parking = Parking()
        
        self.parking.places = [self.place1, self.place2, self.place3]
        self.parking.abonnements = []
        
        self.abonnement = Abonnement("mensuel", 50)
        self.place_attribuee = None
        self.nb_libres = None

    def tearDown(self):
        self.v1 = None
        self.v2 = None
        self.place1 = None
        self.place2 = None
        self.place3 = None
        self.parking = None
        self.abonnement = None
        self.place_attribuee = None
        self.nb_libres = None

    def test_rechercherPlace(self):
        """
        Test : Appel de rechercherPlace(v).
        """
        nb_libres_avant = sum(1 for place in self.parking.places if place.estLibre)
        
        self.place_attribuee = self.parking.rechercherPlace(self.v1)
        
        self.assertIsInstance(self.place_attribuee, Place)
        self.assertFalse(self.place_attribuee.estLibre)
        
        nb_libres_apres = sum(1 for place in self.parking.places if place.estLibre)
        self.assertEqual(nb_libres_apres, nb_libres_avant - 1)

    def test_nbPlacesLibresParNiveau(self):
        """
        Test : Appel de nbPlacesLibresParNiveau(niveau).
        """
        
        self.nb_libres = self.parking.nbPlacesLibresParNiveau(0)
        self.assertEqual(self.nb_libres, 2)
        
        
        self.nb_libres_niv1 = self.parking.nbPlacesLibresParNiveau(1)
        self.assertEqual(self.nb_libres_niv1, 1)

    def test_addAbonnement(self):
        """
        Test : Appel de addAbonnement(ab).
        """
        nb_avant = len(self.parking.abonnements)
        self.parking.addAbonnement(self.abonnement)
        
        self.assertIn(self.abonnement, self.parking.abonnements)
        self.assertEqual(len(self.parking.abonnements), nb_avant + 1)

if __name__ == "__main__":
    unittest.main()