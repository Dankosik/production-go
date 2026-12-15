# Which coherent implementation would you keep?

Read both frozen clones, original task, contract, assigned positions, manifests, code, tests and raw cross results. Work cold and read-only. Do not run builds, run tests or edit. Reject an unresolved setup failure as selection evidence and identify the missing input.

Choose one core. Cite both implementations' actual data ownership, failure states, cost, bounds, lock scopes, cancellation, redaction and use of existing facilities. Keep one state and concurrency model intact. Presentation order, line count and failure counts cannot pick the winner.

When both cores are sound and the trade-offs are otherwise even, what answer does the production caller use next? Prefer code that gives that answer directly over making a maintainer reconstruct it. If neither has that advantage, acknowledge the tie and explain the choice using evidence such as a local convention. A defect needs a reachable counterexample to the contract.

Return JSON with these keys.

- `winner_reasons` briefly explains the deciding difference or tie-breaker with files and lines on both sides.
- `winner` is A or B.
- `do_not_import` lists incompatible or redundant mechanisms and why.
- `transfers` is `[]` if the winner should stay intact. Otherwise list at most three independent improvements the winner still needs from the other core, each with source, target, reason, minimal change and what it replaces.
- `cross_test_triage` covers every failure by exact test, direction and file. Use `import_and_fix` for a genuine counterexample against the winner or `refute_non_contractual` for a requirement the client cannot demand. Cite the contract and actual failing side. If only the loser failed, record the result and preserve the protecting test without prescribing a fix to the winner. Valid counterexamples do not spend a structural transfer.

Use `[]` for `cross_test_triage` when no cross-test failed. Keep infrastructure failures, excluded private tests and absent evidence visible separately.
