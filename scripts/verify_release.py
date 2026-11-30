"""Verify that a GitHub release tag matches both msearchy version declarations.

Used by the publishing workflow with Python 3.12. This does not contact GitHub,
PyPI, or any provider, and does not run the project's tests.
"""

from __future__ import annotations

import ast
import os
from pathlib import Path
import sys
import tomllib

ROOT = Path(__file__).resolve().parent.parent


def declared_runtime_version(path: Path) -> str:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    versions = []
    for node in tree.body:
        if isinstance(node, ast.Assign):
            if any(isinstance(target, ast.Name) and target.id == "__version__" for target in node.targets):
                value = ast.literal_eval(node.value)
                if isinstance(value, str):
                    versions.append(value)
    if len(versions) != 1:
        raise ValueError(f"Expected one string __version__ declaration in {path}")
    return versions[0]


def main() -> int:
    with (ROOT / "pyproject.toml").open("rb") as file:
        project = tomllib.load(file)["project"]
    version = project["version"]
    runtime_version = declared_runtime_version(ROOT / "searchy" / "__init__.py")
    if project["name"] != "msearchy":
        raise ValueError("Project name must be msearchy")
    if version != runtime_version:
        raise ValueError(f"Version mismatch: pyproject.toml={version}, searchy/__init__.py={runtime_version}")
    tag = os.environ.get("GITHUB_REF_NAME", "")
    if os.environ.get("GITHUB_REF_TYPE") != "tag" or tag != f"v{version}":
        raise ValueError(f"Expected GitHub tag v{version}; got {tag or '(missing)'}")
    print(f"Release tag {tag} matches msearchy {version}.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyError, OSError, SyntaxError, TypeError, ValueError) as error:
        print(f"Release configuration error: {error}", file=sys.stderr)
        raise SystemExit(1)
