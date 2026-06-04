import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.chrono_snapshot import ChronoSnapshot


class TestChronoSnapshot(unittest.TestCase):

    def setUp(self):
        self.chrono = ChronoSnapshot(session_id="test_session_001")
        self.chrono.clear_snapshot()

    def tearDown(self):
        self.chrono.clear_snapshot()

    def test_capture_and_rewind(self):
        context = {"cart": ["item_a", "item_b"], "user_id": 42, "total": 99.5}
        self.assertTrue(self.chrono.capture_state(context))

        context["cart"].append("item_c")
        context["total"] = 0

        restored = self.chrono.rewind_state()
        self.assertIsNotNone(restored)
        self.assertEqual(restored["cart"], ["item_a", "item_b"])
        self.assertEqual(restored["total"], 99.5)
        self.assertNotIn("item_c", restored["cart"])

    def test_rewind_without_snapshot_returns_none(self):
        self.chrono.clear_snapshot()
        self.assertIsNone(self.chrono.rewind_state())

    def test_clear_snapshot(self):
        self.chrono.capture_state({"ok": True})
        self.chrono.clear_snapshot()
        self.assertFalse(self.chrono.snapshot_file.exists())


if __name__ == "__main__":
    unittest.main()
