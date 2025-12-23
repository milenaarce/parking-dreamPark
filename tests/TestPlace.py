"""
TestPlace.py
Auteur : Susana Granados
------------------------

Spécification des tests pour la classe Place.
Conformément à la Partie 0, ce document décrit uniquement les tests prévus,
sans implémentation.
"""

import unittest
from model.Place import Place
from model.Placement import Placement
from model.Voiture import Voiture

class TestPlace(unittest.TestCase):
    """
    Spécification des tests pour la classe Place.
    """
    def setUp(self):
       
        self.v1 = Voiture(1.5, 4.2, "ABC123", True, "Propriétaire 1")
        self.v2 = Voiture(1.5, 4.2, "DEF456", False, "Propriétaire 2")
        
        self.place_libre = Place(1, 0, 5.0, 2.0, True)
        self.place_occupee = Place(2, 1, 5.0, 2.0, False)
        
       
        self.p1 = Placement("2025-01-01", None, True)
        self.p2 = Placement("2025-01-02", None, True)

    def tearDown(self):
        self.v1 = None
        self.v2 = None
        self.place_libre = None
        self.place_occupee = None
        self.p1 = None
        self.p2 = None

    def test_creation_Place(self):
        """
        Test :Création d'une Place.

        Objectif :
        ----------
        Vérifier que les attributs sont correctement initialisés lors de la création
        d'un objet Place.

        Le test vérifie :
        - que numero, niveau, longeur et hauteur sont correctement affectés ;
        - que estLibre correspond à la valeur fournie lors de l'initialisation.
        """
      
        self.assertEqual(self.place_libre.numero, 1)
        self.assertEqual(self.place_libre.niveau, 0)
        self.assertEqual(self.place_libre.longeur, 5.0)
        self.assertEqual(self.place_libre.hauteur, 2.0)
        self.assertTrue(self.place_libre.estLibre)
        

        self.assertEqual(self.place_occupee.numero, 2)
        self.assertEqual(self.place_occupee.niveau, 1)
        self.assertEqual(self.place_occupee.longeur, 5.0)
        self.assertEqual(self.place_occupee.hauteur, 2.0)
        self.assertFalse(self.place_occupee.estLibre)

    def test_addPlacementP(self):
        """
        Test : Appel de addPlacementP avec un Placement valide.

        Objectif :
        ----------
        Vérifier que la méthode addPlacementP se comporte comme attendu
        lorsqu'on associe un Placement à la Place.

        Préconditions :
        ---------------
        - une Place est créée et est libre
        - un Placement valide est créé

        Postconditions attendues :
        --------------------------
        - la méthode retourne True si la place est libre et le placement est ajouté.
        - la méthode retourne False si la place est déjà occupée.
        """
        self.result_libre = self.place_libre.addPlacementP(self.p1)
        self.assertTrue(self.result_libre)
        self.assertEqual(self.place_libre.placement, self.p1)
        self.assertFalse(self.place_libre.estLibre)

        self.result_occupee = self.place_occupee.addPlacementP(self.p2)
        self.assertFalse(self.result_occupee)

if __name__ == "__main__":
    unittest.main()