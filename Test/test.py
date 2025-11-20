import unittest, sys, os, importlib, traceback

#  Sécuriser le chemin vers Implementation
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMPL = os.path.join(BASE, "Implementation")
if IMPL not in sys.path:
    sys.path.insert(0, IMPL)

class TestSetup(unittest.TestCase):
    def test_imports(self):
        problems = []
        for mod in ["Client", "Parking", "Place", "Voiture"]:
            try:
                importlib.invalidate_caches()
                importlib.import_module(mod)
            except Exception as e:
                problems.append((mod, f"{type(e).__name__}: {e}"))
        if problems:
            details = "\n".join(f"- {m}: {msg}" for m, msg in problems)
            self.fail("Imports failing:\n" + details)

    def test_trivial(self):
        self.assertEqual(2 + 2, 4)

if __name__ == '__main__':
    unittest.main(verbosity=2)
