import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "projects/parking-lot"))
from parking import layout, site_size, render

class TestParking(unittest.TestCase):
    def test_200_spaces(self):
        self.assertEqual(len(list(layout(10, 20))), 200)
    def test_site_size(self):
        self.assertEqual(site_size(10, 20), (50.0, 74.0))
    def test_render(self):
        self.assertIn("<svg", render(2, 3))

if __name__ == "__main__":
    unittest.main()
