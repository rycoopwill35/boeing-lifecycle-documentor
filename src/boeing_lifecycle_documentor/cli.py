"""Command-line entry point for the toolkit."""

import argparse
from pathlib import Path
import sys

from . import __version__
from .workspace import setup_repository


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bld",
        description="Prepare repositories for source-derived lifecycle specifications.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    commands = parser.add_subparsers(dest="command", required=True)

    setup = commands.add_parser("setup", help="Install starter files into a repository.")
    setup.add_argument("repository", nargs="?", type=Path, default=Path.cwd())
    setup.add_argument("--dry-run", action="store_true", help="Preview without writing files.")

    for name, description in (
        ("scan", "Inventory source coverage"),
        ("generate", "Generate specification drafts through Kiro"),
        ("check", "Validate generated specifications"),
        ("run", "Run the complete workflow"),
    ):
        command = commands.add_parser(name, help=f"Planned: {description.lower()}.")
        command.add_argument("repository", nargs="?", type=Path, default=Path.cwd())
        command.add_argument("--scope", help="Planned source scope relative to the repository.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command != "setup":
        print(
            f"bld {args.command}: not implemented in this starter. "
            "Use 'bld setup' to prepare a repository; Kiro is not invoked.",
            file=sys.stderr,
        )
        return 2

    try:
        report = setup_repository(args.repository, dry_run=args.dry_run)
    except (OSError, ValueError) as error:
        print(f"bld setup: {error}", file=sys.stderr)
        return 1

    print(f"Repository: {report.repository}")
    for path in report.created:
        print(f"{'Would create' if report.dry_run else 'Created'}: {path}")
    for path in report.preserved:
        print(f"Preserved: {path}")
    if report.dry_run:
        print("Dry run complete; no files changed.")
    else:
        print("Setup complete. Review spec-config.yaml and the repository guidance.")
        print("Setup does not scan coverage. Generation and Kiro integration are pending.")
    return 0
