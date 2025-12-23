"""
Acces.py
Auteur: Susana Garandos
-----------------------

Ce module contient La classe Acces.
"""

class Acces():
    """
    Classe représentant une Une Acces.
    """

    def __init__(self, camera, borne, panneau, telEntree, telSortie):
        """
        Un accès du parking agrège plusieurs composants :
        - une Camera
        - deux Teleporteur (TelEntree et TelSortie)
        - une BorneTicket 
        - un  Panneau Afichage

        Attributs
        ---------
        """
        self.maCamera = camera
        self.maBorne = borne
        self.monPanneau = panneau
        self.TelEntree = telEntree
        self.TelSortie = telSortie

    def actionerCamera(self, c):
        """
        Permet de d´activer la camera.

        Paramètres
        ----------
        c : Client
            Objet de la classe Client.

        Retourne
        --------
        Voiture
             Voiture qui accède au parking.
        """
        voiture = c.maVoiture

        hauteur = self.maCamera.capturerHauteur(voiture)
        longueur = self.maCamera.capturerLongueur(voiture)
        immat = self.maCamera.capturerImmatr(voiture)

        print(f"[CAMERA] Hauteur={hauteur}, Longueur={longueur}, Immat={immat}")
        return voiture
    
    def actionerPanneau(self):
        """
        Permet de d´activer la panneau.

        Paramètres
        ----------
        Retourne
        --------
        String
             L´affichage du panneau.
        """
        message = self.monPanneau.afficherNbPlacesDisponibles(self.monParking)
        print(f"[PANNEAU] {message}")

        return message
    
    def lancerProcedureEntree(self, c):
        """
        Permet de d´executer l´entreedu voiture.

        Paramètres
        ----------
        c : Client
            Objet de la classe Client.

        Retourne
        --------
        String
             resultat attendue de la procedureEntree.
        """
        print("[ACCES] Iniciando procedure d'entrée")

        # 1. Cámara captura info
        voiture = self.actionerCamera(c)
        
        place = self.monParking.rechercherPlace(voiture)
    
        if place is None:
            return "Parking plein"

        # 2. Panneau muestra plazas
        self.actionerPanneau()

        # 3. Teleporteur encuentra una plaza y coloca el auto
        placement = self.TelEntree.teleporterVoiture(voiture, place)

        print(f"[TELEPORTEUR] Vehículo colocado en {placement}")

        # 4. Borne genera ticket
        ticket = self.maBorne.delivrerTicket(c)

        print(f"[BORNE] Ticket: {ticket}")

        return "Entrée réussie"
    