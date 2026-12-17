# Go change workflow

Only the coordinator reads this sequence. Use it for direct work and each Go slice of a larger delivery. Record the original goal, integration base SHA, starting HEAD and scope before editing. Preserve unrelated work. Match rigor to stakes without multiplying clones or agents when one clean path settles the contract.

## Choose the tier

1. **Tier 1 · Small mechanical edit** (private rename, typo, constant, or single obvious local bugfix with unchanged contract): edit directly → green checks → in-session [audit Step 1](challenge.md) and [audit Step 2](read-back.md) → [completion](#completion).
2. **Tier 2 · Standard substantive change (default)** (features, refactors, bugfixes, concurrency, HTTP, persistence, or boundary rules with one clear internal design):
   - When introducing or changing a public API or wire contract that is costly to reverse, run [Session 0](api-architect.md) + cold [API critic](api-critic.md) first; otherwise starting HEAD is the contract SHA.
   - Implement cleanly in a single workspace with falsifiable [tests](../../go-testing/SKILL.md), reach green, and run in-session [audit Step 1](challenge.md) and [audit Step 2](read-back.md).
   - Add risk-proportional [mutation evidence](mutation.md) (`gremlins` or targeted manual mutation on critical guards/lifetimes) and trigger [independent review](../../go-review/SKILL.md) on request, under repo policy, or on high-risk trust, concurrency, or persistence boundaries.
3. **Tier 3 · High-stakes irreversible seam or explicit multi-branch comparison**: when two materially different internal designs remain viable for a high-stakes public contract, recovery protocol, or concurrency boundary, or when multi-branch delivery is explicitly requested, run [multi-branch delivery](delivery.md). Reassess if scope or design uncertainty grows.

**Green** means `gofmt` clean, explicit `go vet`, project lint and passing uncached tests on affected packages and required configurations, including relevant boundary and race checks. Follow project validation routing. For standalone modules check `gofmt -l .` (require empty output on owned Go files), `go vet ./...` and `go test -count=1 -json ./...`. Verify [executed names](../../go-testing/references/runs.md). Apply the [refutation rule](../../go-review/SKILL.md#refutation) to every finding. Keep genuine regressions.

## Completion

Trigger [independent review](../../go-review/SKILL.md) on request, under project policy, on high-risk Tier 2 boundaries, and for multi-agent delivery including Tier 3. Review the assembled diff. For multi-agent delivery launch the two axes **in parallel** in separate fresh read-only contexts, each assigned only its own section (`## Axis 1` or `## Axis 2`). Preserve both judgments. Earlier critics cannot replace them. Verify repairs on the delta and refresh affected verdicts.

Run project pre-push once per final candidate plus scoped checks. Reuse a receipt only for identical tree, base, command, package and test scope, tags, dependencies, configuration, toolchain and environment. Record SHA and actual tree including any patch, conditions, exit status, executed names and counts, skips and raw outputs. Report edge fixes, reading improvements or code left alone, cross and mutation outcomes when run, review results when triggered and pending evidence. No publishing authority is implied.
