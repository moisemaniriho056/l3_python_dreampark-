from datetime import datetime
from typing import Dict, List

from Implementation.Parking import Parking
from Implementation.Place import Place
from Implementation.Acces import Acces
from Implementation.Voiture import Voiture
from Implementation.Client import Client
from Implementation.Abonnement import Abonnement
from Implementation.Service import Service
from Implementation.Livraison import Livraison
from Implementation.Entretien import Entretien
from Implementation.Maintenance import Maintenance
from Implementation.Placement import Placement
from Implementation.Statistiques import Statistiques


# --- Données "en mémoire" pour le menu ---

parking = Parking("DreamPark")

# on initialise quelques places
parking.ajouter_place(Place(1, 0, 5.0, 2.0))
parking.ajouter_place(Place(2, 0, 5.0, 2.0))
parking.ajouter_place(Place(3, -1, 6.0, 2.5))

# un accès principal
acces_principal = Acces("Principal", parking)

# registres
clients: Dict[int, Client] = {}
voitures: Dict[str, Voiture] = {}
abonnements: List[Abonnement] = []

placements_en_cours: Dict[str, Placement] = {}  # immatriculation -> Placement
tous_les_placements: List[Placement] = []

stats = Statistiques(tous_les_placements)


# --- Fonctions utilitaires ---

def lire_int(message: str) -> int:
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Veuillez entrer un entier valide.")


def lire_float(message: str) -> float:
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Veuillez entrer un nombre valide.")


# --- Actions du menu ---

def action_enregistrer_client_voiture():
    print("\n=== Enregistrer un client + une voiture ===")
    identifiant = lire_int("Id client : ")
    if identifiant in clients:
        print("Un client avec cet id existe déjà.")
        return

    nom = input("Nom : ")
    prenom = input("Prénom : ")
    tel = input("Téléphone (optionnel) : ") or None
    email = input("Email (optionnel) : ") or None

    client = Client(identifiant, nom, prenom, tel, email)
    clients[identifiant] = client

    immat = input("Immatriculation de la voiture : ").upper()
    if immat in voitures:
        print("Une voiture avec cette immatriculation existe déjà, on la réutilise.")
        voiture = voitures[immat]
    else:
        longueur = lire_float("Longueur (m) : ")
        hauteur = lire_float("Hauteur (m) : ")
        voiture = Voiture(immat, longueur, hauteur)
        voitures[immat] = voiture

    print(f"Client {prenom} {nom} et voiture {immat} enregistrés.")


def action_faire_entrer_voiture():
    print("\n=== Faire entrer une voiture ===")
    immat = input("Immatriculation : ").upper()
    voiture = voitures.get(immat)
    if voiture is None:
        print("Cette voiture n'est pas connue. Enregistrez d'abord le client/voiture.")
        return

    # appel du use-case 'se garer' via Acces
    place = acces_principal.entrer_voiture(voiture)
    if place is None:
        print("Aucune place disponible pour cette voiture.")
        return

    # création du Placement
    entree = datetime.now()
    placement = Placement(voiture, place, entree, acces_principal.get_nom())
    placements_en_cours[immat] = placement
    tous_les_placements.append(placement)

    print(f"Voiture {immat} garée sur la place {place.get_numero()} "
          f"(niveau {place.get_niveau()}).")
    print(f"Places libres : {acces_principal.get_panneau().get_nb_places_libres()}")


def action_reprendre_voiture():
    print("\n=== Reprendre une voiture ===")
    immat = input("Immatriculation : ").upper()

    placement = placements_en_cours.get(immat)
    if placement is None:
        print("Aucun placement en cours pour cette voiture.")
        return

    voiture_sortie = acces_principal.reprendre_voiture(immat)
    if voiture_sortie is None:
        print("La voiture n'a pas été trouvée dans le parking.")
        return

    sortie = datetime.now()
    placement.cloturer(sortie, acces_principal.get_nom())
    del placements_en_cours[immat]

    print(f"Voiture {immat} récupérée.")
    print(f"Places libres : {acces_principal.get_panneau().get_nb_places_libres()}")


