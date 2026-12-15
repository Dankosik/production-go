# Audit Step 1 · Try to break the promise

Continue in the implementation session from the first green snapshot. Keep the contract, callers, tests and raw results available. Reopen a guide only for a new question or lost context. Follow changed production code from the package's public calls. Challenge the costly mistakes that apply here.

- Can omission, explicit null, unknown fields or a restored zero bypass admission? Can size or arithmetic exceed the limit before rejection? Does the validated value reach the effect?
- Try equality, reversed direction, a second call, a read returning data with an error and a failed final flush. Observe the last committed effect, error order and the next caller's state. Check sensitive values through the full diagnostic path.
- Follow a claim through waiting, cancellation, replacement and forced shutdown. Account for capacity, generation, joined workers, barriers, deadlines, lock-held work and any data still borrowed after return.
- Exercise an unreachable internal bound with a focused same-package product test when necessary. Keep test-only paths out of production.

Reproduce real defects, keep red regressions, fix the owner and show green. Refute false positives with evidence. Report findings and verification. Stop here.
