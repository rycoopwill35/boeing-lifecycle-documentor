# Kiro prompt

Run `bld setup <repo>` and open that repository in Kiro. Paste this once:

```text
Use the BLD steering and the three templates in .kiro/bld/ to document
<file, folder, or symbol>. Save only the three linked files with basename
<path under Test_Specifications/> and suffixes .hlr.req.md, .llr.req.md, and .tc.md.
```

## Paste-ready Xen example

```text
Use the BLD steering and the three templates in .kiro/bld/ to document
ticks_to_ns in xen/include/xen/time.h for Arm64. Save only the three linked
files with basename Test_Specifications/xen/arm64/ticks-to-ns-demo and
suffixes .hlr.req.md, .llr.req.md, and .tc.md.
```

Use a fresh basename if those files already exist.

Test format references: [Xen Arm64 time example](https://gitlab.com/xen-project/fusa/test_specifications/-/blob/master/domain_creation_and_runtime/domain_fully_emulated_resources/arm64/time/time.tc.md?ref_type=heads) and [Xen FuSa Test Specifications](https://gitlab.com/xen-project/fusa/test_specifications).

Optional check: `bld check <repo> --spec <path to the .tc.md file>`.
Review behavior and expected results against the source.
