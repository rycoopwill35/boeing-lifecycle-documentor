"""Command-line entry point for the toolkit."""

import argparse
from pathlib import Path
import sys

from . import __version__
from .specification import check_specification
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

    check = commands.add_parser("check", help="Check a BLD test specification and its requirement links.")
    check.add_argument("repository", nargs="?", type=Path, default=Path.cwd())
    check.add_argument(
        "--spec", required=True, type=Path,
        help="Test spec (.tc.md) or combined draft path relative to the repository.",
    )

    for name, description in (
        ("scan", "Inventory source coverage"),
        ("generate", "Generate specification drafts through Kiro"),
        ("run", "Run the complete workflow"),
    ):
        command = commands.add_parser(name, help=f"Planned: {description.lower()}.")
        command.add_argument("repository", nargs="?", type=Path, default=Path.cwd())
        command.add_argument("--scope", help="Planned source scope relative to the repository.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "check":
        try:
            issues = check_specification(args.repository, args.spec)
        except (OSError, ValueError) as error:
            print(f"bld check: {error}", file=sys.stderr)
            return 1
        if issues:
            for issue in issues:
                print(issue, file=sys.stderr)
            return 1
        print(f"{args.spec}: specification checks passed.")
        return 0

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
        print("Open the target repository in Kiro to draft a specification, then run bld check.")
    return 0
