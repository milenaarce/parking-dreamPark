"""
gestionStatistiques.py
Auteur: Milena Arce / Susana Granados
---------------
Implémentation de la Partie 3 : Édition des statistiques et étude de marché.
"""

class GestionnaireStats:
    """
    Classe responsable de la génération des statistiques du parking.
    """

    @staticmethod
    def calculer_taux_occupation(parking):
        """
        Calcule le pourcentage de places occupées.
        """
        total_places = len(parking.places)
        if total_places == 0:
            return 0
        places_occupees = sum(1 for p in parking.places if not p.estLibre)
        return (places_occupees / total_places) * 100

    @staticmethod
    def generer_rapport_activite_txt(parking, clients):
        """
        Génère un rapport textuel sur l'activité des services.
        """
        taux = GestionnaireStats.calculer_taux_occupation(parking)
        global_services = GestionnaireStats.compiler_stats_services(clients)
        
        rapport = f"--- RAPPORT D'ACTIVITÉ DREAM PARK ---\n"
        rapport += f"Taux d'occupation actuel : {taux:.2f}%\n"
        rapport += f"Utilisation globale des services : {global_services}\n"
        rapport += "--------------------------------------\n"
        
        for client in clients:
            nb_services = len(client.mesServices)
            rapport += f"Client: {client.nom} | Fréquentations: {client.nbFrequentations} | Services demandés: {nb_services}\n"
            for service in client.mesServices:
                rapport += f"  - Service: {type(service).__name__} le {service.dateService}\n"
        
        return rapport

    @staticmethod
    def generer_vue_html(parking, clients):
        """
        Génère une vue HTML simplifiée des statistiques.
        """
        html = "<html><body><h1>Statistiques Parking</h1>"
        html += f"<p>Occupation : {GestionnaireStats.calculer_taux_occupation(parking):.2f}%</p>"
        html += "<table border='1'><tr><th>Client</th><th>Passages</th></tr>"
        for c in clients:
            html += f"<tr><td>{c.nom}</td><td>{c.nbFrequentations}</td></tr>"
        html += "</table></body></html>"
        return html
    
    @staticmethod
    def identifier_cibles_marketing(clients):
        """Identifie les clients réguliers non-abonnés (ex: > 10 passages)"""
        return [c for c in clients if not c.estAbonne and c.nbFrequentations > 10]
    
    @staticmethod
    def compiler_stats_services(clients):
        """
        Compte globalement l'utilisation de chaque type de service.
        """
        stats = {"Entretien": 0, "Maintenance": 0, "Livraison": 0}
        for c in clients:
            for s in c.mesServices:
                nom_service = type(s).__name__
                if nom_service in stats:
                    stats[nom_service] += 1
        return stats
 