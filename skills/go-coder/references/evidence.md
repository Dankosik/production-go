# Evidence for the coordinator

## Freeze

Record the input SHA and clean tree first. In the assigned clone inspect `git status --porcelain -uall`, `git diff --name-status --no-renames <frozen-sha> --` and `git diff <frozen-sha> -- '*.go'`. Include staged and unstaged work, HEAD drift, deletions, mode changes, new files and relevant ignored or generated inputs. Review new file contents separately. Check build tags, embed inputs, module replacements, fixtures, test-only exports and generated files. A suffix alone cannot prove ownership. Compare protected content with the original snapshot or use an equivalent repository freeze check.

For test authors allow only assigned tests and data. For revision allow only assigned production Go units. Freeze tests, helpers, fixtures, contracts, manifests, checksums, config and all other paths. Reject a breach before repair or acceptance. Bind uncommitted evidence to the exact materialized tree, including additions. Compare that tree with the accepted commit.

## Peer suites

Build a manifest per affected import path and configuration from `go list -json`, the diff and actual [named runs](../../go-testing/references/runs.md). Include TestGoFiles, XTestGoFiles, build constraints, required TestMain, helpers, testdata, embeds, goldens, fuzz seeds and environment. Mark the exact portable names run on the donor. A passing parent is insufficient.

| Observation | What to do |
| --- | --- |
| External p_test uses published behavior only | Move it with its test inputs. Check for test-only exports first. |
| Same-package test calls only stable operations | It can travel if names, initialization and dependencies mean the same thing. |
| Test depends on private layout, export_test.go, private scheduling or package main internals | Keep local. Extract a public reproducer in scratch if possible. Exercise a command through its actual interface. |
| Donor passes, receiver fails to compile | Resolve tags, helpers, collisions and private dependencies. If a promised symbol is missing, confirm with a minimal production client against contract and recipient. Record a contract defect separately from test execution. |

An external test that uses `records.CopyToken` can compile only because `export_test.go` exposes a private helper. Check the declaration in the donor's **ordinary build**. If the name disappears outside tests, keep that test local. A portable test calls `records.Read` and checks the first record after refilling the buffer. Do not copy the missing helper into the other implementation.

For A receiving B and B receiving A, start from fresh disposable copies of the **recipient** green commits with separate caches for mutable test data and services. Preserve recipient production and immutable common tests. Replace the recipient's candidate-specific tests with the donor's portable suite and required test inputs. For mixed files stage a reviewed test-only patch. Keep common helpers exactly once. Resolve duplicates and verify no production, module or configuration drift. Never overlay whole source directories.

Run in parallel with identical required tags, service configuration and uncached package commands. Save donor and recipient SHAs, package, file manifest, test patch, expected names and raw events. Match the donor's names and subtests. Reproduce failures in isolation. Resolve setup and missing targets before selection. Empty, skipped, unbuildable or nonportable runs provide no cross-pass. Record an equivalent client check separately or leave a gap.

## Diff mutations

Work in an isolated clean Git copy with history back to the integration base. Enumerate production changes from the entire base-to-candidate diff, including additions, renames, tags and nested modules. Map files to selected packages with `go list -json` in each configuration. Account explicitly for deleted code, inactive files, generated code and packages without tests. A green baseline with matching executed names comes first.

With [Gremlins v0.6.0](https://github.com/go-gremlins/gremlins/blob/v0.6.0/docs/docs/usage/commands/unleash/index.md), from a module root with base history and evidence directory outside the tree, run

```sh
gremlins unleash --diff "${base_sha:?set the integration base}" --workers 1 \
  --output "${report:?set a new report path}" .
```

Give each module and tag set a fresh report. Use the actual supported tags and integration mode for tests outside the package. Limit total workers across simultaneous runs. Check tool version, effective config, baseline, selected files, changed lines, operator locations, statuses and final tree against the diff. Verify path mapping particularly for nested modules. If diff filtering is unreliable, use a verified wider run and reconcile locations against the diff. A successful exit or percentage cannot show every package was tested.

Treat `No results to report` or a missing report as **no automated evidence**. For a missing operator, replace `bytes.Clone(scan.Bytes())` with `scan.Bytes()` in a disposable copy. Save the single mutation and run the same named retention test on both trees. It must pass on the original and fail on the changed contents, even without a data race. Verify that the control build still compiles, removing an unused import if necessary. Keep this targeted evidence separate from automated coverage. If the required engine, environment or package coverage is missing, name the gap and mark it pending. [Classify every outcome](mutation.md).
