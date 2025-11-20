# Implementation/Maintenance.py

from datetime import datetime
from Implementation.Service import Service
from Implementation.Voiture import Voiture


class Maintenance(Service):
    """
    Service de maintenance (réparation, contrôle technique, ...).
    """

    def __init__(self, code: int, prix: float,
                 voiture: Voiture, description: str, date_heure: datetime):
        super().__init__(code, "Maintenance", prix)
        self._voiture = voiture
        self._description = description
        self._date_heure = date_heure

    def get_voiture(self) -> Voiture:
        return self._voiture

    def get_description(self) -> str:
        return self._description

    def get_date_heure(self) -> datetime:
        return self._date_heure