def action_ajouter_service_a_placement():
    print("\n=== Ajouter un service à un placement ===")
    immat = input("Immatriculation de la voiture : ").upper()

    # on cherche le dernier placement de cette voiture
    placement = None
    for p in reversed(tous_les_placements):
        if p.get_voiture().get_immatriculation() == immat:
            placement = p
            break

    if placement is None:
        print("Aucun placement trouvé pour cette voiture.")
        return

    print("Type de service :")
    print("  1 - Livraison")
    print("  2 - Entretien")
    print("  3 - Maintenance")
    choix = lire_int("Votre choix : ")

    prix = lire_float("Prix du service : ")
    code = len(placement.get_services()) + 1

    if choix == 1:
        adresse = input("Adresse de livraison : ")
        date_heure = datetime.now()
        service = Livraison(code, prix, placement.get_voiture(), adresse, date_heure)
    elif choix == 2:
        description = input("Description de l'entretien : ")
        date_heure = datetime.now()
        service = Entretien(code, prix, placement.get_voiture(), description, date_heure)
    elif choix == 3:
        description = input("Description de la maintenance : ")
        date_heure = datetime.now()
        service = Maintenance(code, prix, placement.get_voiture(), description, date_heure)
    else:
        print("Choix invalide.")
        return

    placement.ajouter_service(service)
    print("Service ajouté au placement.")


def action_creer_abonnement():
    from datetime import date

    print("\n=== Créer un abonnement pour un client ===")
    identifiant = lire_int("Id client : ")
    client = clients.get(identifiant)
    if client is None:
        print("Client inconnu.")
        return

    immat = input("Immatriculation de la voiture : ").upper()
    voiture = voitures.get(immat)
    if voiture is None:
        print("Voiture inconnue.")
        return

    duree = lire_int("Durée (en mois) : ")
    pack = input("Pack garanti ? (o/n) : ").lower().startswith("o")

    abo = Abonnement(client, voiture, date.today(), duree, pack_garanti=pack)
    abonnements.append(abo)

    print("Abonnement créé pour le client", client.get_nom(), client.get_prenom())


def action_afficher_etat_parking():
    print("\n=== État du parking ===")
    print(f"Parking : {parking.get_nom()}")
    print(f"Nombre de places : {parking.get_nb_places()}")
    print(f"Places libres    : {parking.get_nb_places_libres()}")
    print("Détail des places :")
    for place in parking.get_places():
        if place.est_libre():
            etat = "LIBRE"
        else:
            etat = f"OCUPPÉE par {place.get_voiture().get_immatriculation()}"
        print(f"  - Place {place.get_numero()} (niveau {place.get_niveau()}): {etat}")


def action_afficher_stats():
    print("\n=== Statistiques ===")
    print(f"Nombre total de placements : {stats.nb_passages_total()}")

    print("Nombre de passages par voiture :")
    par_voiture = stats.nb_passages_par_voiture()
    if not par_voiture:
        print("  Aucun placement.")
    else:
        for immat, nb in par_voiture.items():
            print(f"  - {immat} : {nb}")

    print(f"Temps moyen de stationnement (min) : {stats.temps_moyen_stationnement():.2f}")
    print(f"Chiffre d'affaires des services (€) : {stats.chiffre_affaires_services():.2f}")


# --- Boucle principale ---

def afficher_menu():
    print("\n=====================")
    print("   DreamPark - Menu  ")
    print("=====================")
    print("1 - Enregistrer un client + une voiture")
    print("2 - Faire entrer une voiture")
    print("3 - Reprendre une voiture")
    print("4 - Ajouter un service à un placement")
    print("5 - Créer un abonnement")
    print("6 - Afficher l'état du parking")
    print("7 - Afficher les statistiques")
    print("0 - Quitter")


def main():
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "1":
            action_enregistrer_client_voiture()
        elif choix == "2":
            action_faire_entrer_voiture()
        elif choix == "3":
            action_reprendre_voiture()
        elif choix == "4":
            action_ajouter_service_a_placement()
        elif choix == "5":
            action_creer_abonnement()
        elif choix == "6":
            action_afficher_etat_parking()
        elif choix == "7":
            action_afficher_stats()
        elif choix == "0":
            print("Au revoir 👋")
            break
        else:
            print("Choix invalide, réessayez.")


if __name__ == "__main__":
    main()
