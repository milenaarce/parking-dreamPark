"""
TestPanneauAffichage.py
Auteur : Susana Granados
------------------------

Spécification des tests pour la classe Panneau_affichage.
Conformément à la Partie 0, ce document décrit uniquement les tests prévus,
sans implémentation.
"""

import unittest


class TestPanneauAffichage(unittest.TestCase):
    """
    Spécification des tests pour la classe Panneau_affichage.
    """
    def setUp(self):
        pass

    def tearDown(self):
        pass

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
        pass
if __name__ == "__main__":
    unittest.main()