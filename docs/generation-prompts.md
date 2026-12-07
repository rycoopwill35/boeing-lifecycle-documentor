# Kiro prompt

Run `bld setup <repo>` and open that repository in Kiro. Paste this once:

```text
Use .kiro/steering/bld-core.md, .kiro/steering/bld-repository.md, and
.kiro/bld-specification.md to document <file, folder, or symbol>.
Save only the new draft to <path under Test_Specifications/>.
```

Check the draft with `bld check <repo> --spec <draft path relative to repo>`.
If the check finds issues, give its output to Kiro and ask it to save a
revision separately. Review behavior and expected results against the source.
