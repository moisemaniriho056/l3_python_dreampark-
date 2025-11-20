# Implementation/Voiture.py

class Voiture:
    """
    Représente une voiture connue par le système DreamPark.
    """

    def __init__(self, immatriculation: str, longueur: float, hauteur: float):
        self._immatriculation = immatriculation
        self._longueur = float(longueur)
        self._hauteur = float(hauteur)

    def get_immatriculation(self) -> str:
        return self._immatriculation

    def get_longueur(self) -> float:
        return self._longueur

    def get_hauteur(self) -> float:
        return self._hauteur

    def __str__(self) -> str:
        return f"Voiture({self._immatriculation}, {self._longueur}m, {self._hauteur}m)"
