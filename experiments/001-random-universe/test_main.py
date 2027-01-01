import importlib.util
import pathlib
import sys
import unittest


MODULE_PATH = pathlib.Path(__file__).with_name("main.py")
SPEC = importlib.util.spec_from_file_location("random_universe", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class RandomUniverseTests(unittest.TestCase):
    def test_seeded_generation_is_repeatable(self):
        first = MODULE.generate_universe(MODULE.random.Random(42))
        second = MODULE.generate_universe(MODULE.random.Random(42))
        self.assertEqual(first, second)

    def test_generated_values_stay_in_expected_ranges(self):
        universe = MODULE.generate_universe(MODULE.random.Random(7))
        self.assertGreaterEqual(universe.galaxies, 2_000)
        self.assertLessEqual(universe.galaxies, 80_000)
        self.assertGreaterEqual(universe.planets, universe.galaxies * 80_000)
        self.assertGreaterEqual(universe.civilizations, 3)
        self.assertGreaterEqual(universe.black_holes, 12)
        self.assertEqual(len(universe.events), 2)
        self.assertGreaterEqual(len(universe.civilization_details), 2)

    def test_render_contains_the_universe_sections(self):
        universe = MODULE.generate_universe(MODULE.random.Random(99))
        output = MODULE.render(universe, colors=False)
        self.assertIn("CHAOS-LAB :: RANDOM UNIVERSE", output)
        self.assertIn("Known civilizations", output)
        self.assertIn("Unexpected events", output)
        self.assertIn(universe.name, output)

    def test_serialize_returns_json_friendly_data(self):
        universe = MODULE.generate_universe(MODULE.random.Random(5))
        serialized = MODULE.serialize(universe, seed=5)
        self.assertEqual(serialized["seed"], 5)
        self.assertEqual(len(serialized["events"]), 2)
        self.assertEqual(len(serialized["civilization_details"]), len(universe.civilization_details))


if __name__ == "__main__":
    unittest.main()
