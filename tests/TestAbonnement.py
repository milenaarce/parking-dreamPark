"""
TestAbonnement.py
Auteur: Milena Arce
---------------
Tests unitaires pour la classe Abonnement.
Ces tests vérifient la création d'un abonnement, l'ajout de contrats et la cohérence des attributs.
"""

import unittest
from model.Abonnement import Abonnement
from model.Contrat import Contrat
from datetime import date

class TestAbonnement(unittest.TestCase):
    """
    Classe de tests unitaires pour la classe Abonnement.
    """
    
    def setUp(self):
        """Initialise les objets utilisés dans les tests."""
        self.abonnement_super = Abonnement("Super abonné", 50.0, estPackGar=True)
        self.abonnement_classique = Abonnement("Classique", 25.0, estPackGar=False)
        
        self.contrat1 = Contrat(date(2025, 1, 1), date(2025, 12, 31), True)
        self.contrat2 = Contrat(date(2026, 1, 1), date(2026, 12, 31), True)
    
    def tearDown(self):
        """Nettoie les objets après chaque test."""
        pass
        
    def test_creation_abonnement(self):
        """Vérifie la création correcte d'un abonnement."""
        # 1. Super abonné (Pack Garanti)
        self.assertEqual(self.abonnement_super.libelle, "Super abonné")
        self.assertEqual(self.abonnement_super.prix, 50.0)
        self.assertTrue(self.abonnement_super.estPackGar)
        self.assertEqual(len(self.abonnement_super.contrats), 0)
        
        # 2. Classique
        self.assertEqual(self.abonnement_classique.libelle, "Classique")
        self.assertEqual(self.abonnement_classique.prix, 25.0)
        self.assertFalse(self.abonnement_classique.estPackGar)
        self.assertEqual(len(self.abonnement_classique.contrats), 0)
        
    
    def testAddContrat(self):
        """Teste l'ajout d'un contrat dans l'abonnement."""
        # 1. Ajout sur abonnement super abonné
        self.abonnement_super.addContrat(self.contrat1)
        self.assertEqual(len(self.abonnement_super.contrats), 1)
        self.assertIs(self.abonnement_super.contrats[0], self.contrat1)
        
        # Ajout d'un second contrat
        self.abonnement_super.addContrat(self.contrat2)
        self.assertEqual(len(self.abonnement_super.contrats), 2)
        self.assertIs(self.abonnement_super.contrats[1], self.contrat2)

        # 2. Ajout sur l'abonnement classique
        self.abonnement_classique.addContrat(self.contrat1)
        self.assertEqual(len(self.abonnement_classique.contrats), 1)
        self.assertIs(self.abonnement_classique.contrats[0], self.contrat1)
        

if __name__ == "__main__":
    unittest.main()


