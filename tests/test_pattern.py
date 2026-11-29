"""Stdlib unittest for the offline cookbook pattern."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
import pattern


class PatternTest(unittest.TestCase):
    def test_sample_normalization(self):
        self.assertEqual(pattern.pattern(pattern.SAMPLE), {"id":"123","created_at":"2026-03-04T05:06:07Z","text":"hello","author":"alice"})

    def test_output_is_json_serializable(self):
        import json
        json.dumps(pattern.pattern(pattern.SAMPLE))


if __name__ == "__main__":
    unittest.main()
