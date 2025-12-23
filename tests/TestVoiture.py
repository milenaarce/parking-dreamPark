"""
TestVoiture.py
Auteur : Susana Granados
------------------------

Spécification des tests pour la classe Voiture.
Conformément à la Partie 0, ce document décrit uniquement les tests prévus,
sans implémentation.
"""

import unittest

class TestVoiture(unittest.TestCase):
    """
    Spécification des tests pour la classe Voiture.
    """
    def setUp(self):
        pass

    def tearDown(self):
        pass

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
        pass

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
        pass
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
        pass

if __name__ == "__main__":
    unittest.main()