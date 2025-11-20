# Implementation/Statistiques.py

from collections import Counter
from typing import Iterable

from Implementation.Placement import Placement


class Statistiques:
    """
    Outils pour calculer des statistiques à partir d'une liste de Placement.
    """

    def __init__(self, placements: Iterable[Placement] | None = None):
        self._placements: list[Placement] = list(placements) if placements else []

    def ajouter_placement(self, placement: Placement):
        self._placements.append(placement)

    def get_placements(self) -> list[Placement]:
        return list(self._placements)

    # --- indicateurs simples ---

    def nb_passages_total(self) -> int:
        return len(self._placements)

    def nb_passages_par_voiture(self) -> dict[str, int]:
        """
        Retourne un dict {immatriculation: nb_passages}
        """
        c = Counter(p.get_voiture().get_immatriculation()
                    for p in self._placements)
        return dict(c)

    def temps_moyen_stationnement(self) -> float:
        """
        Temps moyen de stationnement en minutes pour les placements clôturés.
        Retourne 0.0 s'il n'y a aucune durée exploitable.
        """
        durees = [p.duree_minutes() for p in self._placements
                  if p.duree_minutes() is not None]
        if not durees:
            return 0.0
        return sum(durees) / len(durees)

    def chiffre_affaires_services(self) -> float:
        """
        Somme de tous les montants de services associés aux placements.
        """
        return sum(p.montant_services() for p in self._placements)
