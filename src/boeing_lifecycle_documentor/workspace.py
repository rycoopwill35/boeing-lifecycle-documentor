"""Install the versioned starter files without replacing repository content."""

from dataclasses import dataclass
from importlib.resources import files
import json
from pathlib import Path

import yaml

from . import __version__


@dataclass(frozen=True)
class SetupReport:
    repository: Path
    created: tuple[Path, ...]
    preserved: tuple[Path, ...]
    dry_run: bool


def _resource(*parts: str) -> str:
    return files("boeing_lifecycle_documentor").joinpath("resources", *parts).read_text(
        encoding="utf-8"
    )


def _starter_files(repository: Path) -> dict[Path, str]:
    config = yaml.safe_load(_resource("templates", "spec-config.yaml"))
    config["toolkit_version"] = __version__
    guidance = _resource("templates", "repository-guidance.md").replace(
        "{{ repository_name }}", repository.name
    )
    coverage = {
        "schema_version": 1,
        "toolkit_version": __version__,
        "status": "not_scanned",
        "files": [],
    }
    return {
        Path("spec-config.yaml"): yaml.safe_dump(config, sort_keys=False),
        Path(".kiro/steering/bld-core.md"): _resource("rules", "core.md"),
        Path(".kiro/steering/bld-repository.md"): guidance,
        Path("spec-coverage.json"): json.dumps(coverage, indent=2) + "\n",
        **{
            Path(".kiro/bld") / filename: _resource("templates", filename)
            for filename in ("hlr.req.md", "llr.req.md", "tc.md")
        },
    }


def setup_repository(repository: Path, *, dry_run: bool = False) -> SetupReport:
    """Create missing starter files in an existing directory.

    Existing regular files are preserved. Conflicting directories and paths
    through symbolic links are rejected before writing the scaffold.
    """
    root = repository.expanduser().resolve(strict=True)
    if not root.is_dir():
        raise ValueError(f"Target must be an existing directory: {root}")

    starter_files = _starter_files(root)
    for relative in starter_files:
        target = root / relative
        for path in (target, *target.parents):
            if path == root:
                break
            if path.is_symlink():
                raise ValueError(f"Starter path uses a symbolic link: {path}")
            if path == target and path.exists() and not path.is_file():
                raise ValueError(f"Expected a file at: {path}")
            if path != target and path.exists() and not path.is_dir():
                raise ValueError(f"Expected a directory at: {path}")

    created: list[Path] = []
    preserved: list[Path] = []
    for relative, content in starter_files.items():
        target = root / relative
        if target.exists():
            preserved.append(relative)
        elif dry_run:
            created.append(relative)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            try:
                with target.open("x", encoding="utf-8") as handle:
                    handle.write(content)
            except FileExistsError:
                preserved.append(relative)
            else:
                created.append(relative)

    return SetupReport(root, tuple(created), tuple(preserved), dry_run)
