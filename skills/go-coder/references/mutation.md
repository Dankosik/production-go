# What did this mutation disprove?

Read the contract, base diff, tested snapshot, raw baseline and mutation reports. A failed baseline invalidates the run. Keep location, operator, package, configuration and reason for each outcome.

- **KILLED.** Establish that the intended test detects the changed behavior. Investigate incidental failures.
- **LIVED or NOT COVERED.** Trace a reachable input. If the behavior matters, retain a deterministic test that passes on the correct implementation and fails on that mutation. Fix production separately with a red regression if the contract was already violated.
- **TIMED OUT.** Check whether the test started. Replay the same scope with adequate resources. Separate a reproducible hang from scheduling pressure. Keep unresolved timeouts visible.
- **NOT VIABLE, SKIPPED or RUNNABLE.** Identify the build error, exclusion or analysis-only result. None proves detection. Explain any uncovered changed region.

Justify equivalent changes from reachable state. Delete dead guards when authorized. For invisible performance differences provide a focused check or state why the optimization remains unverified. Preserve valid tests, frozen API, immutable inputs and dependency graph. Recheck affected tests, formatting, vet and relevant mutations. Return evidence and remaining gaps.
