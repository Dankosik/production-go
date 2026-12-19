# Production Go

[![Checks](https://github.com/Dankosik/production-go/actions/workflows/check.yml/badge.svg)](https://github.com/Dankosik/production-go/actions/workflows/check.yml) · [Releases](https://github.com/Dankosik/production-go/releases) · [Research and validation](docs/study.md)

Twelve English [Agent Skills](https://agentskills.io/specification) for building and reviewing Go packages and services: eleven **model-invoked** domain skills that agents discover autonomously and compose through the Skill tool, plus one **user-invoked** multi-branch delivery orchestrator (`go-deliver`) with zero ambient context load.

Start at a real call. After an error, can the caller tell what happened, which data is still usable, and who will finish cleanup? In the [records example](examples/records/records.go), retaining `Scanner.Bytes()` across the next `Scan` silently overwrites earlier records; [the regression](examples/records/records_repro_test.go) crosses a buffer refill boundary, and the [lifetime rules](skills/go-coder/references/lifetime.md) distinguish safe zero-copy reads from retained snapshots.

## Project-local installation

Download a [release](https://github.com/Dankosik/production-go/releases) or clone this repository.

```sh
git clone https://github.com/Dankosik/production-go.git
cd production-go
```

From the distribution root, set `project` to an existing checkout. The subshell checks all names before copying and refuses to overwrite existing skills. Keep the `go-*` folders together in the host's skill search path.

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

Use your host's project skill directory if it differs (for example `.claude/skills`), then reload discovery or open a fresh session. All names start with `go-`, so `go-engineering-craft` stays separate when `production-rust` is also installed. For shell-based hosts without automatic discovery, see the [optional project note](recipes/freehand/README.md).

The repository includes portable and Claude manifests plus local marketplace entries. Choose one installation method to avoid duplicate discovery.

## Try it

Ask the host to “Fix a typo in this Go package's private comment”, “Let callers see how many records were accepted before the writer failed”, or “Find out why this importer returns duplicate lines”. For explicit invocation, name `go-coder` for changes, `go-debugging` for gated diagnosis, `go-review` for an independent two-axis verdict, or `/go-deliver` for isolated multi-branch delivery.

### Model-invoked

Always discoverable by the agent and callable across skills via the Skill tool.

| Skill | Decision |
| --- | --- |
| [go-engineering-craft](skills/go-engineering-craft/SKILL.md) | Deep modules, `Deletion Test`, `Native-First`, and shared Go vocabulary |
| [go-coder](skills/go-coder/SKILL.md) | Caller contracts, ownership, and daily single-workspace change workflow |
| [go-testing](skills/go-testing/SKILL.md) | Vertical red-green slices, `Mutation Mental Test`, verified test events, and diff mutations |
| [go-debugging](skills/go-debugging/SKILL.md) | Gated 6-phase root-cause diagnosis loop and Go runtime probes |
| [go-review](skills/go-review/SKILL.md) | Independent fresh-context review: `Contract & Falsifiability` vs `Invariants & Craft` |
| [go-concurrency](skills/go-concurrency/SKILL.md) | Goroutine ownership, cancellation, locks, timers, and `testing/synctest` |
| [go-http-api](skills/go-http-api/SKILL.md) | Mounted `net/http` auth precedence, strict JSON/PATCH, idempotency, streaming, and clients |
| [go-postgres](skills/go-postgres/SKILL.md) | `database/sql`/`pgx` transactions, PgBouncer tenant RLS, rolling DDL, and `CommitUnknown` |
| [go-security](skills/go-security/SKILL.md) | Fail-closed tenant auth, JWT profiles, SSRF/DNS rebinding, `os.Root`, and redaction |
| [go-performance](skills/go-performance/SKILL.md) | Measured latency, throughput, allocations, `inuse_space`, RSS, and contention |
| [go-dependencies](skills/go-dependencies/SKILL.md) | MVS resolution, `go.mod`/`go.work`/vendor, build tags, and toolchain versions |

### User-invoked

Explicit human invocation only (`disable-model-invocation: true`, zero ambient context load).

| Skill | Decision |
| --- | --- |
| [go-deliver](skills/go-deliver/SKILL.md) | Multi-branch isolated-clone delivery for high-stakes irreversible Go seams |

## Verify this distribution

Run from this directory with Python 3.10+ (standard library), Go 1.25+ on `PATH` (CI tests 1.25.0 and 1.27.4), and a race-capable host with cgo.

```sh
python3 scripts/check-skill.py
python3 scripts/check-examples.py -race
python3 scripts/check-lints.py
python3 scripts/check-leaks.py
(cd examples/cut && go vet ./... && go test -race -count=1 -v ./...)
(cd examples/records && go vet ./... && go test -race -count=1 -v ./...)
```

Without race support, run `check-examples.py` and the Go tests without `-race` and record that gap. See the [native checks and mutation exercise](lints/README.md) for a reproducible survivor and a missing operator.

Adapted from [Production Rust at 136e81c](https://github.com/Dankosik/production-rust/tree/136e81c089adf1ab898018f05862f4e64b9c57b9) with Go-specific instructions, examples, validation, and metadata. Distributed under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE). [Privacy](PRIVACY.md) · [Contributing](CONTRIBUTING.md)
