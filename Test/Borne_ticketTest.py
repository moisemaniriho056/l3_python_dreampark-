import unittest

from Implementation.Borne_ticket import BorneTicket
from Implementation.Parking import Parking
from Implementation.Place import Place
from Implementation.Voiture import Voiture


class BorneTicketTest(unittest.TestCase):

    def setUp(self):
        self.parking = Parking("DreamPark")
        self.parking.ajouter_place(Place(1, 0, 5.0, 2.0))
        self.parking.ajouter_place(Place(2, 0, 4.0, 1.9))
        self.borne = BorneTicket(self.parking)

    def test_demander_place_compatible(self):
        v = Voiture("AA-123-BB", 4.0, 1.8)
        place = self.borne.demander_place(v)
        self.assertIsNotNone(place)
        self.assertTrue(place.peut_accueillir(v))

    def test_demander_place_aucune_disponible(self):
        v = Voiture("BIG-999", 100.0, 10.0)
        place = self.borne.demander_place(v)
        self.assertIsNone(place)


if __name__ == "__main__":
    unittest.main()
