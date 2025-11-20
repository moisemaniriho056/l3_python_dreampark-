# Implementation/Contrat.py

from datetime import date
from Implementation.Abonnement import Abonnement


class Contrat:
    """
    Contrat associé à un abonnement :
    - date de signature
    - montant fixe + services
    """

    def __init__(self, abonnement: Abonnement,
                 date_signature: date, montant_forfait: float):
        self._abonnement = abonnement
        self._date_signature = date_signature
        self._montant_forfait = float(montant_forfait)

    def get_abonnement(self) -> Abonnement:
        return self._abonnement

    def get_date_signature(self) -> date:
        return self._date_signature

    def get_montant_forfait(self) -> float:
        return self._montant_forfait

    def montant_total(self) -> float:
        """
        Montant forfait + somme des services de l'abonnement.
        """
        return self._montant_forfait + self._abonnement.montant_services()
