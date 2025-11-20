import unittest
from datetime import datetime, timedelta

from Implementation.Statistiques import Statistiques
from Implementation.Placement import Placement
from Implementation.Voiture import Voiture
from Implementation.Place import Place
from Implementation.Service import Service


class StatistiquesTest(unittest.TestCase):

    def setUp(self):
        place = Place(1, 0, 5.0, 2.0)

        v1 = Voiture("AA-123-BB", 4.0, 1.8)
        v2 = Voiture("CC-456-DD", 4.2, 1.9)

        t0 = datetime(2025, 1, 1, 8, 0)
        t1 = t0 + timedelta(minutes=60)
        t2 = t0 + timedelta(minutes=30)
        t3 = t0 + timedelta(minutes=90)

        p1 = Placement(v1, place, t0, "Nord")
        p1.cloturer(t1, "Nord")  # 60 min
        p1.ajouter_service(Service(1, "Livraison", 20.0))

        p2 = Placement(v1, place, t2, "Sud")
        p2.cloturer(t3, "Sud")  # 60 min aussi
        p2.ajouter_service(Service(2, "Entretien", 50.0))

        p3 = Placement(v2, place, t0, "Nord")
        # pas encore sorti -> pas de durée

        self.stats = Statistiques([p1, p2, p3])

    def test_nb_passages_total(self):
        self.assertEqual(3, self.stats.nb_passages_total())

    def test_nb_passages_par_voiture(self):
        res = self.stats.nb_passages_par_voiture()
        self.assertEqual(2, res["AA-123-BB"])
        self.assertEqual(1, res["CC-456-DD"])

    def test_temps_moyen_stationnement(self):
        # deux placements clôturés de 60 min -> moyenne = 60
        self.assertAlmostEqual(60.0, self.stats.temps_moyen_stationnement())

    def test_chiffre_affaires_services(self):
        # 20 + 50 = 70
        self.assertAlmostEqual(70.0, self.stats.chiffre_affaires_services())


if __name__ == "__main__":
    unittest.main()
