---
inclusion: always
---

# Lifecycle specification rules

Produce source-derived high-level requirements (HLRs), low-level requirements
(LLRs), and proposed test cases for the agreed source subset. Treat the results
as drafts for human review.

## Requirements and source traceability

- Record the revision already checked out (including any local changes), the source
  ranges in scope, relevant callers and dependencies, and build conditions.
  List unsupported behavior and unresolved evidence as gaps.
- Derive LLRs from the implementation, then group them into HLRs that state
  observable software capabilities. Keep system requirements outside scope.
- Name the software component in an HLR. Include a function name only when
  the interface itself is required. Put steps, mechanisms and parameter
  handling in LLRs.
- State each HLR in terms of inputs, conditions, and outcomes an observer
  can verify at the software interface. Internal arithmetic precision,
  helper calls, register accesses, and storage types belong in LLRs when
  they are part of the agreed source scope. Express required output
  accuracy or rounding in the HLR using the units visible at the interface.
- Name the function or other implementation element in an LLR. State the
  conditions that trigger the behavior. Name a helper or macro when the
  mechanism matters. Use "in the order listed" when sequence is required
  and start each step with an action verb. Assert only ordering guaranteed
  by the implementation and its language. C argument position alone gives
  no evaluation order.
- Give each requirement one measurable obligation using "shall" and a stable,
  unique ID. Keep explanations in notes and preserve IDs across revisions.
- Link each LLR to one HLR. Flag any parentless requirement as derived and
  provide its justification for review. Record missing system-requirement
  inputs for HLRs instead of inventing parent IDs.
- Cite repository-relative paths, exact symbols and verified line ranges.
  Map every in-scope code line to a requirement and list any unmapped lines
  as gaps. Distinguish implementation in scope from supporting evidence.
  List only explicitly scoped code in the source coverage table. Describe
  dependencies' behavior, caller preconditions, and external initialization
  as context or test assumptions.

## Test cases and review

- Link each test case to exactly one HLR or LLR. Give every requirement at
  least one directly linked test case. Check HLRs and LLRs separately.
  A test linked to an LLR does not count as a test linked to its parent HLR.
- Give each case a stable ID, purpose, test method, assumptions, constraints,
  preconditions, procedure and measurable pass/fail criteria. Define the
  expected outcome from the requirement. Use separate input and output
  partition tables and concrete sub-cases. Include boundary and robustness
  cases when the requirement defines the expected behavior.
- Recompute numerical expected results from each row's stated values and
  units. Use arithmetic wide enough for intermediate results and apply the
  requirement's rounding only where specified.
- Mark unexecuted tests "Proposed — not run". Claim execution only with
  recorded commands, configuration, environment, results and evidence.
- Keep the original model output. If a human edits it for correctness, save
  the edited copy separately and label the original and reviewed versions.
- Keep the Git checkout and index as found. Keep source, build, and configuration
  files unchanged during generation unless
  the user separately requests those changes. Write only to the configured
  specification output location.

Read the three templates under `.kiro/bld/` before generating. For each
feature, save three sibling files with the same basename and the suffixes
`.hlr.req.md`, `.llr.req.md`, and `.tc.md`. Use the exact heading and field
formats from the templates, and replace example IDs and relative links.
Before saving, verify both directions of the trace links, including a direct
test for each HLR. Report incomplete analysis and missing test prerequisites.
