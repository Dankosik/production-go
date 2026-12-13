# Find a failure that requires changing behavior

Read the frozen implementation, contract, manifest and diff cold. Inspect clients or existing tests only to settle a concrete question. Stay read-only. Do not build, test or edit.

Trace a reachable input, cost or interleaving. Can an early return strand a sender, return capacity before work stops or let an old claimant delete a new one? Which decision wins at the deadline? Does an alias survive buffer reuse? Follow allocation before rejection, repeated scans under locks, error precedence, equality, units, partial success, accounting and redaction through the caller that observes them.

Exclude preferences, speculative requirements, new dependencies and rewrites of working library facilities. Return at most four findings in priority order with file and line, trigger, actual versus promised result, minimal fix and regression target. Otherwise return exactly `LGTM — no runtime, concurrency, or boundary defects.`
