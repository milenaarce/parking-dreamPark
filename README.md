# Dream Park - Système de Gestion de Parking Robotisé

## Auteurs
* **Susana Granados**
* **Milena Arce**

---

##  Présentation du Projet
Dream Park est une application de gestion de parking intelligent et automatisé développée en Python. Le système utilise des concepts de Programmation Orientée Objet  pour gérer l'entrée et la sortie des véhicules via des téléporteurs, la gestion des abonnés, et l'édition de statistiques pour l'administration.

Le projet est divisé en quatre piliers principaux :
1. **Modélisation métier** (Véhicules, Places, Clients, Matériel).
2. **Processus automatisés** (Cas d'utilisation : Se garer / Reprendre le véhicule).
3. **Analyse de données** (Statistiques d'occupation et marketing).
4. **Interface de contrôle** (Menu interactif pour l'exploitation).


##  Fonctionnalités Clés

### 1. Gestion des Entrées (Se Garer)
* **Identification automatique** : Simulation d'une capture caméra.
* **Attribution intelligente** : Recherche d'une place libre adaptée aux dimensions du véhicule.
* **Priorité Super-Abonnés** : Gestion spécifique pour les clients VIP.
* **Téléportation** : Placement automatique du véhicule sur sa place dédiée.

### 2. Gestion des Sorties (Reprendre Voiture)
* **Paiement & Sécurité** : Vérification de la carte client et proposition des types de paiement.
* **Libération de place** : Mise à jour en temps réel de la disponibilité du parking.
* **Service Voiturier** : Support pour la livraison de véhicule aux abonnés.

### 3. Administration & Statistiques
* **Taux d'occupation** : Calcul en temps réel du remplissage du parking.
* **Étude de marché** : Identification des clients cibles pour de futurs abonnements.
* **Export HTML** : Génération de rapports statistiques au format Web.



## Architecture du Projet

Le projet suit une structure **MVC (Modèle-Vue-Contrôleur)** :

* **`model/`** : Contient les classes métier (`Parking`, `Client`, `Voiture`, `Place`, `Acces`, `Teleporteur`, `Camera`, `Borne_ticket`, `Panneau_affichage`, `Abonnement`, `Service`, `Entretien`, `Maintenance`, `Livraison`, `Placement`, `Voiturier`, `Contrat`).
* **`controller/`** : Logique métier et orchestration des cas d'utilisation (`seGarer.py`, `reprendreVoiture.py`, `Administrateur.py`, `gestionStatistiques.py`).
* **`view/`** : Interface utilisateur textuelle (`main_interaction.py`).
* **`tests/`** : Suite de tests unitaires pour valider chaque composant.


### Prérequis
* Python 3.8 ou supérieur.

### Lancer l'application
Pour démarrer l'interface de contrôle du parking, exécutez le fichier principal :
```bash
python -m view.main_interaction