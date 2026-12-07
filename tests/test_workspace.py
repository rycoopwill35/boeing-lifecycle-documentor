"""Check the setup command's file preservation and workspace boundaries."""

from contextlib import redirect_stderr
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import yaml

from boeing_lifecycle_documentor import __version__
from boeing_lifecycle_documentor.cli import main
from boeing_lifecycle_documentor.workspace import setup_repository


class WorkspaceSetupTests(unittest.TestCase):
    def test_installs_bundled_resources_and_unscanned_manifest(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            report = setup_repository(root)

            config = yaml.safe_load((root / "spec-config.yaml").read_text())
            self.assertEqual(config["toolkit_version"], __version__)
            self.assertEqual(config["output"]["directory"], "Test_Specifications")
            manifest = json.loads((root / "spec-coverage.json").read_text())
            self.assertEqual(manifest["status"], "not_scanned")
            self.assertEqual(manifest["files"], [])
            self.assertIn(root.name, (root / ".kiro/steering/bld-repository.md").read_text())
            self.assertEqual(
                {path.name for path in (root / ".kiro/bld").iterdir()},
                {"hlr.req.md", "llr.req.md", "tc.md"},
            )
            self.assertFalse((root / "Test_Specifications").exists())
            self.assertEqual(len(report.created), 7)

    def test_rerun_preserves_user_edits_and_existing_instructions(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            existing = root / ".kiro/steering/team.md"
            existing.parent.mkdir(parents=True)
            existing.write_text("Team instructions\n")
            setup_repository(root)
            config = root / "spec-config.yaml"
            config.write_text("User-edited configuration\n")
            manifest = root / "spec-coverage.json"
            manifest.write_text('{"status": "scanned", "files": ["main.c"]}\n')

            report = setup_repository(root)

            self.assertFalse(report.created)
            self.assertEqual(len(report.preserved), 7)
            self.assertEqual(config.read_text(), "User-edited configuration\n")
            self.assertEqual(existing.read_text(), "Team instructions\n")
            self.assertEqual(json.loads(manifest.read_text())["status"], "scanned")

    def test_dry_run_writes_nothing(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            report = setup_repository(root, dry_run=True)
            self.assertEqual(len(report.created), 7)
            self.assertEqual(list(root.iterdir()), [])

    def test_setup_leaves_existing_specifications_untouched(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            output = root / "Test_Specifications"
            output.mkdir()
            draft = output / "existing.md"
            draft.write_text("Existing reviewed draft\n")

            setup_repository(root)

            self.assertEqual(list(output.iterdir()), [draft])
            self.assertEqual(draft.read_text(), "Existing reviewed draft\n")

    def test_rejects_missing_target_without_creating_it(self):
        with TemporaryDirectory() as temporary:
            missing = Path(temporary) / "missing"
            with self.assertRaises(FileNotFoundError):
                setup_repository(missing)
            self.assertFalse(missing.exists())

    def test_conflicting_parent_fails_before_writing_files(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / ".kiro").write_text("Existing file\n")
            with self.assertRaises(ValueError):
                setup_repository(root)
            self.assertFalse((root / "spec-config.yaml").exists())

    def test_rejects_linked_steering_directory_without_writing_outside_target(self):
        with TemporaryDirectory() as temporary, TemporaryDirectory() as outside:
            root = Path(temporary)
            (root / ".kiro").symlink_to(outside, target_is_directory=True)
            with self.assertRaises(ValueError):
                setup_repository(root)
            self.assertEqual(list(Path(outside).iterdir()), [])
            self.assertFalse((root / "spec-config.yaml").exists())

    def test_unimplemented_generation_exits_without_writing(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            error = StringIO()
            with redirect_stderr(error):
                status = main(["generate", str(root)])
            self.assertEqual(status, 2)
            self.assertIn("not implemented", error.getvalue())
            self.assertEqual(list(root.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
