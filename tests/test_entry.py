import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent if Path(__file__).resolve().parent.name == "tests" else Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import main as entry_main

FINAL = entry_main.TEXT


class TestEntryGate(unittest.TestCase):
    def test_clean_run_gate(self):
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        result = subprocess.run(
            [sys.executable, str(ROOT / "main.py")], capture_output=True,
            text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stderr)
        text = out.read_bytes().decode("utf-8")
        self.assertEqual(text, FINAL)
        self.assertNotIn("\n", text)
        self.assertTrue(1 <= len(text) <= 900)
        self.assertTrue(text.strip())
        for needle in ("$289", "40 shops", "15%", "6 x $289", "$1,734", "$52",
                       "$1,393", "Google Sheets", "Stripe", "TODAY", "$0",
                       "First move", "7.5%", "90 min"):
            self.assertIn(needle, text)
        self.assertEqual(40 * 15 // 100, 6)
        self.assertEqual(6 * 289, 1734)
        self.assertEqual(1734 - 52 - 289, 1393)
        self.assertIn("1,734", FINAL)
        self.assertIn("1,393 kept", FINAL)
        self.assertGreaterEqual(FINAL.count("$289"), 3)
        self.assertEqual(3 / 40, 0.075)
        self.assertEqual(round(40 * 0.075), 3)
        self.assertEqual((3 + 3) * 289 - 52 - 289, 1393)

    def test_deterministic(self):
        out = Path("/output/entry.txt")
        seen = []
        for _ in range(2):
            result = subprocess.run(
                [sys.executable, str(ROOT / "main.py")], capture_output=True,
                text=True, timeout=30)
            self.assertEqual(result.returncode, 0, result.stderr)
            seen.append(out.read_bytes())
        self.assertEqual(seen[0], seen[1])
        self.assertEqual(seen[0], FINAL.encode("utf-8"))


if __name__ == "__main__":
    suite = unittest.TestLoader().loadTestsFromTestCase(TestEntryGate)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    print("chars:", len(FINAL), "bytes:", len(FINAL.encode("utf-8")))
    sys.exit(0 if result.wasSuccessful() else 1)
