"""
TestTeleporteur.py
Auteur : Susana Granados
------------------------

Spécification des tests pour la classe Teleporteur.
Conformément à la Partie 0, ce document décrit uniquement les tests prévus,
sans implémentation.
"""

import unittest


class TestTeleporteur(unittest.TestCase):
    """
    Spécification des tests pour la classe Teleporteur.
    """
    def setUp(self):
        pass

    def tearDown(self):
        pass

    def test_teleporterVoiture(self):
        """
        Test : Appel de teleporterVoiture(v, p).

        Objectif :
        ----------
        Vérifier que le téléporteur peut faire entrer une voiture dans le parking
        en lui attribuant une place.
        """
        pass

    def test_teleporterVoitureSuperAbonne(self):
        """
        Test : Appel de teleporterVoitureSuperAbonne(v).

        Objectif :
        ----------
        Vérifier que le téléporteur gère correctement l'entrée
        d'une voiture appartenant à un client super abonné.
        """
        pass

    def test_lancerProcedureEntree(self):
        """
        Test : Appel de lancerProcedureEntree(c).

        Objectif :
        ----------
        Vérifier que le téléporteur exécute correctement la procédure
        d’entrée complète pour un Client donné.
        """
        pass

if __name__ == "__main__":
    unittest.main()