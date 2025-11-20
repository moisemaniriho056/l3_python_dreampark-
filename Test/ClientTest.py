import unittest

from Implementation.Client import Client


class ClientTest(unittest.TestCase):

    def test_creation_client(self):
        c = Client(1, "Dupont", "Alice", "0600000000", "alice@example.com")
        self.assertEqual(1, c.get_id())
        self.assertEqual("Dupont", c.get_nom())
        self.assertEqual("Alice", c.get_prenom())
        self.assertEqual("0600000000", c.get_telephone())
        self.assertEqual("alice@example.com", c.get_email())


if __name__ == "__main__":
    unittest.main()
