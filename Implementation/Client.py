# Implementation/Client.py

from __future__ import annotations


class Client:
    """
    Client du parking DreamPark.
    """

    def __init__(self, identifiant: int, nom: str, prenom: str,
                 telephone: str | None = None, email: str | None = None):
        self._id = int(identifiant)
        self._nom = nom
        self._prenom = prenom
        self._telephone = telephone
        self._email = email
        self._abonnements: list["Abonnement"] = []

    def get_id(self) -> int:
        return self._id

    def get_nom(self) -> str:
        return self._nom

    def get_prenom(self) -> str:
        return self._prenom

    def get_telephone(self) -> str | None:
        return self._telephone

    def get_email(self) -> str | None:
        return self._email

    def ajouter_abonnement(self, abonnement: "Abonnement"):
        if abonnement not in self._abonnements:
            self._abonnements.append(abonnement)

    def get_abonnements(self) -> list["Abonnement"]:
        return list(self._abonnements)
