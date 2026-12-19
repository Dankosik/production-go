# Candidate selector

Read both frozen clones, the original task, contract, assigned positions, manifests, code, tests, and raw cross-test outputs in a fresh read-only context (no builds, tests, or edits). Reject any unresolved setup or build failure as selection evidence and name the missing input.

## Selection criteria

Choose **one winning core** intact—keeping one state and concurrency model. Base the choice on actual data ownership, failure states, resource cost, bounds, lock scopes, cancellation, redaction, and Native-First use of stdlib/dependencies (never presentation order, line count, or raw failure counts). Every cited defect requires a reachable counterexample to the contract.

When both cores are sound and trade-offs tie, prefer the core that gives the production caller its next decision directly without making maintainers reconstruct it; if still tied, acknowledge the tie and explain the tie-breaker using local repo conventions.

## Required output (JSON)

Return JSON with these exact keys:
- `winner`: `"A"` or `"B"`.
- `winner_reasons`: concise explanation of the deciding difference or tie-breaker citing `file:line` on both sides.
- `do_not_import`: incompatible or redundant mechanisms from the losing core and why.
- `transfers`: `[]` if the winner stays intact; otherwise at most three independent improvements needed from the loser, each with source, target, reason, minimal change, and what it replaces.
- `cross_test_triage`: `[]` when no cross-test failed; otherwise every failure by exact test, direction, and file, marked `import_and_fix` (genuine counterexample against the winner; does not consume a structural transfer) or `refute_non_contractual` (client cannot demand it, citing the contract). Record loser-only failures and preserve their protecting tests without prescribing winner changes. Keep infrastructure failures, excluded private tests, and missing evidence visible separately.
