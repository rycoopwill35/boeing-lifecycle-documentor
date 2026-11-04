# Boeing Lifecycle Documentor

A starter toolkit for reusable, source-derived requirements and test
specifications across repositories. The command-line tool is `bld`; the Python
package is `boeing-lifecycle-documentor`.

The current implementation sets up a repository's configuration and guidance.
It does not analyze source code, generate specifications, launch Kiro, or invoke
AI. Generated specifications remain a planned capability.

## Install

Requires Python 3.11 or later. PyYAML 6.0 or later is installed as a runtime
dependency.

From this project's root, install with either:

```sh
uv tool install .
```

or:

```sh
python -m pip install .
```

Inspect the available commands and version:

```sh
bld --help
bld --version
```

The same CLI is available through `python -m boeing_lifecycle_documentor` when
the package is installed into that Python environment. `uv tool install` creates
an isolated environment and exposes the `bld` command instead.

## Set up a repository

Preview the setup, then create the starter files:

```sh
bld setup /absolute/path/to/repo --dry-run
bld setup /absolute/path/to/repo
```

The target directory must already exist. Omitting the path uses the current
directory. A dry run reports the proposed changes without writing files.
Rerunning setup preserves existing files.

Setup creates:

| File | Purpose |
| --- | --- |
| `spec-config.yaml` | Repository-specific configuration. |
| `.kiro/steering/bld-core.md` | Shared evidence, traceability, and drafting rules. |
| `.kiro/steering/bld-repository.md` | Local repository guidance to review and customize. |
| `Test_Specifications/.gitkeep` | Placeholder for future specification documents. |
| `spec-coverage.json` | Coverage record initialized as **unscanned**. |

Shared rules and templates are bundled centrally in
`src/boeing_lifecycle_documentor`. Setup places the starter guidance into the
target repository so local details can be maintained there.

## Current limits and planned workflow

`scan`, `generate`, `check`, and `run` are reserved commands. Each currently
exits with a nonzero status and an explicit not-implemented message. There is
no Kiro integration yet, and installing steering files does not start a task.

The intended workflow is setup → inventory sources → generate draft
requirements and proposed tests → validate and review. The model interface,
generation behavior, and validation scope still need to be specified.
Requirements and proposed tests must not be presented as executed tests or
approved safety artifacts.

## Development

Create the project environment, then run the tests with the Python standard
library; no external test framework is required:

```sh
uv sync
uv run python -m unittest discover -s tests
```

Build the distribution:

```sh
uv build
```
