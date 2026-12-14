"""Resolve and load bundled or workspace skill scripts from a single source of truth."""
from __future__ import annotations

import importlib.util
import sys
from collections.abc import Callable
from pathlib import Path
from typing import cast

ScriptMain = Callable[[list[str]], int]


def skills_root() -> Path:
    """Locate the skills directory (bundled inside an installed wheel, or workspace root)."""
    pkg_dir = Path(__file__).resolve().parent
    bundled = pkg_dir / "_bundled" / "skills"
    if bundled.is_dir():
        return bundled
    workspace = pkg_dir.parents[1] / "skills"
    if workspace.is_dir():
        return workspace
    raise FileNotFoundError(f"skills directory not found under {bundled} or {workspace}")


def list_skills() -> list[str]:
    """Return sorted names of every valid skill directory carrying a SKILL.md."""
    root = skills_root()
    return sorted(entry.name for entry in root.iterdir() if entry.is_dir() and (entry / "SKILL.md").is_file())


def load_script_main(skill: str, script: str) -> ScriptMain:
    """Import a skill script by file path and return its `main(argv)` entry point."""
    script_path = skills_root() / skill / "scripts" / f"{script}.py"
    if not script_path.is_file():
        raise FileNotFoundError(f"skill script not found: {script_path}")

    mod_name = f"engineering_kit._scripts.{script}"
    existing = sys.modules.get(mod_name)
    if existing is not None:
        return cast(ScriptMain, existing.main)

    spec = importlib.util.spec_from_file_location(mod_name, script_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"unable to load spec for {script_path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = module
    spec.loader.exec_module(module)
    return cast(ScriptMain, module.main)
