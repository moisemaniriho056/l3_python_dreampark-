import unittest
from Implementation.Place import Place
from Implementation.Voiture import Voiture


class PlaceTest(unittest.TestCase):

    def setUp(self):
        self.place = Place(1, 0, 5.0, 2.0)

    def test_init_libre(self):
        self.assertTrue(self.place.est_libre())
        self.assertFalse(self.place.est_occupee())
        self.assertIsNone(self.place.get_voiture())

    def test_peut_accueillir_voiture_ok(self):
        v = Voiture("AA-123-BB", 4.0, 1.8)
        self.assertTrue(self.place.peut_accueillir(v))

    def test_voiture_trop_longue(self):
        v = Voiture("AA-123-BB", 6.0, 1.8)
        self.assertFalse(self.place.peut_accueillir(v))

    def test_voiture_trop_haute(self):
        v = Voiture("AA-123-BB", 4.0, 2.5)
        self.assertFalse(self.place.peut_accueillir(v))

    def test_garer_et_liberer(self):
        v = Voiture("AA-123-BB", 4.0, 1.8)
        self.place.garer(v)
        self.assertTrue(self.place.est_occupee())
        self.assertEqual(self.place.get_voiture(), v)

        self.place.liberer()
        self.assertTrue(self.place.est_libre())
        self.assertIsNone(self.place.get_voiture())


if __name__ == "__main__":
    unittest.main()
