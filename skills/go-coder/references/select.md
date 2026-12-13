# Which coherent implementation would you keep?

Read both frozen clones, original task, contract, assigned positions, manifests, code, tests and raw cross results. Work cold and read-only. Do not run builds, run tests or edit. Reject an unresolved setup failure as selection evidence and identify the missing input.

Choose one core. Cite both implementations' actual data ownership, failure states, cost, bounds, lock scopes, cancellation, redaction and use of existing facilities. Neither order, line count nor number of failed tests decides. Keep one state and concurrency model intact.

Return JSON with these keys.

- `winner` is A or B. `winner_reasons` cites files and lines on both sides.
- `do_not_import` lists incompatible or redundant mechanisms and why.
- `transfers` contains at most three independent improvements, each with source, target, reason, minimal change and what it replaces.
- `cross_test_triage` covers every failure by exact test, direction and file. Use `import_and_fix` for a genuine counterexample against the winner or `refute_non_contractual` for a requirement the client cannot demand. Cite the contract and actual failing side. If only the loser failed, record the result and preserve the protecting test without prescribing a fix to the winner. Valid counterexamples do not spend a structural transfer.

Keep infrastructure failures, excluded private tests and absent evidence visible separately.
