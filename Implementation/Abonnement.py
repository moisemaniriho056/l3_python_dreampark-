# Implementation/Abonnement.py

from __future__ import annotations
from datetime import date

from Implementation.Client import Client
from Implementation.Voiture import Voiture
from Implementation.Service import Service


class Abonnement:
    """
    Abonnement d'un client pour une voiture, éventuellement avec des services.
    """

    def __init__(self, client: Client, voiture: Voiture,
                 date_debut: date, duree_mois: int, pack_garanti: bool = False):
        self._client = client
        self._voiture = voiture
        self._date_debut = date_debut
        self._duree_mois = int(duree_mois)
        self._pack_garanti = pack_garanti
        self._services: list[Service] = []

        # lien bidirectionnel
        client.ajouter_abonnement(self)

    def get_client(self) -> Client:
        return self._client

    def get_voiture(self) -> Voiture:
        return self._voiture

    def get_date_debut(self) -> date:
        return self._date_debut

    def get_duree_mois(self) -> int:
        return self._duree_mois

    def a_pack_garanti(self) -> bool:
        return self._pack_garanti

    def ajouter_service(self, service: Service):
        if service not in self._services:
            self._services.append(service)

    def get_services(self) -> list[Service]:
        return list(self._services)

    def montant_services(self) -> float:
        return sum(s.get_prix() for s in self._services)
