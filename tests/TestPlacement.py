"""
TestPlacement.py
Auteur : Susana Granados
------------------------

Spécification des tests pour la classe Placement.
Conformément à la Partie 0, ce document décrit uniquement les tests prévus,
sans implémentation.
"""

import unittest


class TestPlacement(unittest.TestCase):
    """
    Spécification des tests pour la classe Placement.
    """
    def setUp(self):
       pass

    def tearDown(self):
        pass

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
        
        pass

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
        pass

   
if __name__ == "__main__":
    unittest.main()