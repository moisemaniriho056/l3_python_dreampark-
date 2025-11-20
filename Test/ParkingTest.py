# Test/ParkingTest.py

import unittest
from Implementation.Parking import Parking
from Implementation.Place import Place
from Implementation.Voiture import Voiture


class ParkingTest(unittest.TestCase):

    def setUp(self):
        self.parking = Parking("DreamPark")

        # On ajoute 3 places :
        # - 2 au niveau 0
        # - 1 au niveau 1
        self.place1 = Place(1, 0, 5.0, 2.0)
        self.place2 = Place(2, 0, 4.5, 1.9)
        self.place3 = Place(3, 1, 6.0, 2.2)

        self.parking.ajouter_place(self.place1)
        self.parking.ajouter_place(self.place2)
        self.parking.ajouter_place(self.place3)

    def test_nb_places_total(self):
        self.assertEqual(3, self.parking.get_nb_places())

    def test_nb_places_libres_initialement(self):
        self.assertEqual(3, self.parking.get_nb_places_libres())

    def test_ajouter_place_numero_deja_pris_declenche_exception(self):
        with self.assertRaises(ValueError):
            self.parking.ajouter_place(Place(1, 0, 5.0, 2.0))

    def test_trouver_place_pour_voiture_compatible(self):
        v = Voiture("AA-123-BB", 4.0, 1.8)
        place = self.parking.trouver_place_pour(v)
        self.assertIsNotNone(place)
        # la place trouvée doit être libre et compatible
        self.assertTrue(place.peut_accueillir(v))

    def test_affecter_place_gare_voiture_et_diminue_nb_libres(self):
        v = Voiture("AA-123-BB", 4.0, 1.8)
        place = self.parking.affecter_place(v)

        self.assertIsNotNone(place)
        self.assertTrue(place.est_occupee())
        self.assertEqual(v, place.get_voiture())
        self.assertEqual(2, self.parking.get_nb_places_libres())

    def test_affecter_place_retourne_none_si_aucune_place(self):
        # on crée une voiture énorme qui ne passe nulle part
        v = Voiture("BIG-999", 100.0, 10.0)
        place = self.parking.affecter_place(v)
        self.assertIsNone(place)
        # rien n'a changé dans le parking
        self.assertEqual(3, self.parking.get_nb_places_libres())

    def test_liberer_place(self):
        v = Voiture("AA-123-BB", 4.0, 1.8)
        place = self.parking.affecter_place(v)
        num = place.get_numero()

        self.parking.liberer_place(num)

        self.assertTrue(self.parking.get_place(num).est_libre())
        self.assertEqual(3, self.parking.get_nb_places_libres())


if __name__ == "__main__":
    unittest.main()
