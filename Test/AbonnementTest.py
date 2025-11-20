import unittest
from datetime import date

from Implementation.Client import Client
from Implementation.Voiture import Voiture
from Implementation.Abonnement import Abonnement
from Implementation.Service import Service


class AbonnementTest(unittest.TestCase):

    def test_creation_abonnement_et_services(self):
        c = Client(1, "Dupont", "Alice")
        v = Voiture("AA-123-BB", 4.0, 1.8)
        abo = Abonnement(c, v, date(2025, 1, 1), 12, pack_garanti=True)

        self.assertEqual(c, abo.get_client())
        self.assertEqual(v, abo.get_voiture())
        self.assertTrue(abo.a_pack_garanti())
        self.assertIn(abo, c.get_abonnements())

        s1 = Service(1, "Livraison simple", 20.0)
        s2 = Service(2, "Nettoyage", 15.0)
        abo.ajouter_service(s1)
        abo.ajouter_service(s2)

        self.assertEqual(2, len(abo.get_services()))
        self.assertAlmostEqual(35.0, abo.montant_services())


if __name__ == "__main__":
    unittest.main()
