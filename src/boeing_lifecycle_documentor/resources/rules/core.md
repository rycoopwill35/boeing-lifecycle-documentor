---
inclusion: always
---

# Lifecycle specification rules

Produce source-derived high-level requirements (HLRs), low-level requirements
(LLRs), and proposed test cases for the agreed source subset. Treat the results
as drafts for human review.

## Requirements and source traceability

- Record the inspected revision (including any local changes), the source
  ranges in scope, relevant callers and dependencies, and build conditions.
  List unsupported behavior and unresolved evidence as gaps.
- Derive LLRs from the implementation, then group them into HLRs that state
  observable software capabilities. Keep system requirements outside scope.
- Name the software component in an HLR. Include a function name only when
  the interface itself is required. Put steps, mechanisms and parameter
  handling in LLRs.
- Name the function or other implementation element in an LLR. State the
  conditions that trigger the behavior. Name a helper or macro when the
  mechanism matters. Use "in the order listed" when sequence is required
  and start each step with an action verb.
- Give each requirement one measurable obligation using "shall" and a stable,
  unique ID. Keep explanations in notes and preserve IDs across revisions.
- Link each LLR to one HLR. Flag any parentless requirement as derived and
  provide its justification for review. Record missing system-requirement
  inputs for HLRs instead of inventing parent IDs.
- Cite repository-relative paths, exact symbols and verified line ranges.
  Map every in-scope code line to a requirement and list any unmapped lines
  as gaps. Distinguish implementation in scope from supporting evidence.

## Test cases and review

- Link each test case to exactly one HLR or LLR. Give every requirement at
  least one directly linked test case. Check HLRs and LLRs separately.
  A test linked to an LLR does not count as a test linked to its parent HLR.
- Give each case a stable ID, purpose, test method, assumptions, constraints,
  preconditions, procedure and measurable pass/fail criteria. Define the
  expected outcome from the requirement. Use input partitions and sub-cases
  where appropriate, including boundary and robustness cases when supported
  by the requirement.
- Mark unexecuted tests "Proposed — not run". Claim execution only with
  recorded commands, configuration, environment, results and evidence.
- Keep the original model output. If a human edits it for correctness, save
  the edited copy separately and label the original and reviewed versions.
- Keep source, build, and configuration files unchanged during generation unless
  the user separately requests those changes. Write only to the configured
  specification output location.

Read the installed `.kiro/bld-specification.md` before generating. Keep its
HLR, LLR, and TC headings and the exact relationship field labels so that
`bld check` can verify the draft. Before saving, check the links in both
directions and confirm that every requirement has its own linked test.
Report incomplete analysis and missing test prerequisites explicitly.
