# {{ title }}

> LLM-generated draft. Human review pending.

## Source scope

- Repository revision: <!-- Record the inspected commit and relevant local changes. -->
- In-scope sources, symbols, and line ranges: <!-- Define the coverage boundary. -->
- Build and configuration conditions: <!-- Identify applicable guards and assumptions. -->
- Supporting evidence: <!-- Cite callers and dependencies outside the coverage boundary. -->

## Source observations

<!-- Summarize observed control flow and relevant branches, with source traces. -->

## High-level requirements

### HLR-COMPONENT-001 — Observable capability

The software component shall [observable capability under defined conditions].

**Source evidence:** `path/to/source.c` · `symbol` · lines N–M

**Derivation:** [Parent ID if available, or justification for a derived HLR.]

## Low-level requirements

### LLR-COMPONENT-001 — Implementation behavior

The `function` function shall [one testable implementation behavior].

**Parent HLR:** [HLR-COMPONENT-001](#hlr-component-001--observable-capability)

**Source evidence:** `path/to/source.c` · `function` · lines N–M

<!-- For a justified parentless LLR, use **Parent HLR:** Derived and add a
     **Derivation:** field explaining its existence. -->

## Test cases

### TC-COMPONENT-001 — Expected behavior

**Status:** Proposed — not run

**Requirement:** [LLR-COMPONENT-001](#llr-component-001--implementation-behavior)

**Purpose:** [One observable behavior to verify.]

**Method:** [Test level, method, and required harness.]

**Assumptions and constraints:** [Relevant state, configuration, and input limits.]

**Preconditions:** [Setup needed before the procedure starts.]

**Procedure**

1. [Set the inputs and perform the operation.]
2. [Capture the result or state to compare.]

| Sub-case | Input class | Inputs | Expected result |
| --- | --- | --- | --- |
| TC-COMPONENT-001-SC-01 | [Nominal, boundary, or robustness] | [Concrete values] | [Observable result] |

**Pass/fail criteria:** [State what makes each sub-case pass or fail.]

<!-- Repeat for each requirement. Each test case links to one requirement. -->

## Source coverage

| In-scope source | Symbol | Lines | Requirement |
| --- | --- | --- | --- |
| `path/to/source.c` | `function` | N–M | [LLR-COMPONENT-001](#llr-component-001--implementation-behavior) |

<!-- List any uncovered in-scope lines below and explain each gap. -->

## Assumptions, open questions, and coverage gaps

<!-- Identify unsupported claims, unresolved dependencies, and omitted behavior. -->
