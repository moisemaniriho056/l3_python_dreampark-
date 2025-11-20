# Implementation/Teleporteur.py

from Implementation.Place import Place
from Implementation.Voiture import Voiture


class Teleporteur:
    """
    Téléporteur qui "pose" ou "retire" une voiture sur une place.
    (Dans la vraie vie ce serait un ascenseur / tapis roulant, etc.)
    """

    def garer(self, voiture: Voiture, place: Place):
        """
        Gare la voiture sur la place.
        Utilise les règles de la place (peut_accueillir).
        """
        place.garer(voiture)

    def sortir(self, place: Place) -> Voiture | None:
        """
        Fait sortir la voiture de la place et la retourne.
        Retourne None si la place était vide.
        """
        voiture = place.get_voiture()
        place.liberer()
        return voiture
