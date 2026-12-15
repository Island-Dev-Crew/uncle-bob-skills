#!/usr/bin/env python3
"""Exercise the catalog CLI in a disposable copy. Exit 0 on success, 1 on test failure."""
import os
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CatalogTest(unittest.TestCase):
    def test_pack_examples_require_explicit_checker_evidence(self):
        # Inline prose and line continuations must obey the same rule as proof blocks.
        examples = [ROOT / "docs/getting-started.md", *ROOT.glob("skills/*/SKILL.md")]
        legacy = []
        for path in examples:
            text = path.read_text(encoding="utf-8").replace("\\\n", " ")
            for line in text.splitlines():
                for args in re.findall(r"prove-gate\.sh\s+([^\x60]*?)\s+--\s", line):
                    if not re.search(r" --(?:strict|violation-code [0-9]+)$", " " + args):
                        legacy.append((path.parent.name, args))
        self.assertCountEqual(legacy, [
            ("known-dirty-fixture", "scripts/fixtures/sample-bad.txt scripts/fixtures/sample-good.txt"),
            ("known-dirty-fixture", "scripts/fixtures/missing.txt scripts/fixtures/sample-good.txt"),
        ])

    def test_checker_failures_are_not_staleness(self):
        script = ROOT / "scripts/check-catalog.py"
        reader, writer = os.pipe()
        os.close(reader)
        with os.fdopen(writer, "wb") as pipe:
            child = subprocess.run([sys.executable, str(script)], stdout=pipe)
            self.assertEqual(child.returncode, 2)
        child = subprocess.run([sys.executable, "-I", "-S", str(script)], capture_output=True)
        self.assertEqual(child.returncode, 2)
        self.assertIn(b"requirements.txt", child.stderr)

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
            check(2, "--w")
            self.assertIn("Stale catalog", check(1))
            check(0, "--write")
            self.assertEqual(original, page.read_bytes())
            target = copy / "elsewhere.md"
            target.write_bytes(b"unrelated")
            page.unlink()
            page.symlink_to(target)
            check(2, "--write")
            self.assertEqual(b"unrelated", target.read_bytes())
            page.unlink()
            os.link(target, page)
            check(0, "--write")
            self.assertEqual(b"unrelated", target.read_bytes())
            self.assertEqual(original, page.read_bytes())
            docs = copy / "docs"
            docs.rename(copy / "moved-docs")
            docs.symlink_to(copy / "moved-docs", target_is_directory=True)
            check(2, "--write")
            docs.unlink()
            (copy / "moved-docs").rename(docs)
            ui = copy / "skills/seat-relay/agents/openai.yaml"
            source = ui.read_text(encoding="utf-8")
            ui.write_text(source.replace("$seat-relay", "$other"), encoding="utf-8")
            self.assertIn("starter prompt", check(2))
            self.assertEqual(original, page.read_bytes())
            ui.write_text(source, encoding="utf-8")
            skill_file = copy / "skills/seat-relay/SKILL.md"
            content = skill_file.read_text(encoding="utf-8")
            for bad in ("true", "x" * 201, "short"):
                lines = content.splitlines(keepends=True)
                lines[2] = f"description: {bad}\n"
                skill_file.write_text("".join(lines), encoding="utf-8")
                self.assertIn("discovery", check(2, "--write"))
                self.assertEqual(original, page.read_bytes())
            skill_file.write_text(content, encoding="utf-8")
            skill_file.rename(copy / "moved.md")
            self.assertIn("historical number", check(2, "--write"))
            self.assertEqual(original, page.read_bytes())


if __name__ == "__main__":
    unittest.main()
