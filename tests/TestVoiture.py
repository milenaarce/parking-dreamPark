"""
TestVoiture.py
Auteur : Susana Granados
------------------------

Spécification des tests pour la classe Voiture.
Conformément à la Partie 0, ce document décrit uniquement les tests prévus,
sans implémentation.
"""

import unittest
from model.Voiture import Voiture
from model.Placement import Placement

class TestVoiture(unittest.TestCase):
    """
    Spécification des tests pour la classe Voiture.
    """
    def setUp(self):
        self.v = Voiture(1.5, 4.2, "ABC123", False, "Jean Dupont")
        self.p = Placement("2025-01-01", None, True)
        self.p2 = None

    def tearDown(self):
        self.v = None
        self.p = None
        self.p2 = None

    def test_creation_voiture(self):
        """
        Test : Création d'une voiture.

        Objectif :
        ----------
        Vérifier que les attributs sont correctement initialisés.

        Le test vérifie :
        - que la hauteur et la longueur correspondent aux valeurs fournies ;
        - que l'immatriculation est correctement enregistrée ;
        - que l'état estDansParking correspond à la valeur fournie.
        """
        self.assertEqual(self.v.hauteur, 1.5)
        self.assertEqual(self.v.longueur, 4.2)
        self.assertEqual(self.v.immatriculation, "ABC123")
        self.assertFalse(self.v.estDansParking)

    def test_addPlacementV_valide(self):
        """
        Test : Appel de addPlacementV avec un placement valide.

        Objectif :
        ----------
        Vérifier le comportement attendu du seul méthode de la classe Voiture.

        Préconditions :
        ---------------
        - un Placement valide est fourni.

        Postconditions attendues :
        --------------------------
        - la méthode retourne True ou False selon l'état estDansParking 
        """
        self.v.estDansParking = True
        result = self.v.addPlacementV(self.p)
        self.assertTrue(result)
        self.assertIn(self.p, self.v.placements)

    def test_addPlacementV_invalide(self):
        """
        Test : Appel de addPlacementV avec None.

        Objectif :
        ----------
        Définir le comportement attendu lorsqu'un argument invalide est fourni.

        Résultat attendu :
        ------------------
        - une erreur doit être signalée (ValueError ou équivalent),
          OU la méthode doit ignorer l'appel (selon la décision de conception).
        - aucune modification de l'état de la voiture.
        """
        self.v.estDansParking = False
        estAvant = self.v.estDansParking
        
        result = self.v.addPlacementV(self.p2)
        
        self.assertFalse(result)
        self.assertEqual(self.v.estDansParking, estAvant)

if __name__ == "__main__":
    unittest.main()