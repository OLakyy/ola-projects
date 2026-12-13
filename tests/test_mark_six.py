import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "projects/mark-six-stats"))
from mark_six import zodiac, wave, frequency, hot_numbers

class TestMarkSix(unittest.TestCase):
    def test_zodiac(self):
        self.assertEqual(zodiac(13), "马")
        self.assertEqual(zodiac(46), "鸡")
        self.assertEqual(zodiac(2), "蛇")
    def test_wave(self):
        self.assertEqual(wave(1), "red"); self.assertEqual(wave(3), "blue")
        self.assertEqual(wave(5), "green")
    def test_frequency(self):
        stats = frequency([[34,36,38,20,23,40,13]])
        self.assertEqual(sum(stats["numbers"].values()), 7)
        self.assertEqual(stats["zodiacs"]["鸡"], 1)
    def test_invalid(self):
        with self.assertRaises(ValueError): zodiac(50)
        with self.assertRaises(ValueError): frequency([[1,2,3]])

if __name__ == "__main__":
    unittest.main()
