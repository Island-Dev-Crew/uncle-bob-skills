#!/usr/bin/env python3
"""Exercise the catalog CLI in a disposable copy. Exit 0 on success, 1 on test failure."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CatalogTest(unittest.TestCase):
    def test_rejects_stale_missing_and_misdirected_entries(self):
        with tempfile.TemporaryDirectory() as name:
            copy = Path(name)
            (copy / "docs").mkdir()
            for doc in ("catalog.md", "02-ROSTER-50.md"):
                shutil.copyfile(ROOT / "docs" / doc, copy / "docs" / doc)
            for source in (ROOT / "skills").iterdir():
                if not (source / "SKILL.md").is_file():
                    continue
                skill = copy / "skills" / source.name
                (skill / "agents").mkdir(parents=True)
                for item in ("SKILL.md", "agents/openai.yaml"):
                    shutil.copyfile(source / item, skill / item)
                for tool in (source / "scripts").glob("*"):
                    if tool.is_file() and tool.suffix in (".py", ".sh"):
                        (skill / "scripts").mkdir(exist_ok=True)
                        (skill / "scripts" / tool.name).touch()
            scripts = copy / "scripts"
            scripts.mkdir()
            script = shutil.copyfile(ROOT / "scripts/check-catalog.py", scripts / "check-catalog.py")

            def check(expected, *args):
                proc = subprocess.run([sys.executable, str(script), *args],
                                      capture_output=True, text=True)
                self.assertEqual(proc.returncode, expected, proc.stdout + proc.stderr)
                return proc.stdout + proc.stderr

            check(0)
            page = copy / "docs/catalog.md"
            original = page.read_bytes()
            page.write_bytes(original.replace(b"01 ", b"91 ", 1))
            self.assertIn("Stale catalog", check(1))
            check(0, "--write")
            self.assertEqual(original, page.read_bytes())
            ui = copy / "skills/seat-relay/agents/openai.yaml"
            source = ui.read_text(encoding="utf-8")
            ui.write_text(source.replace("$seat-relay", "$other"), encoding="utf-8")
            self.assertIn("starter prompt", check(2))
            self.assertEqual(original, page.read_bytes())
            ui.write_text(source, encoding="utf-8")
            (copy / "skills/seat-relay/SKILL.md").rename(copy / "moved.md")
            self.assertIn("historical number", check(2, "--write"))
            self.assertEqual(original, page.read_bytes())


if __name__ == "__main__":
    unittest.main()
