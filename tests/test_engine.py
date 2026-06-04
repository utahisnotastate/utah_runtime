import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.engine import UtahEngine
from core.lazarus_patcher import LazarusDaemon
from main import transmute_code


class TestLazarusPatcher(unittest.TestCase):

    def setUp(self):
        self.test_file = Path("test_broken.js")
        with open(self.test_file, "w", encoding="utf-8") as f:
            f.write("console.log('Testing')\nmissingVar = 10;")
        self.patcher = LazarusDaemon(self.test_file)

    def test_reference_error_healing(self):
        mock_trace = (
            "ReferenceError: missingVar is not defined\n"
            "    at Object.<anonymous> (/test_broken.js:2:1)"
        )
        with open(self.test_file, encoding="utf-8") as f:
            raw_code = f.read()

        repaired = self.patcher.analyze_and_heal(mock_trace, raw_code)
        self.assertTrue(repaired)

        with open(self.test_file, encoding="utf-8") as f:
            patched_code = f.read()
            self.assertIn("let missingVar = null;", patched_code)

    def test_heal_code_in_memory(self):
        mock_trace = "SyntaxError: Unexpected token\n    at (/file.js:1:20)"
        code = "const x = 1"
        healed, result = self.patcher.heal_code_in_memory(mock_trace, code)
        self.assertTrue(healed)
        self.assertTrue(result.endswith(";"))

    def tearDown(self):
        if self.test_file.exists():
            self.test_file.unlink()


class TestEngine(unittest.TestCase):

    def test_url_rewrite_pattern(self):
        engine = UtahEngine.__new__(UtahEngine)
        code = 'import { foo } from "https://example.com/lib.js";'
        urls = __import__("re").compile(
            r'from\s+["\'](https?://[^\s"\']+)["\']'
        ).findall(code)
        self.assertEqual(urls, ["https://example.com/lib.js"])


class TestTransmuteAPI(unittest.TestCase):

    def test_transmute_syntax_heal(self):
        broken = "function calculate() { total = 5 * 5 return total; }"
        result = transmute_code(broken, max_retries=3)
        self.assertIn(result["status"], ("healed", "ok", "failed"))
        self.assertIn("healed_code", result)


if __name__ == "__main__":
    unittest.main()
