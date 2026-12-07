# Boeing Lifecycle Documentor

An installable Python toolkit for setting up source-derived requirements and
test specifications in a repository. Shared instructions and templates are
bundled in the package.

Requires Python 3.11 or later.

## Run from this repo

### If uv not installed on windows
```sh
winget install --id=astral-sh.uv -e
``

From the repository root:

```sh
uv sync
uv run bld --help
uv run bld setup --dry-run
uv run bld setup
```

`--dry-run` previews changes. `setup` adds the files to the current repository.
To set up another repo, use `uv run bld setup /path/to/repository`.

## Install from PyPI

Once published to PyPI, install into your Python environment and run these
commands from the target repository's root:

```sh
python -m pip install boeing-lifecycle-documentor
bld setup --dry-run
bld setup
```

To set up another existing repository, use `bld setup /path/to/repository`.

## Repository files

Setup adds:

```text
.kiro/steering/bld-core.md        # Shared instructions
.kiro/steering/bld-repository.md  # Local guidance
spec-config.yaml                 # Repository settings
spec-coverage.json               # Coverage tracking
```

Existing files are preserved. Review the settings and local guidance after
setup. Templates and examples stay in the installed package; future generated
specifications use the repository's configured output location.

## Drafting a specification

For a guided run, give your model the installed shared and repository steering,
the pinned source subset, and the
[specification template](src/boeing_lifecycle_documentor/resources/templates/specification.md).
The [Xen Arm64 pilot](src/boeing_lifecycle_documentor/resources/examples/xen/arm64/ticks-to-ns.md)
shows the HLR, LLR, test cases, and source coverage for one function. Review the
draft against the pinned source before delivery and preserve the original model
output alongside any human-edited version.

For repositories set up earlier, review the changes to
[shared steering](src/boeing_lifecycle_documentor/resources/rules/core.md) and
merge the updated rules into the existing `.kiro/steering/bld-core.md`.

## Status

Repository setup is implemented. Kiro integration and the `scan`, `generate`,
`check`, and `run` commands are planned.
