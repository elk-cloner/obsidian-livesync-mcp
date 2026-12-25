"""Verify release artifacts after build.py package. Requires PyYAML."""
import json
import unittest
from zipfile import ZipFile

import yaml

import build


class ReleaseTests(unittest.TestCase):
    def test_marketplace(self):
        catalog = json.loads((build.REPO / ".claude-plugin/marketplace.json").read_text())
        plugin, = [p for p in catalog["plugins"] if p["name"] == "vault"]
        self.assertEqual(build.REPO / plugin["source"], build.SKILLS)
        codex = json.loads(build.CODEX_JSON.read_text())
        self.assertEqual(codex.pop("skills"), "./.")
        interface = codex.pop("interface")
        for field in ("displayName", "shortDescription", "longDescription",
                      "developerName", "category"):
            self.assertIsInstance(interface[field], str)
            self.assertTrue(interface[field].strip(), field)
        self.assertEqual(interface["capabilities"], ["Read", "Write"])
        self.assertEqual(codex, build.manifest())

    def check_archive(self, filename, expected):
        with ZipFile(build.DIST / filename) as archive:
            self.assertCountEqual(archive.namelist(), expected.keys())
            for path, data in expected.items():
                self.assertEqual(archive.read(path), data, path)

    def test_release(self):
        bundle = {}
        skills = build.skill_dirs()
        self.assertEqual(len(skills), 13)
        for skill in skills:
            text = (skill / "SKILL.md").read_text(encoding="utf-8")
            metadata = yaml.safe_load(text.split("---", 2)[1])
            self.assertEqual(metadata["name"], skill.name)
            self.assertIsInstance(metadata["description"], str)
            files = {f"{skill.name}/SKILL.md": text.encode(),
                     f"{skill.name}/references/access.md": (build.SHARED / "access.md").read_bytes()}
            if skill.name == "vault-lint":
                files["vault-lint/scripts/lint.py"] = (skill / "scripts/lint.py").read_bytes()
            self.check_archive(skill.name + ".zip", files)
            bundle.update({"skills/" + path: data for path, data in files.items()})

        for client, path in [("openai", "plugin.json"), ("claude", ".claude-plugin/plugin.json")]:
            filename = f"obsidian-{client}.zip"
            expected = bundle.copy()
            with ZipFile(build.DIST / filename) as archive:
                manifest = archive.read(path)
                if client == "openai":
                    overlay = ".codex-plugin/plugin.json"
                    expected[overlay] = archive.read(overlay)
                    codex = json.loads(build.CODEX_JSON.read_text())
                    self.assertEqual(json.loads(expected[overlay]),
                                     {**codex, "skills": "./skills/"})
            self.assertEqual(json.loads(manifest), build.manifest())
            self.check_archive(filename, {path: manifest, **expected})


if __name__ == "__main__":
    unittest.main()
