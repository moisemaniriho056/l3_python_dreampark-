import unittest
from Implementation.Voiture import Voiture


class VoitureTest(unittest.TestCase):

    def setUp(self):
        self.v = Voiture("AA-123-BB", 4.2, 1.8)

    def test_attributs(self):
        self.assertEqual("AA-123-BB", self.v.get_immatriculation())
        self.assertAlmostEqual(4.2, self.v.get_longueur())
        self.assertAlmostEqual(1.8, self.v.get_hauteur())


if __name__ == "__main__":
    unittest.main()
