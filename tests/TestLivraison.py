"""
TestLivraison.py
Auteur: Milena Arce
---------------
Tests unitaires pour la classe Livraison.
Ces tests vérifient la création d’une livraison et le bon déroulement de la méthode effectuerLivraison().
"""

import unittest


# MOCKS
class MockVoiture:
    def __init__(self, imma, estDansParking=True):
        self.immatriculation = imma
        self.estDansParking = estDansParking
        
class MockVoiturier:
    def __init__(self, num):
        self.numVoiturier = num

    def livrerVoiture(self, v, dateLiv, heure): 
        pass

class TestLivraison(unittest.TestCase):
    """
    Classe de tests unitaires pour la classe Livraison.
    """
    
    def setUp(self):
        """Initialise les objets utilisés dans les tests."""
        pass
   
    def tearDown(self):
        """Nettoie les objets après chaque test."""
        pass
    
    def test_creation_livraison(self):
        """Vérifie la création correcte d’un objet Livraison."""
        pass

    def test_effectuer_livraison_avec_voiturier(self):
        """Vérifie que effectuerLivraison appelle bien livrerVoiture du voiturier."""
        pass
        
    def test_effectuer_livraison_sans_voiturier(self):
        """Vérifie l'échec si aucun voiturier n'est assigné."""
        

if __name__ == "__main__":
    unittest.main()