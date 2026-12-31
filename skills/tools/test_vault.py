"""Run seed-vault against isolated folders without root, a bridge or Git."""
import runpy
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]


class VaultTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.vault = self.root / "demo"
        self.vault.mkdir()
        shutil.copy(REPO / "backend/scripts/seed-vault.sh", self.root)
        (self.root / "_common.sh").write_text("""
set -euo pipefail
REPO_ROOT="$PWD"
VAULT_ROOT="$(dirname "$0")"
valid_vault_name() { return 0; }
require_root() { :; }
vault_configured() { return 0; }
own_by_vault_uid() { :; }
as_vault_uid() { "$@"; }
history_repo_init() { :; }
history_commit() { :; }
github_enabled() { return 1; }
""")

    def seed(self, *args, success=True):
        result = subprocess.run(
            ["bash", str(self.root / "seed-vault.sh"), "demo", *args],
            cwd=REPO, capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout + result.stderr

    def test_new(self):
        self.seed()
        self.assertFalse(list(self.vault.rglob("CLAUDE.md")))
        for folder in ("", "_templates/area-project", "_templates/area-topic"):
            self.assertTrue((self.vault / folder / "AGENTS.md").is_file())
        self.assertIn("already has AGENTS.md", self.seed(success=False))
        self.assertIn("0 file(s) updated", self.seed("--upgrade"))

    def test_legacy_and_mixed(self):
        old = self.vault / "CLAUDE.md"
        old.write_text("Schema version: 2\ncustom rules")
        area = self.vault / "projects/demo/CLAUDE.md"
        area.parent.mkdir(parents=True)
        area.write_text("project state")
        self.assertIn("already has CLAUDE.md", self.seed(success=False))
        self.assertIn("2 -> 3", self.seed("--upgrade"))
        self.assertIn("3 -> 3", self.seed("--upgrade"))
        self.assertEqual(old.read_text(), "Schema version: 2\ncustom rules")
        self.assertEqual(area.read_text(), "project state")
        self.assertFalse(area.with_name("AGENTS.md").exists())
        lint = runpy.run_path(str(REPO / "skills/vault-lint/scripts/lint.py"))["lint"]
        _, issues, count = lint(self.vault)
        self.assertEqual((issues, count), ({}, 0))

    def test_unrelated_instructions(self):
        path = self.vault / "AGENTS.md"
        path.write_text("development rules")
        (self.vault / "CLAUDE.md").write_text("Schema version: 3")
        self.assertIn("Refusing to overwrite", self.seed("--upgrade", success=False))
        self.assertEqual(path.read_text(), "development rules")


if __name__ == "__main__":
    unittest.main()
