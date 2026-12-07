# Kiro prompt

Run `bld setup <repo>` and open that repository in Kiro. Paste this once:

```text
Use .kiro/steering/bld-core.md, .kiro/steering/bld-repository.md, and
.kiro/bld-specification.md to document <file, folder, or symbol>.
Save only the new draft to <path under Test_Specifications/>.
```

## Paste-ready Xen example

```text
Use the BLD steering and .kiro/bld-specification.md to document ticks_to_ns
in xen/include/xen/time.h for Arm64. Draft HLRs, LLRs, and test cases with
one requirement link per test, concrete inputs, and pass/fail criteria.
Save only the new draft to Test_Specifications/xen/arm64/ticks-to-ns-demo.md.
```

Test format references: [Xen Arm64 time example](https://gitlab.com/xen-project/fusa/test_specifications/-/blob/master/domain_creation_and_runtime/domain_fully_emulated_resources/arm64/time/time.tc.md?ref_type=heads) and [Xen FuSa Test Specifications](https://gitlab.com/xen-project/fusa/test_specifications).

Optionally check links with `bld check <repo> --spec <draft path relative to repo>`.
If the check finds issues, give its output to Kiro and ask it to save a
revision separately. Review behavior and expected results against the source.
