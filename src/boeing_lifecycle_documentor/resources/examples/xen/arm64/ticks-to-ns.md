# Xen Arm64 timer tick conversion

> LLM-generated pilot draft. Human review pending. The test cases below are
> proposed and have not been run on Xen Arm64.

## Source scope

- Xen 4.21.0 at revision [`06af9ef22996cecc2024a2e6523cec77a655581e`](https://github.com/xen-project/xen/commit/06af9ef22996cecc2024a2e6523cec77a655581e).
- Scope is [`ticks_to_ns` in `xen/arch/arm/time.c`, lines 49–52](https://github.com/xen-project/xen/blob/06af9ef22996cecc2024a2e6523cec77a655581e/xen/arch/arm/time.c#L49-L52).
  This pilot assumes an Arm64 Xen build with initialized timer frequency.
  The [Arm makefile](https://github.com/xen-project/xen/blob/06af9ef22996cecc2024a2e6523cec77a655581e/xen/arch/arm/Makefile#L49-L55) includes `time.o` in that build.
- Supporting evidence includes [the system time caller](https://github.com/xen-project/xen/blob/06af9ef22996cecc2024a2e6523cec77a655581e/xen/arch/arm/time.c#L214-L218),
  [the nanosecond constant](https://github.com/xen-project/xen/blob/06af9ef22996cecc2024a2e6523cec77a655581e/xen/include/xen/time.h#L55-L61),
  and [the non-x86 implementation of `muldiv64`](https://github.com/xen-project/xen/blob/06af9ef22996cecc2024a2e6523cec77a655581e/xen/lib/muldiv64.c#L12-L34).

## High-level requirements

### HLR-XEN-ARM-TIME-001 — Express elapsed ticks in nanoseconds

For an elapsed timer tick count at a supported, initialized conversion
frequency, Xen Arm timekeeping shall return the elapsed duration in whole
nanoseconds, rounding any fractional nanosecond down, when the result fits
in signed 64-bit system time.

**Source evidence:** `xen/arch/arm/time.c` · `ticks_to_ns` · lines 49–52.

**Derivation:** Derived from the conversion used by the Arm system time
caller. No system requirement was supplied for this pilot.

**Note:** The supported conversion frequencies for this pilot run from
1,000 Hz to 4,294,967,000 Hz in increments of 1,000 Hz.

## Low-level requirements

### LLR-XEN-ARM-TIME-001 — Apply the configured timer frequency

When called with an elapsed tick count and an initialized `cpu_khz` between
1 and 4,294,967 inclusive, the `ticks_to_ns` function shall return the result
of `muldiv64` with the tick count as the first argument, 1,000,000,000 as the
second argument, and 1,000 times `cpu_khz` as the third argument, provided
the quotient fits in signed 64-bit system time.

**Parent HLR:** [HLR-XEN-ARM-TIME-001](#hlr-xen-arm-time-001--express-elapsed-ticks-in-nanoseconds)

**Source evidence:** `xen/arch/arm/time.c` · `ticks_to_ns` · lines 49–52.

**Note:** The upper frequency bound keeps the frequency in hertz representable
as the unsigned 32-bit divisor accepted by `muldiv64`.

## Test cases

### TC-XEN-ARM-TIME-001 — Verify elapsed time in whole nanoseconds

**Status:** Proposed — not run

**Requirement:** [HLR-XEN-ARM-TIME-001](#hlr-xen-arm-time-001--express-elapsed-ticks-in-nanoseconds)

**Purpose:** Verify zero elapsed time, fractional rounding and results for large tick counts.

**Method:** Arm64 unit test using the conversion interface with its real arithmetic helper.

**Assumptions and constraints:** The isolated fixture controls the conversion
frequency. The source of elapsed ticks and timer initialization are outside the case.

**Preconditions:** The Arm64 test fixture can set the frequency and invoke the
pinned Xen conversion with its normal helper linked.

**Procedure**

1. Set the conversion frequency specified by the sub-case.
2. Submit the elapsed tick count and capture the returned duration in nanoseconds.

| Sub-case | Input class | Frequency (Hz) | Elapsed ticks | Expected duration (ns) |
| --- | --- | ---: | ---: | ---: |
| TC-XEN-ARM-TIME-001-SC-01 | Zero elapsed ticks | 3,000,000 | 0 | 0 |
| TC-XEN-ARM-TIME-001-SC-02 | One tick before an integral duration | 3,000,000 | 2 | 666 |
| TC-XEN-ARM-TIME-001-SC-03 | Integral duration | 3,000,000 | 3 | 1,000 |
| TC-XEN-ARM-TIME-001-SC-04 | One tick after an integral duration | 3,000,000 | 4 | 1,333 |
| TC-XEN-ARM-TIME-001-SC-05 | Large input with representable duration | 1,000,000 | 1,099,511,627,776 | 1,099,511,627,776,000 |

**Pass/fail criteria:** Each sub-case passes when the returned integer equals
the expected duration in nanoseconds. Any other result fails the sub-case.

### TC-XEN-ARM-TIME-002 — Verify scaling arguments and returned value

**Status:** Proposed — not run

**Requirement:** [LLR-XEN-ARM-TIME-001](#llr-xen-arm-time-001--apply-the-configured-timer-frequency)

**Purpose:** Verify that the conversion passes the prescribed arguments to
the arithmetic helper and returns its result.

**Method:** Arm64 white-box unit test with a `muldiv64` stub.

**Assumptions and constraints:** The stub records each argument and returns the
sentinel value 42. Reset its call record between sub-cases.

**Preconditions:** The Arm64 test fixture links the conversion to the stub
and can assign `cpu_khz` before calling `ticks_to_ns`.

**Procedure**

1. Set `cpu_khz` and call `ticks_to_ns` with the specified elapsed tick count.
2. Capture the stub call count, argument tuple and conversion return value.

| Sub-case | Input class | `cpu_khz` (kHz) | Elapsed ticks | Expected argument tuple | Expected return |
| --- | --- | ---: | ---: | --- | ---: |
| TC-XEN-ARM-TIME-002-SC-01 | Nominal | 24,000 | 123 | (123, 1,000,000,000, 24,000,000) | 42 |
| TC-XEN-ARM-TIME-002-SC-02 | Minimum in scope | 1 | 123 | (123, 1,000,000,000, 1,000) | 42 |
| TC-XEN-ARM-TIME-002-SC-03 | Maximum in scope | 4,294,967 | 123 | (123, 1,000,000,000, 4,294,967,000) | 42 |

**Pass/fail criteria:** Each sub-case passes when the stub is called once with
the expected arguments and the conversion returns 42. Any difference fails
the sub-case.

## Source coverage

| In-scope source | Symbol | Lines | Requirement |
| --- | --- | --- | --- |
| `xen/arch/arm/time.c` | `ticks_to_ns` | 49–52 | [LLR-XEN-ARM-TIME-001](#llr-xen-arm-time-001--apply-the-configured-timer-frequency) |

## Assumptions, open questions, and coverage gaps

- The pilot covers one conversion function. Timer frequency discovery and
  initialization, counter reads, reverse conversion and caller behavior are
  supporting context or outside scope.
- The sponsor has yet to confirm the pilot source scope and the Arm64 test
  fixture. No runtime test evidence is available for these specifications.

## Format references

- [Xen FuSa Arm64 time test specification](https://gitlab.com/xen-project/fusa/test_specifications/-/blob/master/domain_creation_and_runtime/domain_fully_emulated_resources/arm64/time/time.tc.md?ref_type=heads)
- [Xen FuSa Test Specifications repository](https://gitlab.com/xen-project/fusa/test_specifications)
