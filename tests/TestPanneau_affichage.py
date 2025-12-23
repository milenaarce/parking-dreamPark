"""
TestPanneauAffichage.py
Auteur : Susana Granados
------------------------

Spécification des tests pour la classe Panneau_affichage.
Conformément à la Partie 0, ce document décrit uniquement les tests prévus,
sans implémentation.
"""

import unittest
from model.Panneau_affichage import Panneau_affichage
from model.Place import Place
from model.Parking import Parking

class TestPanneauAffichage(unittest.TestCase):
    """
    Spécification des tests pour la classe Panneau_affichage.
    """
    def setUp(self):
        self.panneau = Panneau_affichage()
        self.place1 = Place(1, 0, 5.0, 2.0, True)
        self.place2 = Place(2, 0, 5.0, 2.0, False)
        self.place3 = Place(3, 0, 5.0, 2.0, True)
        
        
        self.parking = Parking()
        # pour le Singleton
        self.parking.places = [self.place1, self.place2, self.place3]
        self.message = None

    def tearDown(self):
        self.panneau = None
        self.place1 = None
        self.place2 = None
        self.place3 = None
        self.parking = None
        self.message = None

    def test_afficherNbPlacesDisponibles(self):
        """
        Test : Appel de afficherNbPlacesDisponibles(p).

        Objectif :
        ----------
        Vérifier que le panneau affiche correctement le nombre
        de places disponibles dans le parking.

        Préconditions :
        ---------------
        - un Panneau_affichage est créé ;
        - un Parking est créé avec un nombre défini de places,
          certaines libres et d’autres occupées.

        Postconditions attendues :
        --------------------------
        - la méthode retourne une chaîne de caractères ;
        - cette chaîne contient le nombre exact de places libres (ici 2) ;
        - le format du message correspond à la description attendue.
        """
        self.message = self.panneau.afficherNbPlacesDisponibles(self.parking)
        self.assertIsInstance(self.message, str)
        
       
        nb_libres_attendu = sum(1 for p in self.parking.places if p.estLibre)
        
        
        self.assertIn(str(nb_libres_attendu), self.message)
    
        self.assertEqual(self.message, f"Nombre de places disponibles : {nb_libres_attendu}")

if __name__ == "__main__":
    unittest.main()