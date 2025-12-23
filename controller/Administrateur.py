"""
Administrateur.py

Auteur: Milena Arce / Susana Granados

"""
from controller.gestionStatistiques import GestionnaireStats

class Administrateur():
    """
    Acteur capable de consulter et d'éditer l'activité du parking.
    """
    def __init__(self, login):
        self.login = login

    def consulter_stats(self, parking, liste_clients):
        """Consulte les statistiques en format texte."""
        return GestionnaireStats.generer_rapport_activite_txt(parking, liste_clients)

    def editer_html(self, parking, liste_clients):
        """Génère le document HTML pour l'étude de marché."""
        return GestionnaireStats.generer_vue_html(parking, liste_clients)
    
    def editer_plan_occupation_image(self, parking):
        """Simule la génération d'un plan (JPEG) du parking"""
        return "[IMAGE BINARY DATA] Plan généré pour le parking."

    def consulter_video_surveillance(self, acces):
        """Simule l'accès au flux vidéo d'un accès spécifique"""
        return f"[VIDEO STREAM] Flux de l'accès {acces} en cours..."