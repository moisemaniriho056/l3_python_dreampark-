import unittest
from Implementation.Service import Service


class ServiceTest(unittest.TestCase):

    def test_attributs(self):
        s = Service(1, "Livraison simple", 25.0)
        self.assertEqual(1, s.get_code())
        self.assertEqual("Livraison simple", s.get_libelle())
        self.assertAlmostEqual(25.0, s.get_prix())


if __name__ == "__main__":
    unittest.main()
