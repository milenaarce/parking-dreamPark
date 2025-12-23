"""
TestVoiturier.py
Auteur: Milena Arce
---------------
Tests unitaires pour la classe Voiturier.
Ces tests vérifient la création d’un voiturier et le bon fonctionnement de la méthode livrerVoiture().
"""

import unittest


# MOCK de la classe Voiture pour simuler son comportement et ses attributs
class MockVoiture:
    def __init__(self, imma, hauteur, longueur, estDansParking=False):
        pass

    def clear(self):
        pass
    

class TestVoiturier(unittest.TestCase):
    """
    Classe de tests unitaires pour la classe Voiturier.
    """
    
    def setUp(self):
        """Initialise les objets utilisés dans les tests."""
        pass
    def tearDown(self):
        """Nettoie les objets après chaque test."""
        pass
        
    def test_creation_voiturier(self):
        """Vérifie la création correcte d’un objet Voiturier."""
        pass
    
    def test_livrer_voiture_succes(self):
        """Vérifie que la livraison d'une voiture garée réussit et met à jour son état."""
        pass

    def test_livrer_voiture_echec_pas_dans_parking(self):
        """Vérifie que la livraison d'une voiture déjà dehors échoue."""
        pass
if __name__ == "__main__":
    unittest.main()
