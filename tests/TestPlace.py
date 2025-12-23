"""
TestPlace.py
Auteur : Susana Granados
------------------------

Spécification des tests pour la classe Place.
Conformément à la Partie 0, ce document décrit uniquement les tests prévus,
sans implémentation.
"""

import unittest


class TestPlace(unittest.TestCase):
    """
    Spécification des tests pour la classe Place.
    """
    def setUp(self):
       
        pass

    def tearDown(self):
        pass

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
      
        pass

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
        pass

if __name__ == "__main__":
    unittest.main()