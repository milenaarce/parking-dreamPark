"""
TestClient.py
Auteur: Milena Arce
---------------
Tests unitaires pour la classe Client.

"""

import unittest
from unittest.mock import Mock, patch
from model.Abonnement import Abonnement
from model.Client import Client
from model.Entretien import Entretien
from datetime import date

# MOCKS (Simulent les dépendances)
class MockVoiture:
    """ 
    Mock Voiture : Doit être capable d'être instanciée par Client.nouvelleVoiture
    """
    def __init__(self, hauteur: float, longueur: float, immatriculation: str, proprietaire: Client, estDansParking: bool = False):
        """Cronstucteur de la classe mock représentant la classe voiture."""
        self.hauteur = hauteur
        self.longueur = longueur
        self.immatriculation = immatriculation
        self.proprietaire = proprietaire
        self.estDansParking = estDansParking
        self.historiquePlacements = [] # Ajout pour éviter les erreurs si la méthode est appelée

    def addPlacement(self, p):
        """Ajoute un placement à l'historique de la voiture."""
        self.historiquePlacements.append(p)
        

class MockAcces:
    """
    Mock Acces : Simule le processus complet d'entrée
    """
    def __init__(self, place_retournee="P1", lance_entree=True):
        """Cronstucteur de la classe mock représentant la classe Acces."""
        self._place_retournee = place_retournee 
        self.entree_lancee = False
        
    def lancerProcedureEntree(self, client: Client) -> str:
        """Simule l'appel de toutes les sous-méthodes par l'accès"""
        self.entree_lancee = True
        return self._place_retournee


