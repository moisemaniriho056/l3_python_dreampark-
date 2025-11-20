# Implementation/Camera.py

from Implementation.Voiture import Voiture


class Camera:
    """
    Caméra qui lit l'immatriculation d'une voiture à l'entrée.
    """

    def __init__(self):
        self._derniere_immatriculation: str | None = None

    def lire(self, voiture: Voiture):
        """
        Simule la lecture de la plaque de la voiture.
        """
        self._derniere_immatriculation = voiture.get_immatriculation()

    def get_derniere_immatriculation(self) -> str | None:
        return self._derniere_immatriculation
