"""
main_stats.py
Auteur: Milena Arce / Susana Granados
---------------
Implémentation de la Partie 3 : Édition des statistiques et étude de marché.
"""

from model.Client import Client
from model.Parking import Parking
from controller.Administrateur import Administrateur
from model.Abonnement import Abonnement
from datetime import date
from model.Place import Place

def main():
    # 1. Préparation des données
    le_parking = Parking()

    p1 = Place(1, "A", 5, 2, estLibre=False) # Occupée
    p2 = Place(2, "A", 5, 2, estLibre=True)  # Libre

    le_parking.places.append(p1)
    le_parking.places.append(p2)

    # --- TEST CLIENT ABONNÉ (SERVICES) ---
    c1 = Client("Alice Dupont", "Paris")
    c1.sAbonner(Abonnement("Classique", 20.0)) 
    c1.nbFrequentations = 15
    c1.demanderEntretien()

    # --- TEST CLIENT NON-ABONNÉ ---
    c2 = Client("Bob Martin", "Lyon")
    c2.nbFrequentations = 2
    c2.demanderLivraison(date.today(), 14, "Quai 5") # Affichera l'erreur

    # --- TEST ADMINISTRATEUR ---
    admin = Administrateur("Admin_01")
    liste_clients = [c1, c2]

    print(admin.consulter_stats(le_parking, liste_clients))

    # --- TEST D'AJOUT POUR TESTER LA DIVERSITÉ DES SERVICES ---
    c1.demanderLivraison(date.today(), 18, "Domicile")

    # --- TEST DE LA GÉNÉRATION HTML ---
    print("\n--- TEST GÉNÉRATION HTML ---")
    code_html = admin.editer_html(le_parking, liste_clients)
    print(code_html[:100] + "...") # Affiche le début du code HTML

    # --- TEST FIDÉLISATION ---
    # Un client non-abonné avec beaucoup de fréquentations
    c3 = Client("Charlie Régulier", "Marseille")
    c3.nbFrequentations = 25
    liste_clients.append(c3)

    print("\n--- NOUVEAU RAPPORT AVEC PLUS DE DONNÉES ---")
    print(admin.consulter_stats(le_parking, liste_clients))

if __name__ == "__main__":
    main()