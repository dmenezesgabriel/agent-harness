"""Unified CLI (`ekit` / `engineering-kit`) for doc-framework and code-smell tooling."""
from __future__ import annotations

import sys
from collections.abc import Sequence

from engineering_kit import __version__
from engineering_kit._loader import list_skills, load_script_main, skills_root

_COMMANDS: dict[str, tuple[str, str, tuple[str, ...]]] = {
    "init": ("init-doc-framework", "init_doc_framework", ()),
    "orient": ("slice-session", "slice_orient", ()),
    "adr-index": ("slice-session", "slice_orient", ("--adr-index",)),
    "drift": ("find-doc-drift", "find_doc_drift", ()),
}

_CHECKS: dict[str, tuple[str, str]] = {
    "feature-envy": ("find-feature-envy", "find_feature_envy"),
    "nested-branches": ("find-nested-branches", "find_nested_branches"),
    "pass-through": ("find-pass-through-functions", "find_pass_through"),
    "swallowed-errors": ("find-swallowed-errors", "find_swallowed_errors"),
    "tautological-assertions": ("find-tautological-assertions", "find_tautological_assertions"),
    "train-wrecks": ("find-train-wrecks", "find_train_wrecks"),
}

_USAGE = """usage: ekit <command> [args...]

Doc-framework commands:
  init        Bootstrap MADR + arc42 + vertical-slice backlog and gaps (Jinja2)
  orient      Clean-session JSON orientation (layout, git state, next slice, PRD tasks)
  adr-index   Compact 1-line-per-ADR catalog (shortcut for `orient --adr-index`)
  drift       Audit MADR, arc42, backlog, slice PRDs, links, and code comments

Code-smell checks:
  check <name> [paths...]   Run a deterministic smell scanner (`ekit check --list` to list)

Utilities:
  skills [list|path]        List bundled skills or print the skills directory path
  version                   Print package version

Run `ekit <command> --help` for command-specific options.
"""


def _run_check(rest: list[str]) -> int:
    if not rest or rest[0] in {"-h", "--help", "--list"}:
        listing = "\n".join(f"  {name}" for name in sorted(_CHECKS))
        print(f"usage: ekit check <name> [args...]\n\nAvailable checks:\n{listing}")
        return 0
    target = _CHECKS.get(rest[0])
    if target is None:
        valid = ", ".join(sorted(_CHECKS))
        print(f"error: unknown check {rest[0]!r}; expected one of: {valid}", file=sys.stderr)
        return 2
    entry = load_script_main(target[0], target[1])
    return entry(rest[1:])


def _run_skills(rest: list[str]) -> int:
    sub = rest[0] if rest else "list"
    if sub == "list":
        print("\n".join(list_skills()))
        return 0
    if sub == "path":
        print(skills_root())
        return 0
    print(f"error: unknown skills action {sub!r}; expected 'list' or 'path'", file=sys.stderr)
    return 2


def main(argv: Sequence[str] | None = None) -> int:
    """Dispatch `ekit` subcommands and return the underlying tool exit code."""
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in {"-h", "--help", "help"}:
        print(_USAGE, end="")
        return 0
    cmd, rest = args[0], args[1:]
    if cmd in {"version", "--version", "-V"}:
        print(f"engineering-kit {__version__}")
        return 0
    if cmd == "check":
        return _run_check(rest)
    if cmd == "skills":
        return _run_skills(rest)
    target = _COMMANDS.get(cmd)
    if target is None:
        print(f"error: unknown command {cmd!r}\n\n{_USAGE}", file=sys.stderr, end="")
        return 2
    entry = load_script_main(target[0], target[1])
    return entry([*target[2], *rest])


if __name__ == "__main__":
    sys.exit(main())
