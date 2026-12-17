# Production Go

[![Checks](https://github.com/Dankosik/production-go/actions/workflows/check.yml/badge.svg)](https://github.com/Dankosik/production-go/actions/workflows/check.yml) · [Releases](https://github.com/Dankosik/production-go/releases) · [Research and validation](docs/study.md)

Eleven English [Agent Skills](https://agentskills.io/specification) for building and reviewing Go packages and services. Start at a real call. After an error, can the client tell what happened, which data is still usable and who will finish the work?

In the [records example](examples/records/records.go), retaining Scanner.Bytes across the next Scan can silently turn two different records into two copies of the second. [The regression](examples/records/records_repro_test.go) crosses a buffer boundary. The [lifetime decision](skills/go-coder/references/lifetime.md) also shows when an immediate read can stay allocation-free.

## Project-local installation

Download a [release](https://github.com/Dankosik/production-go/releases) or clone this repository.

```sh
git clone https://github.com/Dankosik/production-go.git
cd production-go
```

From the distribution root, set `project` to an existing checkout. The following subshell checks all names before copying and refuses to overwrite existing skills. Keep the eleven folders together. Only those folders belong in an agent's skill search path.

```sh
(
  set -eu
  project=/absolute/path/to/your/project
  test -d "$project"
  dest="$project/.agents/skills"
  mkdir -p "$dest"
  for src in skills/go-*; do
    target="$dest/${src##*/}"
    if test -e "$target" || test -L "$target"; then
      echo "Already present: $target" >&2
      exit 1
    fi
  done
  cp -R skills/go-* "$dest/"
)
```

Use the host's project skill location instead if it differs, for example .claude/skills. Reload discovery or open a fresh session. All names start with go-, including go-engineering-craft. With production-rust present, use go-engineering-craft for the Go slice. The collection has no dependency on Rust or a user profile. For shell-based hosts see the [optional project note](recipes/freehand/README.md).

To update or remove it, review the installed directories against this release. Replace or remove only matching copies from this set, preserving local edits and other skills. The repository includes portable and Claude manifests and local marketplace entries. Choose one installation method to avoid duplicate discovery.

## Try it

Ask the host to “Fix a typo in this Go package's private comment”, “Let callers see how many records were accepted before the writer failed” or “Find out why this importer returns duplicate lines”. For explicit invocation, name go-coder for changes, go-debugging for diagnosis or go-review for an independent verdict.

The [change workflow](skills/go-coder/references/pipeline.md) scales process to risk: small mechanical edits stay direct, standard substantive changes run in a single workspace with falsifiable tests and in-session audit, and [multi-branch delivery](skills/go-coder/references/delivery.md) is reserved for high-stakes irreversible seams with genuine architectural trade-offs or explicit multi-branch requests. Go examples remain runnable from the relevant rule. Multi-branch delivery requires native fresh contexts, concurrent agents, isolated Git clones, immutable revisions, the project's validation environment and diff mutation tooling; an unavailable phase stays pending. A standalone craft, review or diagnostic consultation can always proceed.

| Skill | Decision |
| --- | --- |
| [go-engineering-craft](skills/go-engineering-craft/SKILL.md) | Which owner removes obligations from clients? |
| [go-coder](skills/go-coder/SKILL.md) | What does this call promise and how is a change delivered? |
| [go-dependencies](skills/go-dependencies/SKILL.md) | Which version and implementation actually build? |
| [go-concurrency](skills/go-concurrency/SKILL.md) | Who can still act once the caller leaves? |
| [go-http-api](skills/go-http-api/SKILL.md) | What response, replay and streaming behavior is visible? |
| [go-postgres](skills/go-postgres/SKILL.md) | Which transaction owns the effect and can it be retried? |
| [go-security](skills/go-security/SKILL.md) | Where is authority established and sensitive output contained? |
| [go-performance](skills/go-performance/SKILL.md) | Which measured cost warrants complexity? |
| [go-testing](skills/go-testing/SKILL.md) | Would this test catch the defect? Did it run? |
| [go-debugging](skills/go-debugging/SKILL.md) | Which observation distinguishes the causes? |
| [go-review](skills/go-review/SKILL.md) | What do the two independent judgments establish? |

## Verify this distribution

Run from this directory with Python 3.10+ (standard library), Go 1.25+ on PATH (CI tests 1.25.0 and 1.27.4) and a race-capable host with cgo. The examples declare go 1.25.0 as their baseline. Apply each project's own supported versions to product work.

```sh
python3 scripts/check-skill.py
python3 scripts/check-examples.py -race
python3 scripts/check-lints.py
python3 scripts/check-leaks.py
(cd examples/cut && go vet ./... && go test -race -count=1 -v ./...)
(cd examples/records && go vet ./... && go test -race -count=1 -v ./...)
```

Without race support run check-examples.py and the Go tests without -race and record that gap. The hygiene check runs gitleaks when available. See the [native checks and mutation exercise](lints/README.md) for a reproducible survivor and a missing operator. The local checker verifies file links and study material reachability. Host discovery and third-party service behavior require separate checks.

Adapted from [Production Rust at 136e81c](https://github.com/Dankosik/production-rust/tree/136e81c089adf1ab898018f05862f4e64b9c57b9) with Go-specific instructions, examples, validation and metadata. Distributed under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE). [Privacy](PRIVACY.md) · [Contributing](CONTRIBUTING.md)
