# Implementation/Placement.py

from __future__ import annotations
from datetime import datetime
from Implementation.Voiture import Voiture
from Implementation.Place import Place
from Implementation.Service import Service


class Placement:
    """
    Représente un séjour d'une voiture dans le parking :
    - voiture
    - place
    - date/heure d'entrée
    - date/heure de sortie (optionnelle tant que la voiture est dedans)
    - services associés (livraison, entretien, maintenance, ...)
    """

    def __init__(
        self,
        voiture: Voiture,
        place: Place,
        date_entree: datetime,
        acces_entree: str,
    ):
        self._voiture = voiture
        self._place = place
        self._date_entree = date_entree
        self._acces_entree = acces_entree

        self._date_sortie: datetime | None = None
        self._acces_sortie: str | None = None
        self._services: list[Service] = []

    # --- getters de base ---

    def get_voiture(self) -> Voiture:
        return self._voiture

    def get_place(self) -> Place:
        return self._place

    def get_date_entree(self) -> datetime:
        return self._date_entree

    def get_date_sortie(self) -> datetime | None:
        return self._date_sortie

    def get_acces_entree(self) -> str:
        return self._acces_entree

    def get_acces_sortie(self) -> str | None:
        return self._acces_sortie

    def get_services(self) -> list[Service]:
        return list(self._services)

    # --- actions ---

    def ajouter_service(self, service: Service):
        if service not in self._services:
            self._services.append(service)

    def cloturer(self, date_sortie: datetime, acces_sortie: str):
        """
        Marque la fin du séjour.
        """
        self._date_sortie = date_sortie
        self._acces_sortie = acces_sortie

    # --- mesures ---

    def duree_minutes(self) -> float | None:
        """
        Durée du placement en minutes, ou None si pas encore sorti.
        """
        if self._date_sortie is None:
            return None
        delta = self._date_sortie - self._date_entree
        return delta.total_seconds() / 60.0

    def montant_services(self) -> float:
        return sum(s.get_prix() for s in self._services)
