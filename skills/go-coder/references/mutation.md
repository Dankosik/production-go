# Mutation evidence & triage

What did this mutation disprove?

## Diff mutations

Work in an isolated clean Git copy with history back to the integration base. Enumerate production changes from the entire base-to-candidate diff, including additions, renames, tags and nested modules. Map files to selected packages with `go list -json` in each configuration. Account explicitly for deleted code, inactive files, generated code and packages without tests. A green baseline with matching [executed names](../../go-testing/references/runs.md) comes first.

With [Gremlins](https://github.com/go-gremlins/gremlins/blob/v0.6.0/docs/docs/usage/commands/unleash/index.md) (e.g. `v0.6.0` or the project's pinned version), from a module root with base history and evidence directory outside the tree, run:

```sh
gremlins unleash --diff "${base_sha:?set the integration base}" --workers 1 \
  --output "${report:?set a new report path}" .
```

Give each module and tag set a fresh report. Use the actual supported tags and integration mode for tests outside the package. Limit total workers across simultaneous runs. Check tool version, effective config, baseline, selected files, changed lines, operator locations, statuses and final tree against the diff. Verify path mapping particularly for nested modules. If diff filtering is unreliable, use a verified wider run and reconcile locations against the diff. A successful exit or percentage cannot show every package was tested.

Treat `No results to report` or a missing report as **no automated evidence**. For a missing operator (for example, dropping a defensive `bytes.Clone(scan.Bytes())` copy), apply the single mutation in a disposable copy, verify the control build still compiles, and run the same named test on both trees: it must pass on the original and fail on the mutated copy. Keep targeted manual evidence separate from automated coverage. If the required engine, environment or package coverage is missing, name the gap and mark it pending.

## Outcome triage

Read the contract, base diff, tested snapshot, raw baseline and mutation reports. A failed baseline invalidates the run. Keep location, operator, package, configuration and reason for each outcome.

- **KILLED.** Establish that the intended test detects the changed behavior. Investigate incidental failures.
- **LIVED or NOT COVERED.** Trace a reachable input. If the behavior matters, retain a deterministic test that passes on the correct implementation and fails on that mutation. Fix production separately with a red regression if the contract was already violated.
- **TIMED OUT.** Check whether the test started. Replay the same scope with adequate resources. Separate a reproducible hang from scheduling pressure. Keep unresolved timeouts visible.
- **NOT VIABLE, SKIPPED or RUNNABLE.** Identify the build error, exclusion or analysis-only result. None proves detection. Explain any uncovered changed region.

Justify equivalent changes from reachable state. Delete dead guards when authorized. For invisible performance differences provide a focused check or state why the optimization remains unverified. Preserve valid tests, frozen API, immutable inputs and dependency graph. Recheck affected tests, formatting, vet and relevant mutations. Return evidence and remaining gaps.
