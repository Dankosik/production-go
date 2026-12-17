---
name: go-dependencies
description: >-
  Choose or upgrade a Go module, change go.mod, go.sum, go.work, vendor, build tags, generators or the Go toolchain. Resolve which code and language version the client actually gets.
license: MIT OR Apache-2.0
---

# Go modules, MVS & toolchain resolution

Which code does this build use? Read the importing package and its tests. What operation is missing from the standard library, the existing owner or the selected dependency? Use supported options before writing an adapter. Prefer a maintained library for a substantial general mechanism once its cost and compatibility make sense.

Run `go version` and `go env GOMOD GOWORK GOTOOLCHAIN GOOS GOARCH CGO_ENABLED GOFLAGS` in the affected module. Inspect the active workspace, `replace` directives, vendor mode and CI tags. Under the project's module mode, `go list -m -json all` shows minimal version selection (MVS) results and replacements. In vendor mode inspect `vendor/modules.txt` and actual package directories. `go mod why -m` can explain a dependency. Checksums in `go.sum` alone cannot identify the selected implementation.

Check [minimum language and toolchain selection](https://go.dev/doc/toolchain) and the documentation for that release. A file's build constraint can affect its language version. Per-iteration variables declared by the loop require [Go 1.22 semantics](https://go.dev/doc/go1.22). Assigning an existing variable still reuses it. Check old consumers outside go.work when a local replacement could mask a broken release.

Review the smallest intentional change across coupled modules, major import paths, generated clients, licenses, advisories, transitive code, cgo and generators. Keep maintainer dependencies out of runtime imports. Record a fork's upstream revision, delta, reason and removal condition. Align a necessary minimum bump with CI, dev and container builds.

Use the project's graph checks, including `go mod tidy -diff` where supported, `go mod verify` for cached downloads and `govulncheck ./...` when dependencies change. Review graph and vendor diffs separately. Build and test supported modules and tags on the promised floor. State which versions actually ran and how to restore the previous graph.
