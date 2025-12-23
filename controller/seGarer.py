"""
seGarer.py
Auteur: Susana Granados
---------------
Implémentation du cas d'utilisation "Se garer".
"""
from datetime import date

from model.Client import Client
from model.Place import Place
from model.Acces import Acces
from model.Parking import Parking
from model.Camera import Camera
from model.Borne_ticket import Borne_ticket
from model.Panneau_affichage import Panneau_affichage
from model.Teleporteur import Teleporteur
from model.Voiturier import Voiturier

def executer_se_garer(client, acces):
    """
    Orchestre le processus d'entrée en utilisant la méthode métier du Client.
    """
    print(f"\n--- Procédure d'entrée pour {client.nom} ---")
    
    if client.maVoiture is None:
        print("[ERREUR] Le client n'a pas de voiture enregistrée.")
        return "Échec : Pas de véhicule"

    # 1. Identification (Caméra)
    acces.actionerCamera(client)
    
    # 2. On utilise la méthode de la classe Client pour gérer l'entrée
    resultat = client.entrerParking(acces)
    
    if resultat == "Parking plein":
        print(acces.monPanneau.afficherNbPlacesDisponibles(acces.monParking))
        print("[ALERTE] Aucune place disponible.")
        return "Parking plein"
    
    # 3. Finalisation (Borne)
    if client.estAbonne:
        print(acces.maBorne.proposerServices())
    else:
        print(acces.maBorne.proposerAbonnements(client, acces.monParking))
        print(acces.maBorne.proposerTypePaiement())

    print(acces.maBorne.delivrerTicket(client))
    
    # Information console
    print(f"[OK] Entrée réussie pour {client.maVoiture.immatriculation}.")
    return "Entrée réussie"


def main(): 
    # Obtenir l'instance unique du Parking
    le_parking = Parking() 
        
    # Ajout d'une petite place (ex: pour citadine)
    p_petite = Place(numero=1, niveau="A", longeur=4.0, hauteur=1.5, estLibre=True)
    # Ajout d'une grande place (ex: pour SUV)
    p_grande = Place(numero=2, niveau="A", longeur=6.0, hauteur=2.5, estLibre=True)
    
    
    le_parking.places.append(p_petite)
    le_parking.places.append(p_grande)

    # Créer l'Accès avec ses composants
    camera_entree = Camera()
    borne_entree = Borne_ticket()
    panneau_entree = Panneau_affichage()
    teleporteur_entree = Teleporteur()
    teleporteur_sortie = Teleporteur()
    mon_acces = Acces(
        camera=camera_entree, 
        borne=borne_entree, 
        panneau=panneau_entree, 
        telEntree=teleporteur_entree, 
        telSortie=teleporteur_sortie
    )

    mon_acces.monParking = le_parking 

    # --- CAS 1 : CLIENT ABONNÉ CLASSIQUE ---
    print("\n--- TEST 1 : ABONNÉ CLASSIQUE ---")
    client_abonne = Client(nom="Jean Normal", adresse="Avenue Verte", estAbonne=True)
    client_abonne.nouvelleVoiture(imma="CLASSIC-1", hautV=1.4, longV=3.8)
    executer_se_garer(client_abonne, mon_acces)

    # --- CAS 2 : CLIENT TROP GRAND (TAILLE) ---
    print("\n--- TEST 2 : VOITURE TROP GRANDE ---")
    client_geant = Client(nom="Grosse Voiture", adresse="Route Large")
    client_geant.nouvelleVoiture(imma="BIG-99", hautV=3.0, longV=7.0)
    executer_se_garer(client_geant, mon_acces)

    # --- CAS 3 : SUPER ABONNÉ (PRIORITAIRE) ---
    print("\n--- TEST 3 : SUPER ABONNÉ ---")
    client_super = Client(nom="Sophie Elite", adresse="Place Luxe", estSuperAbonne=True)
    client_super.nouvelleVoiture(imma="SUPER-7", hautV=1.6, longV=4.2)
    executer_se_garer(client_super, mon_acces)

    # --- CAS 4 : PARKING REMPLI ---
    print("\n--- TEST 4 : PARKING PLEIN ---")
    client_dernier = Client(nom="Marc Tardif", adresse="Rue Fin")
    client_dernier.nouvelleVoiture(imma="LATE-500", hautV=1.2, longV=3.0)
    p_grande.estLibre = False 
    executer_se_garer(client_dernier, mon_acces)
    
    # --- TEST 5 : CLIENT SANS VOITURE ---
    print("\n--- TEST 5 : CLIENT SANS VOITURE ---")
    client_pieton = Client(nom="Sans Auto", adresse="Rue The Rue")
    resultat = executer_se_garer(client_pieton, mon_acces)
    print(f"Résultat attendu (Erreur) : {resultat}")

    # --- TEST 6 : VÉRIFICATION COMPTEUR PANNEAU ---
    print("\n--- TEST 6 : MISE À JOUR PANNEAU ---")
    print(f"Avant : {mon_acces.monPanneau.afficherNbPlacesDisponibles(le_parking)}")
    client_test = Client(nom="Test Panneau", adresse="Rue Info")
    client_test.nouvelleVoiture("PAN-123", 1.5, 4.0)
    executer_se_garer(client_test, mon_acces)
    print(f"Après : {mon_acces.monPanneau.afficherNbPlacesDisponibles(le_parking)}")

if __name__ == "__main__":
    main()