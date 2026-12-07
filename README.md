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
.kiro/bld-specification.md      # Output template
spec-config.yaml                 # Repository settings
spec-coverage.json               # Coverage tracking
```

Existing files are preserved. Review the settings and local guidance after
setup. Generated specifications use the configured output directory.

## Drafting a specification

Open the target repository in Kiro and paste the
[generation prompt](docs/generation-prompts.md). Check its output from this
repository with:

```sh
uv run bld check /path/to/repository --spec Test_Specifications/draft.md
```

The check verifies requirement and test links. Review the behavior and expected
results against the source before delivery.

For repositories set up earlier, review the changes to
[shared steering](src/boeing_lifecycle_documentor/resources/rules/core.md) and
merge the updated rules into the existing `.kiro/steering/bld-core.md`.

## Status

Repository setup and traceability checking are implemented. Generation runs
through a Kiro chat. The `scan`, `generate`, and `run` commands are planned.
