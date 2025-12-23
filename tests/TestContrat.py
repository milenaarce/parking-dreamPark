"""
TestContrat.py
Auteur: Milena Arce
---------------
Tests unitaires pour la classe Contrat.
Ces tests vérifient la création, la rupture et l’état d’un contrat.
"""

import unittest
from model.Contrat import Contrat
from datetime import date

class TestContrat(unittest.TestCase):
    """
    Classe de tests unitaires pour la classe Contrat.
    """
    
    def setUp(self):
        """Initialise les objets utilisés dans les tests."""
        self.contrat_actif = Contrat(date(2025, 1, 1), date(2025, 12, 31), estEnCours=True)
        self.contrat_inactif = Contrat(date(2024, 1, 1), date(2024, 12, 31), estEnCours=False)
        
    def tearDown(self):
        """Nettoie les objets après chaque test."""
        pass

    def test_creation_contrat(self):
        """Vérifie la création correcte d’un contrat."""
        self.assertTrue(self.contrat_actif.estEnCours)
        self.assertEqual(self.contrat_actif.dateDebut, date(2025, 1, 1))
        self.assertEqual(self.contrat_actif.dateFin, date(2025, 12, 31))
        self.assertFalse(self.contrat_inactif.estEnCours)
    
    def testRompreContrat(self):
        """Teste la rupture d’un contrat actif et la tentative de rupture d’un contrat déjà inactif."""
        # Contrat actif
        resultat = self.contrat_actif.rompreContrat()

        self.assertFalse(self.contrat_actif.estEnCours)
        self.assertTrue(resultat)
        
        # Contrat inactif
        resultat = self.contrat_inactif.rompreContrat()
        
        self.assertFalse(self.contrat_inactif.estEnCours) # Doit rester False
        self.assertFalse(resultat)

if __name__ == "__main__":
    unittest.main()


