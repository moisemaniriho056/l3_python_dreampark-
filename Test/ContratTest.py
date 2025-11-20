import unittest
from datetime import date

from Implementation.Client import Client
from Implementation.Voiture import Voiture
from Implementation.Abonnement import Abonnement
from Implementation.Service import Service
from Implementation.Contrat import Contrat


class ContratTest(unittest.TestCase):

    def test_montant_total(self):
        c = Client(1, "Dupont", "Alice")
        v = Voiture("AA-123-BB", 4.0, 1.8)
        abo = Abonnement(c, v, date(2025, 1, 1), 12, pack_garanti=True)

        s1 = Service(1, "Livraison", 20.0)
        s2 = Service(2, "Entretien", 50.0)
        abo.ajouter_service(s1)
        abo.ajouter_service(s2)

        contrat = Contrat(abo, date(2025, 1, 5), montant_forfait=100.0)

        # total = forfait 100 + 20 + 50 = 170
        self.assertAlmostEqual(170.0, contrat.montant_total())


if __name__ == "__main__":
    unittest.main()
