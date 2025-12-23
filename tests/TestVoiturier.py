"""
TestVoiturier.py
Auteur: Milena Arce
---------------
Tests unitaires pour la classe Voiturier.
Ces tests vérifient la création d’un voiturier et le bon fonctionnement de la méthode livrerVoiture().
"""

import unittest
from unittest.mock import Mock
from datetime import date
from model.Voiturier import Voiturier

# MOCK de la classe Voiture pour simuler son comportement et ses attributs
class MockVoiture:
    def __init__(self, imma, hauteur, longueur, estDansParking=False):
        self.immatriculation = imma
        self.hauteur = hauteur
        self.longueur = longueur
        self.estDansParking = estDansParking
        self.historiquePlacements = []

    def clear(self):
        pass
    
# TESTS UNITAIRES de la classe Voiturier
class TestVoiturier(unittest.TestCase):
    """
    Classe de tests unitaires pour la classe Voiturier.
    """
    
    def setUp(self):
        """Initialise les objets utilisés dans les tests."""
        self.voiturier = Voiturier(101)
        
        # Voiture prête à être livrée (dans le parking)
        self.voiture_garée = MockVoiture("AB-123-CD", 1.8, 4.3, estDansParking=True)
        # Voiture non dans le parking
        self.voiture_dehors = MockVoiture("EF-456-GH", 1.7, 4.0, estDansParking=False)
        
    def tearDown(self):
        """Nettoie les objets après chaque test."""
        pass
        
    def test_creation_voiturier(self):
        """Vérifie la création correcte d’un objet Voiturier."""
        self.assertEqual(self.voiturier.numVoiturier, 101)
        
    
    def test_livrer_voiture_succes(self):
        """Vérifie que la livraison d'une voiture garée réussit et met à jour son état."""
        
        date_livraison = date(2026, 5, 2)
        heure_livraison = 14
        
        # État initial
        self.assertTrue(self.voiture_garée.estDansParking)
        
        # Exécution de la méthode
        resultat, infos = self.voiturier.livrerVoiture(self.voiture_garée, date_livraison, heure_livraison)
        
        # Vérifications
        self.assertTrue(resultat)
        self.assertFalse(self.voiture_garée.estDansParking)
        self.assertIn("livre la voiture AB-123-CD", infos)


    def test_livrer_voiture_echec_pas_dans_parking(self):
        """Vérifie que la livraison d'une voiture déjà dehors échoue."""
        
        date_livraison = date(2026, 5, 2)
        heure_livraison = 14
        
        # État initial
        self.assertFalse(self.voiture_dehors.estDansParking)
        
        # Exécution de la méthode
        resultat, infos = self.voiturier.livrerVoiture(self.voiture_dehors, date_livraison, heure_livraison)
        
        # Vérifications
        self.assertFalse(resultat)
        self.assertFalse(self.voiture_dehors.estDansParking)
        self.assertIn("n'est pas dans le parking", infos)

if __name__ == "__main__":
    unittest.main()
