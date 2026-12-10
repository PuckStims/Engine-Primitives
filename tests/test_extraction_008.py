"""Can a mechanism be copied alone and tested with no installed site packages?"""

import ast
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
PILOTS = ("TMP-009", "TMP-018", "VAL-008", "CRT-011")


class ExtractionTests(unittest.TestCase):
    def test_standalone_pilots(self):
        for identifier in PILOTS:
            with self.subTest(identifier=identifier), TemporaryDirectory() as folder:
                source = ROOT / "mechanisms" / identifier
                target = Path(folder) / "relocated" / identifier
                shutil.copytree(source, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
                self.assertTrue((target / "README.md").is_file())
                for path in target.glob("*.py"):
                    tree = ast.parse(path.read_text(encoding="utf-8"))
                    for node in ast.walk(tree):
                        if isinstance(node, ast.ImportFrom) and node.module:
                            self.assertFalse(node.module.startswith("engine_primitives"), path.name)
                        if isinstance(node, ast.Import):
                            self.assertTrue(all(not alias.name.startswith("engine_primitives") for alias in node.names), path.name)
                process = subprocess.run([sys.executable, "-I", "-S", str(target / "test_reference.py")],
                                         cwd=target, capture_output=True, text=True, timeout=20)
                self.assertEqual(process.returncode, 0, process.stdout + process.stderr)
                self.assertIn("OK", process.stderr)


if __name__ == "__main__":
    unittest.main()
