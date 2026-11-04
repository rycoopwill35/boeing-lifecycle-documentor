# Unikraft reference profile

The `steering/` folder preserves the Xen-specific instructions previously
stored in Unikraft's `.kiro/steering/` directory. Shared, repository-independent
rules live separately in `resources/rules/`.

These instructions describe the original Unikraft workspace at commit
`12a4795f4276ddf997ffbda3f5d434b27ad33de2`. Paths beginning with `plat/`,
`.kiro/`, or `Test_Specifications/` refer to that target workspace, not to this
toolkit repository. The corresponding examples now live under
`resources/examples/unikraft/`.

This reference profile is bundled with the package but is not automatically
installed by `bld setup`. Profile selection and generation integration remain
to be implemented. Review all source-specific claims before reuse.

Known gaps retained from the original material:

- `xen-arm.md` is an unfinished placeholder with x86 headings and match paths.
- `xen-arch.md` references a `xen-pal.md` guide that was not present.
- The setup guide references a proposed `setup.md` output that was not present.

These files are historical domain guidance and do not establish complete Xen
coverage or validated behavior.
