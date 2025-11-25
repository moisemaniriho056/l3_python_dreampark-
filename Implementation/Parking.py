from typing import Optional
from .voiture import Voiture
from .place import Place

class Parking:
    """Gestionnaire de places du parking DreamPark."""
    def __init__(self, places: list[Place] | None = None) -> None:
        # places init par défaut (3 places) si rien passé
        self._places: list[Place] = places[:] if places else [
            Place(id_place=1, niveau=0, longueur=4.8, hauteur=1.9, est_occupee=False),
            Place(id_place=2, niveau=0, longueur=5.0, hauteur=2.0, est_occupee=False),
            Place(id_place=3, niveau=1, longueur=4.0, hauteur=1.7, est_occupee=False),
        ]

    def nb_places_disponibles(self) -> int:
        return sum(1 for p in self._places if not p.est_occupee)

    def _place_compatible(self, v: Voiture, p: Place) -> bool:
        # Compatibilité minimaliste : si on n’a pas d’infos, on accepte;
        # sinon il faut que la voiture tienne dans la place.
        if v.longueur is None or v.hauteur is None:
            return True
        return v.longueur <= p.longueur and v.hauteur <= p.hauteur

    def assigner_place(self, v: Voiture) -> Optional[Place]:
        """Retourne une place libre compatible et la marque occupée; None si plein."""
        for p in self._places:
            if not p.est_occupee and self._place_compatible(v, p):
                p.est_occupee = True
                return p
        return None

    def marquer_libre(self, id_place: int) -> None:
        for p in self._places:
            if p.id_place == id_place:
                p.est_occupee = False
                return
