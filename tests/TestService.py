"""
TestService.py
Auteur: Milena Arce
---------------
Tests unitaires pour la classe Service.
Ces tests vérifient la création correcte d’un service et la cohérence des attributs.
"""

import unittest
from datetime import date
from model.Service import Service
from abc import ABC


class ConcreteServiceMock(Service):
    """
    Classe concrète Mock pour pouvoir tester les attributs hérités de Service
    """
    def __init__(self, date_demande, date_service, rapport):
        super().__init__(date_demande, date_service, rapport)
    
    def executer_service(self):
        return "Service exécuté"



class TestService(unittest.TestCase):
    """
    Classe de tests unitaires pour la classe Service.
    """
    
    def setUp(self):
        """Initialise un objet Mock pour les tests d'attributs."""
        self.date_demande = date(2025, 4, 10)
        self.date_service = date(2025, 4, 15)
        self.rapport = "Service test réussi"
        
        self.service_mock = ConcreteServiceMock(self.date_demande, self.date_service, self.rapport)
        
    def tearDown(self):
        """Nettoie les objets après chaque test."""
        pass
    
    def test_creation_service_abstraite_impossible(self):
        """Vérifie que la classe Service ne peut pas être instanciée directement."""
        with self.assertRaises(TypeError):
            Service(self.date_demande, self.date_service, self.rapport)
    
    def test_creation_service_concrete_mock(self):
        """Vérifie la création correcte d’un objet héritant de Service."""
        self.assertEqual(self.service_mock.dateDemande, self.date_demande)
        self.assertEqual(self.service_mock.dateService, self.date_service)
        self.assertEqual(self.service_mock.rapport, self.rapport)
        
    def test_methode_abstraite_existe(self):
        """Vérifie que la classe Mock a bien implémenté la méthode abstraite."""
        self.assertEqual(self.service_mock.executer_service(), "Service exécuté")
    
    
if __name__ == "__main__":
    unittest.main()

   