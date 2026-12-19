# Coordinator evidence & isolation

## Freeze

Record the input SHA and clean tree before work begins. Verify allowed scope in the assigned clone using `git status --porcelain -uall`, `git diff --name-status --no-renames <frozen-sha> --`, and `git diff <frozen-sha> -- '*.go'`, covering staged/unstaged edits, HEAD drift, deletions, mode changes, new files, build tags, embeds, `replace` directives, fixtures, `export_test.go`, and generated files. Review new files directly—a `_test.go` suffix alone never proves scope.

- **Test author**: allow only assigned tests and test data.
- **Maintainer revision**: allow only assigned production Go files (tests, helpers, fixtures, contracts, manifests, checksums, and config stay frozen).

Reject any scope breach before repair or acceptance, bind uncommitted evidence to the exact materialized tree, and verify the accepted commit matches that tree.

## Peer suites

Build a per-package manifest from `go list -json`, the diff, and **verified test events** (call the Skill tool with `go-testing`), including `TestGoFiles`, `XTestGoFiles`, build tags, `TestMain`, helpers, `testdata`, embeds, goldens, fuzz seeds, and env. Mark exact portable test and subtest names run on the donor.

| Observation | Action |
| --- | --- |
| External `p_test` uses published contract only | Port with its inputs after confirming zero `export_test.go` dependencies. |
| Same-package test calls only stable operations | Port if names, initialization, and dependencies have identical meaning. |
| Test depends on private layout, `export_test.go`, private scheduling, or `package main` internals | Keep local; extract a public reproducer in scratch if possible. |
| Donor passes, recipient fails to compile | Resolve tags, helpers, name collisions, and private deps. Verify missing promised symbols with a minimal production client and log contract defects separately. |

Check every symbol referenced by an external donor test in the donor's **ordinary build** (`export_test.go` symbols vanish outside donor tests—keep such tests local rather than copying private helpers into the recipient).

Run `A ← B` and `B ← A` **in parallel** in fresh disposable copies of the recipient's green commit with isolated mutable caches/services. Preserve recipient production code and immutable common tests, replace only candidate-specific tests (using a reviewed patch for mixed files, never overlaying whole directories), and verify zero production/manifest/config drift. Save donor/recipient SHAs, manifests, patches, expected names, and raw JSON test events; empty, skipped, unbuildable, or non-portable runs never count as a cross-pass.
