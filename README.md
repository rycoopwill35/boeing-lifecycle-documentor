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

## Status

Repository setup is implemented. Kiro integration and the `scan`, `generate`,
`check`, and `run` commands are planned.
