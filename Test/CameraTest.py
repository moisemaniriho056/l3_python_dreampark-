import unittest
from Implementation.Camera import Camera
from Implementation.Voiture import Voiture


class CameraTest(unittest.TestCase):

    def test_lecture_immatriculation(self):
        cam = Camera()
        v = Voiture("AA-123-BB", 4.0, 1.8)

        cam.lire(v)
        self.assertEqual("AA-123-BB", cam.get_derniere_immatriculation())


if __name__ == "__main__":
    unittest.main()
