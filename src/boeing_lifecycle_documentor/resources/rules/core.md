---
inclusion: always
---

# Lifecycle specification rules

Produce reviewable, source-derived requirements and proposed test specifications.
These are draft artifacts; source behavior does not establish intended behavior
or compliance with an external standard.

- Inspect the current implementation, relevant declarations and dependencies,
  callers, and build/configuration guards before describing behavior.
- Trace every requirement to repository-relative source paths and exact symbols.
  Verify any line numbers against the current checkout.
- Give each atomic requirement a stable, unique ID, a trigger or precondition,
  and one measurable obligation using "shall". Preserve IDs when updating drafts.
- Give each proposed test a stable ID, linked requirement IDs, a method,
  preconditions, ordered steps, and an explicit expected result. Every requirement
  needs a proposed test; every test must identify its requirements.
- Mark unexecuted tests "Proposed — not run". Claim execution only with recorded
  commands, configuration, environment, results, and evidence locations.
- Record assumptions, unresolved dependencies, configuration-specific behavior,
  suspected discrepancies, and coverage gaps explicitly. Do not infer guarantees
  from names or comments alone.
- Keep source, build, and configuration files unchanged during generation unless
  the user separately requests those changes. Write only to the configured
  specification output location.

Use the repository guidance and the output template supplied for the generation
task. If no template is supplied, identify it as a missing prerequisite. Report
incomplete analysis clearly rather than inventing behavior, harnesses, commands,
or results.
