import unittest

from Implementation.Teleporteur import Teleporteur
from Implementation.Place import Place
from Implementation.Voiture import Voiture


class TeleporteurTest(unittest.TestCase):

    def setUp(self):
        self.place = Place(1, 0, 5.0, 2.0)
        self.teleporteur = Teleporteur()

    def test_garer_voiture(self):
        v = Voiture("AA-123-BB", 4.0, 1.8)
        self.teleporteur.garer(v, self.place)
        self.assertFalse(self.place.est_libre())
        self.assertEqual(v, self.place.get_voiture())

    def test_sortir_voiture(self):
        v = Voiture("AA-123-BB", 4.0, 1.8)
        self.teleporteur.garer(v, self.place)

        sortie = self.teleporteur.sortir(self.place)
        self.assertEqual(v, sortie)
        self.assertTrue(self.place.est_libre())


if __name__ == "__main__":
    unittest.main()
