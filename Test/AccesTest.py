import unittest

from Implementation.Parking import Parking
from Implementation.Place import Place
from Implementation.Voiture import Voiture
from Implementation.Acces import Acces


class AccesTest(unittest.TestCase):

    def setUp(self):
        self.parking = Parking("DreamPark")
        self.parking.ajouter_place(Place(1, 0, 5.0, 2.0))
        self.parking.ajouter_place(Place(2, 0, 5.0, 2.0))
        self.acces = Acces("Nord", self.parking)

    def test_initialisation(self):
        self.assertEqual("Nord", self.acces.get_nom())
        self.assertEqual(2, self.acces.get_panneau().get_nb_places_libres())

    def test_entrer_voiture_ok(self):
        v = Voiture("AA-123-BB", 4.0, 1.8)
        place = self.acces.entrer_voiture(v)

        self.assertIsNotNone(place)
        self.assertFalse(place.est_libre())
        self.assertEqual(v, place.get_voiture())
        self.assertEqual(1, self.acces.get_panneau().get_nb_places_libres())

    def test_entrer_voiture_aucune_place(self):
        v1 = Voiture("AA-111-AA", 4.0, 1.8)
        v2 = Voiture("BB-222-BB", 4.0, 1.8)
        self.acces.entrer_voiture(v1)
        self.acces.entrer_voiture(v2)

        self.assertEqual(0, self.acces.get_panneau().get_nb_places_libres())

        v3 = Voiture("CC-333-CC", 4.0, 1.8)
        place = self.acces.entrer_voiture(v3)
        self.assertIsNone(place)
        self.assertEqual(0, self.acces.get_panneau().get_nb_places_libres())

    def test_reprendre_voiture_simple(self):
        # On fait entrer une voiture
        v = Voiture("AA-123-BB", 4.0, 1.8)
        place = self.acces.entrer_voiture(v)
        self.assertIsNotNone(place)
        self.assertEqual(1, self.acces.get_panneau().get_nb_places_libres())

        # Le client revient chercher sa voiture
        voiture_sortie = self.acces.reprendre_voiture("AA-123-BB")

        # On récupère la bonne voiture
        self.assertIsNotNone(voiture_sortie)
        self.assertEqual("AA-123-BB", voiture_sortie.get_immatriculation())

        # La place est libérée et le panneau est mis à jour
        self.assertEqual(2, self.acces.get_panneau().get_nb_places_libres())

    def test_reprendre_voiture_inconnue(self):
        # Aucune voiture avec cette plaque dans le parking
        voiture_sortie = self.acces.reprendre_voiture("INCONNUE-000")

        self.assertIsNone(voiture_sortie)
        # Le nombre de places libres reste cohérent (parking vide : 2)
        self.assertEqual(2, self.acces.get_panneau().get_nb_places_libres())


if __name__ == "__main__":
    unittest.main()
