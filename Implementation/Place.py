# Implementation/Place.py

from Implementation.Voiture import Voiture


class Place:
    """
    Représente une place de parking dans DreamPark.
    """

    def __init__(self, numero: int, niveau: int,
                 longueur_max: float, hauteur_max: float):
        self._numero = int(numero)
        self._niveau = int(niveau)
        self._longueur_max = float(longueur_max)
        self._hauteur_max = float(hauteur_max)
        self._voiture: Voiture | None = None

    # --- getters ---
    def get_numero(self) -> int:
        return self._numero

    def get_niveau(self) -> int:
        return self._niveau

    def get_longueur_max(self) -> float:
        return self._longueur_max

    def get_hauteur_max(self) -> float:
        return self._hauteur_max

    def get_voiture(self) -> Voiture | None:
        return self._voiture

    # --- état ---
    def est_libre(self) -> bool:
        return self._voiture is None

    def est_occupee(self) -> bool:
        return self._voiture is not None

    # --- règles métier ---
    def peut_accueillir(self, voiture: Voiture) -> bool:
        if not self.est_libre():
            return False
        return (voiture.get_longueur() <= self._longueur_max
                and voiture.get_hauteur() <= self._hauteur_max)

    def garer(self, voiture: Voiture):
        if not self.peut_accueillir(voiture):
            raise ValueError("La place ne peut pas accueillir cette voiture.")
        self._voiture = voiture

    def liberer(self):
        self._voiture = None
