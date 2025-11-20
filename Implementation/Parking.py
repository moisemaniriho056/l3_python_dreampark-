# Implementation/Parking.py

from Implementation.Place import Place
from Implementation.Voiture import Voiture


class Parking:
    """
    Représente le parking DreamPark.
    Il gère un ensemble de places et l'affectation des voitures.
    """

    def __init__(self, nom: str = "DreamPark"):
        self._nom = nom
        # dictionnaire : numero_place -> Place
        self._places: dict[int, Place] = {}

    # --- infos générales ---

    def get_nom(self) -> str:
        return self._nom

    def get_places(self) -> list[Place]:
        """Retourne la liste de toutes les places."""
        return list(self._places.values())

    def get_place(self, numero: int) -> Place | None:
        """Retrouve une place par son numéro (ou None si inconnue)."""
        return self._places.get(int(numero))

    def get_nb_places(self) -> int:
        """Nombre total de places dans le parking."""
        return len(self._places)

    def get_nb_places_libres(self) -> int:
        """Nombre de places actuellement libres."""
        return sum(1 for p in self._places.values() if p.est_libre())

    # --- gestion des places ---

    def ajouter_place(self, place: Place):
        """
        Ajoute une place au parking.
        Lève une exception si le numéro existe déjà.
        """
        num = place.get_numero()
        if num in self._places:
            raise ValueError(f"Une place avec le numéro {num} existe déjà")
        self._places[num] = place

    # --- affectation / libération ---

    def trouver_place_pour(self, voiture: Voiture) -> Place | None:
        """
        Cherche une place libre compatible avec la voiture.
        Ne gare pas la voiture, renvoie juste la place trouvée.
        Retourne None si aucune place disponible.
        """
        for place in self._places.values():
            if place.peut_accueillir(voiture):
                return place
        return None

    def affecter_place(self, voiture: Voiture) -> Place | None:
        """
        Affecte une place à la voiture :
        - cherche une place libre compatible
        - gare la voiture sur cette place
        - retourne la place (ou None si parking plein / aucune compatible)
        """
        place = self.trouver_place_pour(voiture)
        if place is None:
            return None
        place.garer(voiture)
        return place

    def liberer_place(self, numero: int):
        """
        Libère la place avec ce numéro.
        Ne fait rien si la place n'existe pas.
        """
        place = self.get_place(numero)
        if place is not None:
            place.liberer()
    def trouver_place_par_voiture(self, immatriculation: str) -> Place | None:
        """
        Recherche la place sur laquelle est garée la voiture
        d'immatriculation donnée.
        Retourne la Place ou None si la voiture n'est pas dans le parking.
        """
        for place in self._places.values():
            voiture = place.get_voiture()
            if voiture is not None and voiture.get_immatriculation() == immatriculation:
                return place
        return None
