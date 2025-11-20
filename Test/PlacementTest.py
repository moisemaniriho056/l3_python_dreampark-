import unittest
from datetime import datetime, timedelta

from Implementation.Placement import Placement
from Implementation.Voiture import Voiture
from Implementation.Place import Place
from Implementation.Service import Service


class PlacementTest(unittest.TestCase):

    def setUp(self):
        self.voiture = Voiture("AA-123-BB", 4.0, 1.8)
        self.place = Place(1, 0, 5.0, 2.0)
        self.t0 = datetime(2025, 1, 1, 10, 0)
        self.placement = Placement(self.voiture, self.place, self.t0, "Nord")

    def test_creation_placement(self):
        self.assertEqual(self.voiture, self.placement.get_voiture())
        self.assertEqual(self.place, self.placement.get_place())
        self.assertEqual(self.t0, self.placement.get_date_entree())
        self.assertEqual("Nord", self.placement.get_acces_entree())
        self.assertIsNone(self.placement.get_date_sortie())
        self.assertIsNone(self.placement.get_acces_sortie())
        self.assertEqual([], self.placement.get_services())

    def test_cloture_placement_et_duree(self):
        t1 = self.t0 + timedelta(minutes=90)  # 1h30
        self.placement.cloturer(t1, "Sud")

        self.assertEqual(t1, self.placement.get_date_sortie())
        self.assertEqual("Sud", self.placement.get_acces_sortie())

        duree = self.placement.duree_minutes()
        self.assertAlmostEqual(90.0, duree)

    def test_montant_services(self):
        s1 = Service(1, "Livraison", 20.0)
        s2 = Service(2, "Entretien", 50.0)
        self.placement.ajouter_service(s1)
        self.placement.ajouter_service(s2)

        self.assertAlmostEqual(70.0, self.placement.montant_services())


if __name__ == "__main__":
    unittest.main()
