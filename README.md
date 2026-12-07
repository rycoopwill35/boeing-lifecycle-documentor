# Boeing Lifecycle Documentor

Set up a source repository so Kiro can draft requirements and test
specifications from its code.

## Quick start with Xen

Requires Python 3.11 or later and `uv`.

1. From the **BoeingLifecycleDocumentor** checkout, run this command. Replace
   `~/Downloads/xen-demo` with the path to your Xen clone.

   ```sh
   uv run bld setup ~/Downloads/xen-demo
   ```

2. Open the **Xen clone** in Kiro and paste the
   [Xen example prompt](docs/generation-prompts.md#paste-ready-xen-example).

3. Open `Test_Specifications/xen/arm64/ticks-to-ns-demo.tc.md` in the Xen
   clone. Follow a requirement link to open the matching HLR or LLR.

## Repository files

Setup adds:

```text
.kiro/steering/bld-core.md        # Shared instructions
.kiro/steering/bld-repository.md  # Local guidance
.kiro/bld/                      # HLR, LLR, and test-case templates
spec-config.yaml                 # Repository settings
spec-coverage.json               # Coverage tracking
```

Existing files are preserved. Review the settings and local guidance after
setup. Generated specifications use the configured output directory.

## Optional traceability check

Kiro writes three sibling files per feature with the suffixes `.hlr.req.md`,
`.llr.req.md`, and `.tc.md`. To check all three from the Documentor checkout,
pass the test-case file:

```sh
uv run bld check /path/to/repository --spec Test_Specifications/feature.tc.md
```

The check verifies cross-file trace links and required test sections.
Review the behavior and expected results against the source before delivery.

For repositories set up earlier, rerun setup to add the new templates. Review
the changes to [shared steering](src/boeing_lifecycle_documentor/resources/rules/core.md) and
merge the updated rules into the existing `.kiro/steering/bld-core.md`.

## Status

Repository setup and traceability checking are implemented. Generation runs
through a Kiro chat. The `scan`, `generate`, and `run` commands are planned.
