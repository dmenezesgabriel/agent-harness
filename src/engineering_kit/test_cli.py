import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from engineering_kit import __version__
from engineering_kit._loader import list_skills, load_script_main, skills_root
from engineering_kit.cli import main


def _run(argv: list[str]) -> tuple[int, str, str]:
    out = io.StringIO()
    err = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = main(argv)
    return rc, out.getvalue(), err.getvalue()


class WhenInvokingEkitCli(unittest.TestCase):
    def test_help_version_and_unknown_command(self) -> None:
        rc_help, out_help, _ = _run(["--help"])
        self.assertEqual(rc_help, 0)
        self.assertIn("ekit <command>", out_help)

        rc_ver, out_ver, _ = _run(["--version"])
        self.assertEqual(rc_ver, 0)
        self.assertEqual(out_ver.strip(), f"engineering-kit {__version__}")

        rc_bad, _, err_bad = _run(["nonexistent"])
        self.assertEqual(rc_bad, 2)
        self.assertIn("unknown command", err_bad)

    def test_skills_list_and_path(self) -> None:
        rc_list, out_list, _ = _run(["skills", "list"])
        self.assertEqual(rc_list, 0)
        names = out_list.strip().splitlines()
        self.assertIn("engineering-mode", names)
        self.assertIn("find-doc-drift", names)
        self.assertIn("init-doc-framework", names)
        self.assertIn("slice-session", names)
        self.assertEqual(names, list_skills())

        rc_path, out_path, _ = _run(["skills", "path"])
        self.assertEqual(rc_path, 0)
        self.assertEqual(Path(out_path.strip()), skills_root())

        rc_bad, _, err_bad = _run(["skills", "bogus"])
        self.assertEqual(rc_bad, 2)
        self.assertIn("unknown skills action", err_bad)

    def test_init_orient_adr_index_and_drift_end_to_end(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            rc_init, out_init, err_init = _run(["init", tmp, "--project", "EkitDemo", "--date", "2026-12-14"])
            self.assertEqual(rc_init, 0, err_init)
            report = json.loads(out_init)
            self.assertEqual(report["layout"], "maintainer")
            self.assertEqual(len(report["created"]), 6)

            rc_orient, out_orient, err_orient = _run(["orient", tmp])
            self.assertEqual(rc_orient, 0, err_orient)
            orient = json.loads(out_orient)
            self.assertEqual(orient["next_item"]["id"], "SL-001")

            rc_adr, out_adr, err_adr = _run(["adr-index", tmp, "--format", "markdown"])
            self.assertEqual(rc_adr, 0, err_adr)
            self.assertIn("ADR-0001", out_adr)

            rc_drift, out_drift, err_drift = _run(["drift", tmp, "--min-severity", "warning"])
            self.assertEqual(rc_drift, 0, err_drift)
            self.assertEqual(out_drift.strip(), "")

    def test_check_list_unknown_and_every_smell_scanner(self) -> None:
        rc_list, out_list, _ = _run(["check", "--list"])
        self.assertEqual(rc_list, 0)
        self.assertIn("nested-branches", out_list)
        self.assertIn("train-wrecks", out_list)

        rc_bad, _, err_bad = _run(["check", "no-such-check"])
        self.assertEqual(rc_bad, 2)
        self.assertIn("unknown check", err_bad)

        with tempfile.TemporaryDirectory() as tmp:
            sample = Path(tmp) / "sample.py"
            sample.write_text("def clean(x: int) -> int:\n    return x + 1\n", encoding="utf-8")
            for check_name in (
                "feature-envy",
                "nested-branches",
                "pass-through",
                "swallowed-errors",
                "tautological-assertions",
                "train-wrecks",
            ):
                with self.subTest(check=check_name):
                    rc, out, err = _run(["check", check_name, str(sample)])
                    self.assertEqual(rc, 0, err)
                    self.assertEqual(out.strip(), "")

    def test_loader_rejects_missing_script(self) -> None:
        with self.assertRaises(FileNotFoundError):
            load_script_main("find-doc-drift", "does_not_exist")


if __name__ == "__main__":
    unittest.main()
