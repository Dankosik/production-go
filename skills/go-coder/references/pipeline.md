# Go change workflow

Only the coordinator reads this sequence. Use it for direct work and each Go slice of a larger delivery. Record the original goal, integration base SHA, starting HEAD and scope before editing. Preserve unrelated work.

Use the [full workflow](delivery.md) **for 40 or more changed production lines, any nontrivial logic, concurrency, boundary rule, public API or wire change**. Count additions and deletions across the whole change. Include behavioral promises such as matchable errors, partial success and field presence. Reassess if scope grows. A smaller purely mechanical private rename, typo or constant correction with none of those triggers goes straight to implementation, green checks, [audit Step 1](challenge.md), [audit Step 2](read-back.md) in the same session, then [completion](#completion).

**Green** means gofmt clean, explicit go vet, project lint and passing uncached tests on affected packages and required configurations, including relevant boundary and race checks. Follow project validation routing. For standalone modules check `gofmt -l .` (require empty output on owned Go files), `go vet ./...` and `go test -count=1 -json ./...`. Verify [executed names](../../go-testing/references/runs.md). Apply the [refutation rule](../../go-review/SKILL.md#refutation) to every finding. Keep genuine regressions.

## Completion

Trigger [independent review](../../go-review/SKILL.md) on request, under project policy and for multi-agent delivery including the full path. Review the assembled diff. For multi-agent delivery launch the two axes **in parallel** in separate fresh read-only contexts, each with only its own assignment. Preserve both judgments. Earlier critics cannot replace them. Verify repairs on the delta and refresh affected verdicts.

Run project pre-push once per final candidate plus scoped checks. Reuse a receipt only for identical tree, base, command, package and test scope, tags, dependencies, configuration, toolchain and environment. Record SHA and actual tree including any patch, conditions, exit status, executed names and counts, skips and raw outputs. Report edge fixes, reading improvements or code left alone, cross and mutation outcomes, both review results when triggered and pending evidence. No publishing authority is implied.
