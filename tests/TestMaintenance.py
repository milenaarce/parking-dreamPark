"""
TestMaintenance.py
Auteur: Milena Arce
---------------
Tests unitaires pour la classe Maintenance.
Ces tests couvrent la création de la classe et la bonne exécution de la méthode effectuerMaintenance().
"""

import unittest
from unittest.mock import Mock
from datetime import date
from model.Maintenance import Maintenance

# MOCK
class MockVoiture:
    """
    Mock de Voiture pour simuler l'objet attendu
    """
    def __init__(self, imma, hauteur, longueur):
        self.immatriculation = imma
        self.hauteur = hauteur
        self.longueur = longueur
        
    def clear(self):
        pass

# TESTS UNITAIRES: classe Maintenance
class TestMaintenance(unittest.TestCase):
    """
    Classe de tests unitaires pour la classe Maintenance.
    """
    def setUp(self):
        """Initialise les objets utilisés dans les tests."""
        self.voiture_mock = MockVoiture("MOCK-001", 1.7, 4.5)
        self.rapport_initial = "Maintenance complète"
        self.maintenance = Maintenance(
            date(2025, 3, 10),
            date(2025, 3, 12),
            self.rapport_initial
        )
        
    def tearDown(self):
        """Nettoie les objets après chaque test."""
        pass
        
    def test_creation_maintenance(self):
        """Vérifie la création correcte d’un objet Maintenance."""
        self.assertEqual(self.maintenance.dateDemande, date(2025, 3, 10))
        self.assertEqual(self.maintenance.dateService, date(2025, 3, 12))
        self.assertEqual(self.maintenance.rapport, self.rapport_initial)
    
    def test_effectuer_maintenance(self):
        """Vérifie que la méthode effectuerMaintenance() met à jour le rapport et s'exécute."""
        
        # Vérification du rapport initial
        self.assertEqual(self.maintenance.rapport, self.rapport_initial)
        
        # Exécution de la maintenance avec l'objet mocké
        try:
            resultat = self.maintenance.effectuerMaintenance(self.voiture_mock) 
        except Exception as e:
            self.fail(f"effectuerMaintenance() a levé une exception inattendue : {e}")
            
        # Vérification que le rapport a été mis à jour
        self.assertTrue(resultat)
        self.assertIn("Maintenance complète du véhicule effectuée.", self.maintenance.rapport)
        self.assertIn("prêt à être récupéré", self.maintenance.rapport)
        

if __name__ == "__main__":
    unittest.main()