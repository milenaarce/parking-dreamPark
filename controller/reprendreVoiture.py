"""
reprendreVoiture.py
Auteur: Milena Arce
---------------
Implémentation du cas d'utilisation "Reprendre la voiture".
"""
from datetime import datetime

from model.Client import Client
from model.Acces import Acces
from model.Parking import Parking
from model.Camera import Camera
from model.Borne_ticket import Borne_ticket
from model.Panneau_affichage import Panneau_affichage
from model.Teleporteur import Teleporteur
from model.Voiturier import Voiturier

def executer_reprise_voiture(client, acces):
    """
    Orchestre le processus de sortie du parking.
    """
    print(f"\n--- Procédure de sortie pour {client.nom} ---")

    # 1. Vérification : Le client a-t-il bien une voiture garée ?
    if client.maVoiture is None or not client.maVoiture.estDansParking:
        print("[ERREUR] Aucune voiture n'est enregistrée comme étant dans le parking pour ce client.")
        return False

    # 2. L'accès lance la procédure de sortie (Paiement / Bornes)
    print(acces.maBorne.recupererInfosCarte(client))
    print(acces.maBorne.proposerTypePaiement())

    # 3. Récupération de la voiture via le Téléporteur de sortie
    print(f"[INFO] Téléportation de la voiture {client.maVoiture.immatriculation} vers la sortie...")
    
    # On récupère le placement actuel de la voiture (établi lors de seGarer)
    placement_actuel = getattr(client.maVoiture, 'placementActuel', None)

    if placement_actuel:
        placement_actuel.partirPlace()
        
        if hasattr(placement_actuel, 'place'):
            placement_actuel.place.estLibre = True
            placement_actuel.place.placement = None

    # 4. Mise à jour de l'état du véhicule et du client
    client.maVoiture.estDansParking = False
    
    print(f"[OK] La voiture {client.maVoiture.immatriculation} est prête. Les barrières sont ouvertes.")
    print("Merci de votre visite !")
    return True


def main():
    # --- PRÉ-REQUIS (La voiture doit être garée) ---
    le_parking = Parking()
    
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
    
    # --- TEST 1 : SORTIE IMPOSSIBLE (Voiture non garée) ---
    print("\n--- TEST 1 : VOITURE NON PRÉSENTE ---")
    client_externe = Client(nom="Bob", adresse="Rue B")
    client_externe.nouvelleVoiture("BOB-123", 1.5, 4.0)
    # estDansParking est False par défaut
    executer_reprise_voiture(client_externe, mon_acces)

    # --- TEST 2 : SORTIE STANDARD AVEC CARTE VALIDE ---
    print("\n--- TEST 2 : SORTIE STANDARD (CARTE OK) ---")
    client_ok = Client(nom="Alice", adresse="Rue A")
    client_ok.nouvelleVoiture("ALICE-99", 1.6, 4.2)
    client_ok.maVoiture.estDansParking = True
    client_ok.carte_valide = True 
    executer_reprise_voiture(client_ok, mon_acces)

    # --- TEST 3 : REPRISE VIA LIVRAISON (Abonné) ---
    print("\n--- TEST 3 : REPRISE PAR LIVRAISON ---")
    client_abo = Client(nom="Pro", adresse="Bureau", estAbonne=True)
    client_abo.nouvelleVoiture("PRO-55", 1.5, 4.0)
    client_abo.maVoiture.estDansParking = True
    
    # Simulation d'une demande de livraison
    service_liv = client_abo.demanderLivraison("2025-12-25", 14, "Gare Centrale")
    mon_voiturier = Voiturier(numVoiturier=101)
    service_liv.monVoiturier = mon_voiturier
    
    succes, message = mon_voiturier.livrerVoiture(client_abo.maVoiture, "2025-12-25", 14)
    print(f"[INFO SERVICE] {message}")
    print(f"La voiture est sortie : {not client_abo.maVoiture.estDansParking}")

if __name__ == "__main__":
    main()