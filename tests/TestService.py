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
        pass


class TestService(unittest.TestCase):
    """
    Classe de tests unitaires pour la classe Service.
    """
    
    def setUp(self):
        """Initialise un objet Mock pour les tests d'attributs."""
        pass
    def tearDown(self):
        """Nettoie les objets après chaque test."""
        pass
    
    def test_creation_service_abstraite_impossible(self):
        """Vérifie que la classe Service ne peut pas être instanciée directement."""
        pass
    def test_creation_service_concrete_mock(self):
        """Vérifie la création correcte d’un objet héritant de Service."""
        pass
    def test_methode_abstraite_existe(self):
        """Vérifie que la classe Mock a bien implémenté la méthode abstraite."""
        pass
    
if __name__ == "__main__":
    unittest.main()

   