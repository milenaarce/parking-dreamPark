"""
TestAcces.py
Auteur : Susana Granados
------------------------

Spécification des tests pour la classe Acces.
"""

import unittest
from model.Acces import Acces
from model.Voiture import Voiture
from model.Camera import Camera
from model.Borne_ticket import Borne_ticket
from model.Panneau_affichage import Panneau_affichage
from model.Teleporteur import Teleporteur
from model.Parking import Parking

class TestAcces(unittest.TestCase):
    """
    Spécification des tests pour la classe Acces.
    """
    def setUp(self):
       
        self.v = Voiture(1.5, 4.2, "ABC123", False, "Jean Dupont")
        
       
        self.client = type('Client', (), {'maVoiture': self.v, 'nom': 'Jean Dupont'})()
        
        self.cam = Camera()
        self.borne = Borne_ticket()
        self.panneau = Panneau_affichage()
        self.telE = Teleporteur()
        self.telS = Teleporteur()
        
        # Initialisation du Parking (Singleton)
        self.parking = Parking()
        self.parking.places = [] 
       
        self.acces = Acces(self.cam, self.borne, self.panneau, self.telE, self.telS)
        self.acces.monParking = self.parking 

    def tearDown(self):
        self.v = None
        self.client = None
        self.acces = None

    def test_actionerCamera(self):
        """
        Vérifier que actionerCamera retourne la voiture du client.
        """
        self.result_camera = self.acces.actionerCamera(self.client)
        self.assertIsInstance(self.result_camera, Voiture)
        self.assertEqual(self.result_camera.immatriculation, "ABC123")

    def test_actionerPanneau(self):
        """
        Vérifier que actionerPanneau retourne l'affichage textuel.
        """
        self.result_panneau = self.acces.actionerPanneau()
        self.assertIsInstance(self.result_panneau, str)
        self.assertIn("places disponibles", self.result_panneau)

    def test_lancerProcedureEntree(self):
        """
        Vérifier la procédure d'entrée complète.
        """
        # Cas 1. Parking plein
        self.result_entree = self.acces.lancerProcedureEntree(self.client)
        self.assertEqual(self.result_entree, "Parking plein")
        
        # Cas 2. Avec une place disponible
        from model.Place import Place
        p = Place(1, 0, 5.0, 2.0, True)
        self.parking.places.append(p)
        
        self.result_entree = self.acces.lancerProcedureEntree(self.client)
        self.assertEqual(self.result_entree, "Entrée réussie")

if __name__ == "__main__":
    unittest.main()