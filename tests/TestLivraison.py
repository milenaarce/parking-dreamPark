"""
TestLivraison.py
Auteur: Milena Arce
---------------
Tests unitaires pour la classe Livraison.
Ces tests vérifient la création d’une livraison et le bon déroulement de la méthode effectuerLivraison().
"""

import unittest
from datetime import date
from model.Livraison import Livraison
from unittest.mock import Mock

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
        self.date_demande = date(2025, 2, 5)
        self.date_service = date(2025, 2, 6)
        self.heure_service = 14
        self.adresse = "12 avenue Victor Hugo"
        self.rapport_initial = "En attente de prise en charge"
        
        self.voiture_mock = MockVoiture("XYZ-789", estDansParking=True)
        
        self.voiturier_mock_unittest = Mock(spec=MockVoiturier) 
        self.voiturier_mock_unittest.numVoiturier = 101
        
        self.voiturier_mock_unittest.livrerVoiture.return_value = True

        self.livraison = Livraison(
            self.date_demande, 
            self.date_service, 
            self.heure_service, 
            self.adresse, 
            self.rapport_initial,
            voiturier = self.voiturier_mock_unittest,
            voitureALivrer = self.voiture_mock
        )    
    
    def tearDown(self):
        """Nettoie les objets après chaque test."""
        pass
    
    def test_creation_livraison(self):
        """Vérifie la création correcte d’un objet Livraison."""
        self.assertEqual(self.livraison.dateDemande, self.date_demande)
        self.assertEqual(self.livraison.dateService, self.date_service)
        self.assertEqual(self.livraison.heure, self.heure_service)
        self.assertEqual(self.livraison.adresseLiv, self.adresse)
        self.assertEqual(self.livraison.rapport, self.rapport_initial)
        self.assertIs(self.livraison.monVoiturier, self.voiturier_mock_unittest)
        self.assertIs(self.livraison.voitureALivrer, self.voiture_mock)

    def test_effectuer_livraison_avec_voiturier(self):
        """Vérifie que effectuerLivraison appelle bien livrerVoiture du voiturier."""
        
        # 1. Exécution de la méthode
        resultat = self.livraison.effectuerLivraison()
        
        # 2. Vérification que la méthode du Voiturier a été appelée
        self.voiturier_mock_unittest.livrerVoiture.assert_called_once_with(
            self.voiture_mock, 
            self.date_service, 
            self.heure_service
        )
        
        # 3. Vérification du résultat et du rapport
        self.assertTrue(resultat)
        self.assertIn("Livraison effectuée avec succès", self.livraison.rapport)
        self.assertIn(str(self.adresse), self.livraison.rapport)
        
    def test_effectuer_livraison_sans_voiturier(self):
        """Vérifie l'échec si aucun voiturier n'est assigné."""
        self.livraison.monVoiturier = None # Retire le voiturier
        resultat = self.livraison.effectuerLivraison()
        self.assertFalse(resultat)
        self.assertIn("Voiturier ou Voiture non assigné", self.livraison.rapport)

if __name__ == "__main__":
    unittest.main()