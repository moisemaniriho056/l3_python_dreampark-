# Implementation/Borne_ticket.py

from Implementation.Parking import Parking
from Implementation.Voiture import Voiture
from Implementation.Place import Place


class BorneTicket:
    """
    Borne qui demande une place au parking pour une voiture.
    Elle ne gare pas la voiture, elle choisit juste la place.
    """

    def __init__(self, parking: Parking):
        self._parking = parking

    def get_parking(self) -> Parking:
        return self._parking

    def demander_place(self, voiture: Voiture) -> Place | None:
        """
        Demande au parking une place libre compatible.
        Retourne l'objet Place ou None si aucune place.
        """
        return self._parking.trouver_place_pour(voiture)
