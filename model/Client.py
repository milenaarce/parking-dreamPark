"""
Client.py
Auteur: Milena Arce
---------------
Ce module définit la classe Client, qui représente un utilisateur du parking DreamPark.
"""

from model.Acces import Acces
from model.Abonnement import Abonnement
from model.Entretien import Entretien
from model.Maintenance import Maintenance
from model.Livraison import Livraison
from model.Voiture import Voiture
from datetime import date

class Client():
    """
    Classe représentant un client du parking DreamPark.
    
    Un client peut être abonné ou non, effectuer des demandes de services (livraison, 
    entretien, maintenance), et interagir avec le système via les accès du parking.
    
    Cette classe possède une relation de composition avec Service.
    
    """
    
    def __init__(self, nom, adresse, estAbonne = False, estSuperAbonne = False, nbFrequentations = 0, abonnement = None):
        """
        Construit une instance de la classe Client.
        
        Args:
            nom(str): Nom du client.
            adresse (str): Adresse du client.
            estAbonne (bool): Indique si le client possède un abonnement.
            estSuperAbonne (bool): Indique si le client possède un pack garanti.
            nbFrequentations (int): Nombre de fois que le client a utilisé le parking.
        """
        pass
        
        
    def sAbonner(self, ab: Abonnement):
        """
        S'abonner au parking. Ajout l'abonnement à l'attribut monAbonnement du client.
        
        Args:
            ab (Abonnement): L'abonnement choisi par le client.
        """
        pass

    def seDesabonner(self):
        """
        Se désabonner du parking.
        """
        pass
        
        
    def nouvelleVoiture(self, imma: str, hautV: float, longV: float): 
        """
        Ajouter une nouvelle voiture au compte du client à l'attribut maVoiture.
        
        Args:
            imma (str): Immatriculation du véhicule.
            hautV (float): Hauteur du véhicule.
            longV (float): Longueur du véhicule.
        """
        pass
    
    def demanderMaintenance(self):
        """
        Faire une demande de maintenance pour un véhicule.
        
        Returns:
            Maintenance: Service de type maintenance.
        """
        pass        
        
    def demanderLivraison(self, dateLiv, heure, adresseLiv): 
        """
        Faire une demande de livraison de la voiture.
        
        Args:
            dateLiv (date): Date de livraison souhaitée.
            heure (int): Heure de livraison souhaitée.
            adresseLiv (str): Adresse de livraison.
            
        Returns:
            Livraison: Service de type livraison.
        """
        pass
        
    def demanderEntretien(self):
        """
        Faire une demande d'entretien du véhicule.
                    
        Returns:
            Entretien: Service de type entretien.
        """
        pass
    
    def entrerParking(self, a: Acces):
        """
        Entrer dans le parking par un accès donné.
        
        Args:
            a (Acces): L'accès utilisé pour entrer.

        Returns:
            string: Identifiant de la place assignée ou message d'erreur.
        """
        pass
        
        
