import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "projects/video-prompt-builder"))
from prompt_builder import build

class TestPromptBuilder(unittest.TestCase):
    def test_build(self):
        r = build("seaside-sunset")
        self.assertIn("plaid scarf", r["prompt"])
        self.assertIn("conversion", r["specs"])
    def test_unknown_scene(self):
        with self.assertRaises(ValueError): build("moon")

if __name__ == "__main__":
    unittest.main()
