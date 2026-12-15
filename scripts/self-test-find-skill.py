#!/usr/bin/env python3
"""Check discovery from the command line and all 50 catalog routes in memory."""
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/find-skill.py"


class DiscoveryTest(unittest.TestCase):
    def cli(self, expected, *args, script=SCRIPT):
        result = subprocess.run([sys.executable, "-I", "-S", str(script), *args],
                                cwd=script.parent, capture_output=True, encoding="utf-8")
        self.assertEqual(expected, result.returncode, result.stdout + result.stderr)
        return result

    def test_every_catalog_route(self):
        finder = runpy.run_path(str(SCRIPT))
        skills = finder["catalog"](ROOT)
        self.assertEqual(50, len(skills))
        for item in skills:
            with self.subTest(slug=item.slug):
                for query in (str(item.number), f"#{item.number:02}", item.slug, item.name):
                    self.assertEqual([item], finder["find"](skills, query))
                self.assertIn("Use $" + item.slug + ".", finder["brief"](item))
                self.assertLess(len(finder["brief"](item)), 650)

    def test_scope_and_search(self):
        one = self.cli(0, "--brief", "#1").stdout
        self.assertIn("Use $seat-relay.", one)
        self.assertIn("Plan only", one)
        self.assertIn("data", one)
        self.assertNotIn("Known-Dirty", one)
        self.assertIn("skills/known-dirty-fixture/SKILL.md", self.cli(0, "known", "bad").stdout)
        self.assertIn("Coverage Gaming Audit", self.cli(0, "PYTHON", "tests").stdout)
        self.assertIn("Mutant Hunt", self.cli(0, "mutation").stdout)
        self.assertIn("more than one", self.cli(2, "--brief", "mutation").stderr)
        self.assertEqual("", self.cli(1, "missing-skill-xyz").stdout)
        self.cli(1, "#51")
        self.cli(2, "   ")
        self.cli(2, "...")
        self.cli(2)
        self.cli(2, "--unknown")

    def test_disconnected_output_is_an_error(self):
        for stream, query in (("stdout", "15"), ("stderr", "missing-skill"), ("stdout", "--help")):
            with self.subTest(stream=stream, query=query):
                reader, writer = os.pipe()
                os.close(reader)
                with os.fdopen(writer, "wb") as pipe:
                    result = subprocess.run([sys.executable, "-I", "-S", str(SCRIPT), query],
                                            **{stream: pipe})
                    self.assertEqual(2, result.returncode)

    def test_damaged_catalog_cannot_issue_a_brief(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "scripts").mkdir()
            (root / "docs").mkdir()
            script = shutil.copyfile(SCRIPT, root / "scripts" / SCRIPT.name)
            page = root / "docs/catalog.md"
            original = (ROOT / "docs/catalog.md").read_text(encoding="utf-8")
            self.cli(2, "--brief", "1", script=script)
            page.symlink_to(ROOT / "docs/catalog.md")
            self.cli(2, "--brief", "1", script=script)
            page.unlink()
            for old, new in (("### 02", "### 01"), ("### 01", "### 00"),
                             ("specifier-seat", "seat-relay"), ("seat-relay", "../other"),
                             ("Seat Relay", "Seat\x1bRelay"), ("**Playbook**", "**Tool**")):
                with self.subTest(replacement=new):
                    self.assertIn(old, original)
                    page.write_text(original.replace(old, new, 1), encoding="utf-8")
                    result = self.cli(2, "--brief", "1", script=script)
                    self.assertEqual("", result.stdout)
                    self.assertIn("catalog", result.stderr)


if __name__ == "__main__":
    unittest.main()
