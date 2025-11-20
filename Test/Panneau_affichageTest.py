# Test/Panneau_affichageTest.py

import unittest

from Implementation.Panneau_affichage import PanneauAffichage
from Implementation.Parking import Parking
from Implementation.Place import Place
from Implementation.Voiture import Voiture


class PanneauAffichageTest(unittest.TestCase):

    def setUp(self):
        # on crée un parking avec 2 places
        self.parking = Parking("DreamPark")
        self.parking.ajouter_place(Place(1, 0, 5.0, 2.0))
        self.parking.ajouter_place(Place(2, 0, 5.0, 2.0))

        # on crée un panneau pour l'accès nord
        self.panneau = PanneauAffichage("Nord")

    def test_initialement_zero(self):
        self.assertEqual("Nord", self.panneau.get_nom_acces())
        self.assertEqual(0, self.panneau.get_nb_places_libres())

    def test_mettre_a_jour_depuis_parking(self):
        # au début, toutes les places sont libres
        nb_libres = self.parking.get_nb_places_libres()
        self.panneau.mettre_a_jour(nb_libres)
        self.assertEqual(2, self.panneau.get_nb_places_libres())

        # on gare une voiture -> 1 place libre
        v = Voiture("AA-123-BB", 4.0, 1.8)
        self.parking.affecter_place(v)

        nb_libres = self.parking.get_nb_places_libres()
        self.panneau.mettre_a_jour(nb_libres)
        self.assertEqual(1, self.panneau.get_nb_places_libres())


if __name__ == "__main__":
    unittest.main()
