import unittest
from datetime import datetime

from Implementation.Maintenance import Maintenance
from Implementation.Voiture import Voiture


class MaintenanceTest(unittest.TestCase):

    def test_creation_maintenance(self):
        v = Voiture("AA-123-BB", 4.0, 1.8)
        d = datetime(2025, 1, 3, 14, 0)
        m = Maintenance(3, 150.0, v, "Changement frein", d)

        self.assertEqual(3, m.get_code())
        self.assertEqual("Maintenance", m.get_libelle())
        self.assertEqual(150.0, m.get_prix())
        self.assertEqual(v, m.get_voiture())
        self.assertEqual("Changement frein", m.get_description())
        self.assertEqual(d, m.get_date_heure())


if __name__ == "__main__":
    unittest.main()
