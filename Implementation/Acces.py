# Implementation/Acces.py

from Implementation.Parking import Parking
from Implementation.Camera import Camera
from Implementation.Borne_ticket import BorneTicket
from Implementation.Teleporteur import Teleporteur
from Implementation.Panneau_affichage import PanneauAffichage
from Implementation.Voiture import Voiture
from Implementation.Place import Place


class Acces:
    """
    Un accès au parking :
    - une caméra
    - une borne de ticket
    - un téléporteur
    - un panneau d'affichage
    """

    def __init__(self, nom: str, parking: Parking):
        self._nom = nom
        self._parking = parking
        self._camera = Camera()
        self._borne = BorneTicket(parking)
        self._teleporteur = Teleporteur()
        self._panneau = PanneauAffichage(nom)

        # initialiser l'affichage
        self.mettre_a_jour_panneau()

    # --- accesseurs ---

    def get_nom(self) -> str:
        return self._nom

    def get_parking(self) -> Parking:
        return self._parking

    def get_camera(self) -> Camera:
        return self._camera

    def get_borne(self) -> BorneTicket:
        return self._borne

    def get_teleporteur(self) -> Teleporteur:
        return self._teleporteur

    def get_panneau(self) -> PanneauAffichage:
        return self._panneau

    # --- logique ---

    def mettre_a_jour_panneau(self):
        nb_libres = self._parking.get_nb_places_libres()
        self._panneau.mettre_a_jour(nb_libres)

    def entrer_voiture(self, voiture: Voiture) -> Place | None:
        """
        Scénario 'se garer' côté accès :
        1. la caméra lit la plaque
        2. la borne demande une place
        3. le téléporteur gare la voiture sur cette place
        4. on met à jour le panneau
        5. on retourne la place (ou None si pas de place)
        """
        self._camera.lire(voiture)

        place = self._borne.demander_place(voiture)
        if place is None:
            # pas de place : on met à jour l'affichage (0, etc.)
            self.mettre_a_jour_panneau()
            return None

        # garer la voiture réellement
        self._teleporteur.garer(voiture, place)
        # maj du panneau
        self.mettre_a_jour_panneau()
        return place
    def reprendre_voiture(self, immatriculation: str):
        """
        Scénario 'reprendre la voiture' côté accès :
        1. on cherche la place de la voiture dans le parking
        2. le téléporteur sort la voiture de cette place
        3. on met à jour le panneau (une place de plus libre)
        4. on retourne la voiture (ou None si inconnue)
        """
        place = self._parking.trouver_place_par_voiture(immatriculation)
        if place is None:
            # voiture pas trouvée dans le parking
            self.mettre_a_jour_panneau()
            return None

        voiture = self._teleporteur.sortir(place)
        self.mettre_a_jour_panneau()
        return voiture