class MockEntretien(Mock):
    """
    Mock Entretien (et autres services) : Nécessaire pour les imports
    """
    def __init__(self, dateDemande, dateService, rapport, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.dateDemande = dateDemande
        self.dateService = dateService
        self.rapport = rapport

class MockLivraison(Mock):
    """
    Mock Livraison (et autres services) : Nécessaire pour les imports
    """
    def __init__(self, dateDemande, dateService, heure, adresseLiv, rapport, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.dateDemande = dateDemande
        self.dateService = dateService
        self.heure = heure
        self.adresseLiv = adresseLiv
        self.rapport = rapport
        
# TESTS UNITAIRES de la classe Client

# Patch des dépendances pour les tests qui instancient ces classes
@patch('model.Client.Voiture', new=MockVoiture)
@patch('model.Client.Entretien', new=MockEntretien)
@patch('model.Client.Livraison', new=MockLivraison)
class TestClient(unittest.TestCase):
    """
    Classe de tests unitaires pour la classe Client.
    """
    
    def setUp(self):
        """Initialise les objets utilisés dans les tests."""
        # Initialisations abonnements
        self.abonnement_super = Abonnement(libelle="Super abonné", prix=50.0, estPackGar=True)
        self.abonnement_classique = Abonnement(libelle="Classique", prix=25.0, estPackGar=False)
        
        # Initialisations clients
        self.client1 = Client(nom= "Alice Dupont", adresse="10 rue des Lilas")
        self.client2 = Client(nom= "Lucie Dupont", adresse="20 rue des Lilas")
        self.client3 = Client(nom= "Thomas Durand", adresse="30 rue des Roses")
        
        # Pour les tests d'entrée, ajoutons une voiture au client1 (test de nouvelle voiture dans la fonction testNouvelleVoiture())
        self.client1.nouvelleVoiture("AB-123-CD", 1.6, 4.2)
        self.client2.nouvelleVoiture("EF-456-GH", 1.8, 4.5)

    def tearDown(self):
        """Nettoie les objets après chaque test."""
        pass
        
    def test_creation_client(self):
        """Vérifie la création correcte d'un abonnement."""
        self.assertEqual(self.client1.nom, "Alice Dupont")
        self.assertFalse(self.client1.estAbonne)
        self.assertFalse(self.client1.estSuperAbonne)
        self.assertEqual(self.client1.nbFrequentations, 0)
        self.assertIsNone(self.client1.monAbonnement)
        self.assertIsNone(self.client3.maVoiture)
        
    def testSAbonner(self):
        """Teste l’abonnement d’un client (Supper abonné et classique)."""
        # 1. Abonnement super abonné
        self.client1.sAbonner(self.abonnement_super)
        
        self.assertTrue(self.client1.estAbonne)
        self.assertTrue(self.client1.estSuperAbonne)
        self.assertIs(self.client1.monAbonnement, self.abonnement_super)
        
        # 2. Abonnement clasique
        self.client2.sAbonner(self.abonnement_classique)
        
        self.assertTrue(self.client2.estAbonne)
        self.assertFalse(self.client2.estSuperAbonne)
        self.assertIs(self.client2.monAbonnement, self.abonnement_classique)
        
    def testSeDesabonner(self):
        """Teste la désinscription d’un client."""
        # 1. Désabonnement super abonné
        self.client3.sAbonner(self.abonnement_super)
        self.client3.seDesabonner()
        self.assertFalse(self.client3.estAbonne)
        self.assertFalse(self.client3.estSuperAbonne)
        self.assertIsNone(self.client3.monAbonnement)
        
        # 2. Désabonnement abonné
        self.client3.sAbonner(self.abonnement_classique)
        self.client3.seDesabonner()
        self.assertFalse(self.client3.estAbonne)
        self.assertFalse(self.client3.estSuperAbonne)
        self.assertIsNone(self.client3.monAbonnement)
        
        
    def testNouvelleVoiture(self): 
        """Teste l’ajout d’une nouvelle voiture au compte client."""
        self.assertEqual(self.client1.maVoiture.immatriculation, "AB-123-CD")
        self.assertEqual(self.client1.maVoiture.hauteur, 1.6)
        self.assertEqual(self.client1.maVoiture.longueur, 4.2)
        self.assertFalse(self.client1.maVoiture.estDansParking)
        self.assertIs(self.client1.maVoiture.proprietaire, self.client1)
    
        
    def testDemanderServices(self):
        """Teste la demande des différents services (Entretien, Maintenance, Livraison)."""
        
        # Définition des arguments nécessaires pour demanderLivraison
        date_test = date(2026, 1, 1)
        heure_test = 14
        adresse_test = "Adresse de test"
        
        # Test 1 : Client non abonné (doit échouer)
        service_echec1 = self.client1.demanderEntretien()
        self.assertIsNone(service_echec1)
        self.assertEqual(len(self.client1.mesServices), 0)
        
        service_echec2 = self.client1.demanderMaintenance()
        self.assertIsNone(service_echec2)
        self.assertEqual(len(self.client1.mesServices), 0)
        
        service_echec3 = self.client1.demanderLivraison(date_test, heure_test, adresse_test)
        self.assertIsNone(service_echec3)
        self.assertEqual(len(self.client1.mesServices), 0)
        
        # Test 2 : Client abonné
        self.client1.sAbonner(self.abonnement_classique)
        
        # 2a. Demande d'Entretien
        service_entretien = self.client1.demanderEntretien()
        self.assertIsNotNone(service_entretien)
        self.assertIsInstance(service_entretien, MockEntretien)
        self.assertEqual(len(self.client1.mesServices), 1)
        
        # 2b. Demande de Maintenance
        service_maintenance = self.client1.demanderMaintenance()
        self.assertIsNotNone(service_maintenance)
        self.assertEqual(len(self.client1.mesServices), 2)
        
        # 2c. Demande de Livraison
        date_liv = date(2026, 1, 1)
        service_livraison = self.client1.demanderLivraison(date_liv, 14, "5 Rue du Parc")
        self.assertIsNotNone(service_livraison)
        self.assertIsInstance(service_livraison, MockLivraison)
        self.assertEqual(len(self.client1.mesServices), 3)
        self.assertEqual(service_livraison.dateService, date_liv)
        self.assertEqual(service_livraison.heure, 14)
    
    def testEntrerParking_Disponible(self):
        """Teste le scénario d'entrée avec place disponible."""
        acces = MockAcces(place_retournee="P1")
        frequentation_avant = self.client1.nbFrequentations
        
        # Simule l'entrée
        place = self.client1.entrerParking(acces)
        
        # Vérification des assertions
        self.assertEqual(place, "P1")
        self.assertTrue(acces.entree_lancee)
        self.assertEqual(self.client1.nbFrequentations, frequentation_avant + 1)
        self.assertTrue(self.client1.maVoiture.estDansParking)
        
    def testEntrerParking_Plein(self):
        """Teste le scénario d'entrée si le parking est plein."""
        acces = MockAcces(place_retournee="Parking plein")
        frequentation_avant = self.client1.nbFrequentations
        
        # Simule l'entrée
        place = self.client1.entrerParking(acces)
        
        # Vérification des assertions
        self.assertEqual(place, "Parking plein")
        self.assertTrue(acces.entree_lancee)
        self.assertEqual(self.client1.nbFrequentations, frequentation_avant) # Ne doit pas augmenter
        self.assertFalse(self.client1.maVoiture.estDansParking)
        
    def testEntrerParking_SansVoiture(self):
        """Teste le scénario si le client n'a pas de voiture enregistrée."""
        client_sans_voiture = Client(nom="Test", adresse="Test")
        acces = MockAcces(place_retournee="P1")

        resultat = client_sans_voiture.entrerParking(acces)
        self.assertEqual(resultat, "Erreur: Le client n'a pas de voiture enregistrée.")
        self.assertFalse(acces.entree_lancee)
        

if __name__ == "__main__":
    unittest.main()