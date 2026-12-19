# Mutation evidence & triage

What did this mutation disprove?

## Diff mutations

Work in an isolated clean Git copy with history back to the integration base. Enumerate production changes from the full base-to-candidate diff, including additions, renames, build tags, and nested modules. Map files to selected packages with `go list -json` per configuration, and account explicitly for deleted code, inactive files, generated code, and packages without tests. Establish a green baseline with [verified test events](runs.md) first.

With [Gremlins](https://github.com/go-gremlins/gremlins/blob/v0.6.0/docs/docs/usage/commands/unleash/index.md) (e.g. `v0.6.0` or the project's pinned version), from a module root with base history and an output directory outside the tree, run:

```sh
gremlins unleash --diff "${base_sha:?set the integration base}" --workers 1 \
  --output "${report:?set a new report path}" .
```

- Give each module and build-tag set a fresh report; match real integration flags and limit total workers across concurrent runs.
- Verify tool version, effective config, baseline, selected files, changed lines, operator locations, statuses, and final tree against the diff (check path mapping closely in nested modules). If diff filtering is unreliable, run a wider verified scope and reconcile locations against the diff.
- Treat `No results to report` or a missing report as **no automated evidence**. For a missing operator (such as dropping a defensive `bytes.Clone(scan.Bytes())`), apply the single mutation in a disposable copy, verify it still compiles, and run the same named test on both trees: it must pass on the original and fail on the mutant. Report targeted manual evidence separately from automated coverage, and mark missing engines or uncovered packages pending.

## Outcome triage

A failed baseline invalidates the run. Record location, operator, package, configuration, and reason for every outcome:

- **KILLED**: confirm the intended test caught the mutated behavior; investigate incidental failures.
- **LIVED or NOT COVERED**: trace a reachable input. If behavior matters, add a deterministic test that passes on the original and fails on the mutant; if the contract was already broken, retain a red regression and fix production separately.
- **TIMED OUT**: verify the test started and replay with adequate resources; separate a real hang from CPU contention and keep unresolved timeouts visible.
- **NOT VIABLE, SKIPPED, or RUNNABLE**: identify the build error, exclusion, or analysis-only state—none proves detection. Explain every uncovered changed region.

Justify equivalent mutants from reachable state, delete dead guards when authorized, and preserve frozen APIs, valid tests, and dependency graphs. Re-run affected tests, `gofmt`, `go vet`, and affected mutations after repairs, and report both evidence and remaining gaps.
