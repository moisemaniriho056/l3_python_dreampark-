# Implementation/Panneau_affichage.py

class PanneauAffichage:
    """
    Panneau d'affichage placé à l'entrée d'un accès.
    Il affiche le nombre de places libres dans le parking.
    """

    def __init__(self, nom_acces: str):
        """
        nom_acces : nom ou identifiant de l'accès associé
        """
        self._nom_acces = nom_acces
        self._nb_places_libres = 0

    def get_nom_acces(self) -> str:
        return self._nom_acces

    def get_nb_places_libres(self) -> int:
        return self._nb_places_libres

    def mettre_a_jour(self, nb_places_libres: int):
        """
        Met à jour l'affichage du nombre de places libres.
        """
        self._nb_places_libres = int(nb_places_libres)

    def __str__(self) -> str:
        return f"[Accès {self._nom_acces}] Places libres : {self._nb_places_libres}"
