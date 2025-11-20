import unittest
from datetime import datetime

from Implementation.Livraison import Livraison
from Implementation.Voiture import Voiture


class LivraisonTest(unittest.TestCase):

    def test_creation_livraison(self):
        v = Voiture("AA-123-BB", 4.0, 1.8)
        d = datetime(2025, 1, 1, 10, 30)
        liv = Livraison(1, 30.0, v, "Place du Capitole", d)

        self.assertEqual(1, liv.get_code())
        self.assertEqual("Livraison", liv.get_libelle())
        self.assertEqual(30.0, liv.get_prix())
        self.assertEqual(v, liv.get_voiture())
        self.assertEqual("Place du Capitole", liv.get_adresse())
        self.assertEqual(d, liv.get_date_heure())


if __name__ == "__main__":
    unittest.main()
