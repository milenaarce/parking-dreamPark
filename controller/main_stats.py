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
    le_parking = Parking()

    p1 = Place(1, "A", 5, 2, estLibre=False) 
    p2 = Place(2, "A", 5, 2, estLibre=True)  

    le_parking.places.append(p1)
    le_parking.places.append(p2)

   
    c1 = Client("Alice Dupont", "Paris")
    c1.sAbonner(Abonnement("Classique", 20.0)) 
    c1.nbFrequentations = 15
    c1.demanderEntretien()

   
    c2 = Client("Bob Martin", "Lyon")
    c2.nbFrequentations = 2
    c2.demanderLivraison(date.today(), 14, "Quai 5") 
   
    admin = Administrateur("Admin_01")
    liste_clients = [c1, c2]

    print(admin.consulter_stats(le_parking, liste_clients))

    
    c1.demanderLivraison(date.today(), 18, "Domicile")

  
    print("\n--- TEST GÉNÉRATION HTML ---")
    code_html = admin.editer_html(le_parking, liste_clients)
    print(code_html[:100] + "...") 
    
    c3 = Client("Charlie Régulier", "Marseille")
    c3.nbFrequentations = 25
    liste_clients.append(c3)

    print("\n--- NOUVEAU RAPPORT AVEC PLUS DE DONNÉES ---")
    print(admin.consulter_stats(le_parking, liste_clients))

if __name__ == "__main__":
    main()