"""
main_interaction.py
Auteur: Milena Arce / Susana Granados
---------------
Interface de contrôle textuelle - Partie 4.

"""

from model.Parking import Parking
from model.Client import Client
from model.Place import Place
from model.Camera import Camera
from model.Borne_ticket import Borne_ticket
from model.Panneau_affichage import Panneau_affichage
from model.Teleporteur import Teleporteur
from model.Acces import Acces
from model.Abonnement import Abonnement
from controller.seGarer import executer_se_garer
from controller.reprendreVoiture import executer_reprise_voiture
from controller.Administrateur import Administrateur

# --- FONCTIONS DE VÉRIFICATION (INPUT VALIDATION) ---

def input_string(message, erreur="Ce champ ne peut pas être vide."):
    """Vérifie que la chaîne n'est pas vide ou composée uniquement d'espaces."""
    while True:
        saisie = input(message).strip()
        if saisie:
            return saisie
        print(f"[ERREUR] {erreur}")

def input_float(message):
    """Vérifie que la saisie est un nombre positif."""
    while True:
        saisie = input(message).replace(',', '.') # Gère les virgules
        try:
            valeur = float(saisie)
            if valeur > 0:
                return valeur
            print("[ERREUR] La valeur doit être strictement positive.")
        except ValueError:
            print(f"[ERREUR] '{saisie}' n'est pas un nombre valide.")

def input_choix(message, options_valides):
    """Force l'utilisateur à choisir parmi une liste d'options (ex: ['o', 'n'])."""
    while True:
        saisie = input(message).lower().strip()
        if saisie in options_valides:
            return saisie
        print(f"[ERREUR] Saisissez l'une des options suivantes : {options_valides}")


# --- LOGIQUE PRINCIPALE ---

def afficher_menu():
    print("\n" + "="*45)
    print("      DREAM PARK - INTERFACE DE CONTRÔLE")
    print("="*45)
    print(" 1. ARRIVÉE : Enregistrer un véhicule")
    print(" 2. SORTIE  : Reprendre un véhicule")
    print(" 3. ADMIN   : Consulter les statistiques")
    print(" 4. QUITTER : Fermer le système")
    print("="*45)

def main():
    # 1. Initialisation du Modèle (Parking Singleton)
    le_parking = Parking()
    if not le_parking.places:
        le_parking.places.append(Place(1, "A", 5.0, 2.0, estLibre=True))
        le_parking.places.append(Place(2, "A", 4.0, 1.8, estLibre=True))
        le_parking.places.append(Place(10, "B", 6.0, 2.5, estLibre=True))

    # 2. Initialisation des Accès (Matériel simulant les entrées/sorties)
    acces_entree = Acces(Camera(), Borne_ticket(), Panneau_affichage(), Teleporteur(), Teleporteur())
    acces_entree.monParking = le_parking
    
    admin = Administrateur("Admin_DreamPark")
    clients_dans_systeme = [] 

    while True:
        afficher_menu()
        choix = input_choix("Votre choix (1-4) : ", ['1', '2', '3', '4'])

        if choix == "1":
            print("\n--- NOUVELLE ARRIVÉE ---")
            
            nom = input_string("Nom du client : ")
            immat = input_string("Immatriculation (ex: AA-123-BB) : ")
            
            # Vérifier si la voiture est déjà enregistrée comme étant à l'intérieur
            deja_la = any(c.maVoiture.immatriculation == immat and c.maVoiture.estDansParking for c in clients_dans_systeme if c.maVoiture)
            if deja_la:
                print(f"[ALERTE] Le véhicule {immat} est déjà répertorié dans le parking.")
                continue
            
            h = input_float("Hauteur du véhicule (m) (ex: 1.5) : ")
            l = input_float("Longueur du véhicule (m) (ex: 4.2) : ")
            
            nouveau_client = Client(nom, "Adresse Inconnue")
            nouveau_client.nouvelleVoiture(immat, h, l)
            
            est_abo = input_choix("Le client veut-t-il un abonnement ? (o/n) : ", ['o', 'n'])
            if est_abo == 'o':
                type_abo = input_choix("Type d'abonnement (c: Classique / s: Super-Abonné) : ", ['c', 's'])
                if type_abo == 's':
                    nouveau_client.sAbonner(Abonnement("Pack Garanti", 50.0, estPackGar=True))
                else:
                    nouveau_client.sAbonner(Abonnement("Classique", 30.0))
            
            resultat = executer_se_garer(nouveau_client, acces_entree)
            if "réussie" in resultat or "Succès" in resultat:
                clients_dans_systeme.append(nouveau_client)

        elif choix == "2":
            print("\n>>> PROCÉDURE DE SORTIE")
            if not any(c.maVoiture.estDansParking for c in clients_dans_systeme if c.maVoiture):
                print("[INFO] Le parking est actuellement vide.")
                continue

            immat = input_string("Entrez l'immatriculation du véhicule : ")
            cible = next((c for c in clients_dans_systeme if c.maVoiture and c.maVoiture.immatriculation == immat and c.maVoiture.estDansParking), None)
            
            if cible:
                executer_reprise_voiture(cible, acces_entree)
            else:
                print(f"[ERREUR] Aucun véhicule avec l'immatriculation {immat} n'est dans le parking.")

        elif choix == "3":
            print("\n" + "*"*35)
            print("   RAPPORT ADMINISTRATEUR")
            print("*"*35)
            print(admin.consulter_stats(le_parking, clients_dans_systeme))
            
            vue_html = input_choix("Générer la vue HTML ? (o/n) : ", ['o', 'n'])
            if vue_html == 'o':
                print("\n[SYSTÈME] Génération du code HTML...")
                print(admin.editer_html(le_parking, clients_dans_systeme))

        elif choix == "4":
            print("\n[SYSTÈME] Fermeture des accès. DreamPark vous souhaite une bonne journée.")
            break

if __name__ == "__main__":
    main()