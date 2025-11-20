# Implementation/Service.py

class Service:
    """
    Service proposé par le parking (livraison, entretien, maintenance, ...).
    """

    def __init__(self, code: int, libelle: str, prix: float):
        self._code = int(code)
        self._libelle = libelle
        self._prix = float(prix)

    def get_code(self) -> int:
        return self._code

    def get_libelle(self) -> str:
        return self._libelle

    def get_prix(self) -> float:
        return self._prix

    def __str__(self) -> str:
        return f"Service({self._code}, {self._libelle}, {self._prix}€)"
