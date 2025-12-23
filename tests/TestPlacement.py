"""
TestPlacement.py
Auteur : Susana Granados
------------------------

Spécification des tests pour la classe Placement.
Conformément à la Partie 0, ce document décrit uniquement les tests prévus,
sans implémentation.
"""

import unittest
from model.Voiture import Voiture
from model.Placement import Placement
from model.Place import Place
from datetime import datetime


class TestPlacement(unittest.TestCase):
    """
    Spécification des tests pour la classe Placement.
    """
    def setUp(self):
        
        self.v = Voiture(1.5, 4.2, "ABC123", False, "Jean Dupont")
        
        self.place = Place(1, 0, 5.0, 2.0, True)

        self.p = Placement("2025-01-01", None, True)
        
        self.p.voiture = self.v
        self.p.place = self.place

    def tearDown(self):
        self.v = None
        self.place = None
        self.p = None

    def test_creation_Placement(self):
        """
        Test : Création d'une Placement.

        Objectif :
        ----------
        Vérifier que les attributs sont correctement initialisés.

        Le test vérifie :
        - que la dateDebout et dateFin correspondent aux valeurs fournies ;
        - que estEnCours = True au début ;
        - que la voiture et la place associées sont correctement enregistrées.
        """
        
        self.assertEqual(self.p.dateDebout, "2025-01-01")
        self.assertIsNone(self.p.dateFin)
        self.assertTrue(self.p.estEnCours)
        self.assertEqual(self.p.voiture, self.v)
        self.assertEqual(self.p.place, self.place)

    def test_partirPlace(self):
        """
        Test : Appel de partirPlace sur un placement en cours.

        Objectif :
        ----------
        Vérifier le comportement du méthode de la classe Placement.

        Préconditions :
        ---------------
        - un Placement valide, avec estEnCours = True et dateFin = None.

        Postconditions attendues :
        --------------------------
        - la méthode fixe dateFin à la date actuelle ;
        - estEnCours passe de True à False ;
        - aucun retour n'est attendu (méthode void) ;
        - l'objet Placement reste cohérent après l'opération.
        """
        self.p.partirPlace()
        self.assertIsNotNone(self.p.dateFin)
        self.assertFalse(self.p.estEnCours)

   
if __name__ == "__main__":
    unittest.main()