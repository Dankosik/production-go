---
name: go-dependencies
description: >-
  Go module resolution and MVS. Use when choosing or upgrading modules, editing
  go.mod/go.work/vendor, or auditing build tags and toolchains.
license: MIT OR Apache-2.0
---

# Go modules, MVS & toolchain resolution

Before adding a dependency, verify what is missing from stdlib, the existing owner, or already-selected modules; use supported library options before writing an adapter.

## Resolve what actually builds

1. Inspect the active toolchain and environment in the affected module: `go version` and `go env GOMOD GOWORK GOTOOLCHAIN GOOS GOARCH CGO_ENABLED GOFLAGS`.
2. Inspect `go.work`, `replace` directives, vendor mode, and CI build tags:
   - Module mode: `go list -m -json all` reveals minimal version selection (MVS) results and active replacements; `go mod why -m <mod>` explains why a module is pulled in (`go.sum` checksums alone never identify the selected version).
   - Vendor mode: inspect `vendor/modules.txt` and actual vendored package directories.
3. Check [minimum language and toolchain selection](https://go.dev/doc/toolchain) and per-file build constraints (a file's `//go:build` constraint can alter its effective language version; note that reassigning an outer variable in a loop still shares it even under Go 1.22+ loopvar semantics). Test consumers outside `go.work` when local replacements could hide a broken release.

## Audit & verify changes

- Keep the diff minimal across coupled modules, major import paths, generated clients, licenses, advisories, cgo, and generators. Keep maintainer/tool dependencies out of runtime imports; record every fork's upstream revision, delta, rationale, and removal condition. Align minimum Go bumps across CI, dev, and container builds.
- Run graph verification (`go mod tidy -diff` where supported, `go mod verify`, `govulncheck ./...`), review graph and vendor diffs separately, and build/test supported modules and build tags on the promised minimum Go version.

## Done when

Report the exact Go toolchain, resolved module versions, commands run, and how to restore the prior graph.
