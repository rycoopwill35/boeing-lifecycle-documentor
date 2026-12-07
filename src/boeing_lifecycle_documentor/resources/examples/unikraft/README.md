# Unikraft reference examples

These documents were moved from Unikraft's `Test_Specifications/` directory so
the toolkit owns the example material. They are draft examples, not generated
output from this package or evidence of executed tests.

Original repository: https://github.com/rycoopwill35/unikraft

Source snapshot: `12a4795f4276ddf997ffbda3f5d434b27ad33de2`.

- `draft-onboarding-spec.md`: an early repository-investigation task.
- `xen/x86/arch_events.md`: an event-lifecycle example.
- `xen/x86/arch_time.md`: a timer-lifecycle example.
- `xen/x86/README.md`: the original example workflow and coverage notes.

Source paths, line references, output locations, and task instructions in these
documents describe the original Unikraft workspace. Verify them against the
current target checkout before reuse. The
[original steering files](https://github.com/rycoopwill35/unikraft/tree/12a4795f4276ddf997ffbda3f5d434b27ad33de2/.kiro/steering)
are in the Unikraft fork at the same source snapshot.

Generic setup does not copy these examples into target repositories. New
generation tasks should use the shared specification template and the target's
configuration.
