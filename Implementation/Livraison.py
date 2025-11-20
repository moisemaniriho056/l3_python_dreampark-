# Implementation/Livraison.py

from datetime import datetime
from Implementation.Service import Service
from Implementation.Voiture import Voiture


class Livraison(Service):
    """
    Service de livraison d'une voiture à une adresse / heure données.
    """

    def __init__(self, code: int, prix: float,
                 voiture: Voiture, adresse: str, date_heure: datetime):
        super().__init__(code, "Livraison", prix)
        self._voiture = voiture
        self._adresse = adresse
        self._date_heure = date_heure

    def get_voiture(self) -> Voiture:
        return self._voiture

    def get_adresse(self) -> str:
        return self._adresse

    def get_date_heure(self) -> datetime:
        return self._date_heure
