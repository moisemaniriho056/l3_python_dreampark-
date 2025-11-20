import unittest
from datetime import datetime

from Implementation.Entretien import Entretien
from Implementation.Voiture import Voiture


class EntretienTest(unittest.TestCase):

    def test_creation_entretien(self):
        v = Voiture("AA-123-BB", 4.0, 1.8)
        d = datetime(2025, 1, 2, 9, 0)
        e = Entretien(2, 80.0, v, "Révision complète", d)

        self.assertEqual(2, e.get_code())
        self.assertEqual("Entretien", e.get_libelle())
        self.assertEqual(80.0, e.get_prix())
        self.assertEqual(v, e.get_voiture())
        self.assertEqual("Révision complète", e.get_description())
        self.assertEqual(d, e.get_date_heure())


if __name__ == "__main__":
    unittest.main()
