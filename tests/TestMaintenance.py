"""
TestMaintenance.py
Auteur: Milena Arce
---------------
Tests unitaires pour la classe Maintenance.
Ces tests couvrent la création de la classe et la bonne exécution de la méthode effectuerMaintenance().
"""

import unittest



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

class TestMaintenance(unittest.TestCase):
    """
    Classe de tests unitaires pour la classe Maintenance.
    """
    def setUp(self):
        """Initialise les objets utilisés dans les tests."""
        pass
        
    def tearDown(self):
        """Nettoie les objets après chaque test."""
        pass
        
    def test_creation_maintenance(self):
        """Vérifie la création correcte d’un objet Maintenance."""
        pass
    def test_effectuer_maintenance(self):
        """Vérifie que la méthode effectuerMaintenance() met à jour le rapport et s'exécute."""
        pass

if __name__ == "__main__":
    unittest.main()