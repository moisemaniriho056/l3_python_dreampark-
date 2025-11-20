import unittest

from Implementation.Voiturier import Voiturier


class VoiturierTest(unittest.TestCase):
    def setUp(self):
        """Creation d'un voiturier pour le test"""
        self.voiturier = Voiturier()

    def tearDown(self):
        """Effacer l'objet de test"""
        self.voiturier = None

    def livrerVoitureTest(self):
        """Verifier si la voiture est bien livré"""
        self.fail()

    def getnumVoiturierTest(self):
        """Verifier le getteur de num voiturier"""
        self.fail()

    def setnumVoiturierTest(self):
        """Verifier le setteur de num voiturier"""
        self.fail()

if __name__ == '__main__':
    unittest.main()
