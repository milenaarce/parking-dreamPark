"""
TestEntretien.py
Auteur: Milena Arce
---------------
Tests unitaires pour la classe Entretien.
Ces tests vérifient l’instanciation de la classe et le bon fonctionnement de la méthode effectuerEntretien().
"""

import unittest
from datetime import date
from model.Entretien import Entretien

class TestEntretien(unittest.TestCase):
    """
    Classe de tests unitaires pour la classe Entretien.
    """
    
    def setUp(self):
        """Initialise les objets utilisés dans les tests."""
        self.date_demande = date(2025, 1, 15)
        self.date_service = date(2025, 1, 20)
        self.rapport_initial = "L'entretien est en cours de planification."
        
        self.entretien = Entretien(
            self.date_demande, 
            self.date_service, 
            self.rapport_initial
        )
    
    def tearDown(self):
        """Nettoie les objets après chaque test."""
        pass
    
    def test_creation_entretien(self):
        """Vérifie la création correcte d’un objet Entretien."""
        self.assertEqual(self.entretien.dateDemande, self.date_demande)
        self.assertEqual(self.entretien.dateService, self.date_service)
        self.assertEqual(self.entretien.rapport, self.rapport_initial)

    def test_effectuer_entretien(self):
        """Vérifie que le rapport est mis à jour après l'exécution du service."""
        
        # 1. Vérification du rapport initial
        self.assertNotEqual(self.entretien.rapport, "Entretien effectué avec succès.")
        
        # 2. Exécution du service
        resultat = self.entretien.effectuerEntretien()
        
        # 3. Vérification du nouveau rapport
        self.assertTrue(resultat)
        self.assertIn("Entretien effectué avec succès.", self.entretien.rapport)
        
if __name__ == "__main__":
    unittest.main()     
    
    
    