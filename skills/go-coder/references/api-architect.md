# Session 0 · What should the client be able to write?

Use the task, existing sources, callers and module metadata. Leave implementation, tests and audit material closed. Compare two materially different public designs for the hardest choice. Try the boundary case in caller syntax. Read just the call and its documentation. Could a client reasonably retry the whole input after a prefix was accepted? Make the safe next step apparent even when the error is the same. Check the supported dependencies can implement the promise.

Name the direction, units, equality, time work starts, ownership after handoff and replay rule where they matter. On error, distinguish what can be used, what must be released and what is safe to retry. Expose only data a client constructs, passes or inspects. Distinguish input records from established state. Try a zero value, a missing field and a malformed one. Retain named remedies, safe context and rejected payload access where required. Document who closes a stream, when a view expires and what concurrency is allowed.

Keep one public path, useful standard interfaces and natural concrete results. Preserve existing calls and wire encodings outside the authorized change. Look for ambiguous modes or swapped same-type arguments at the call, without wrapping simple pairs that read well.

## Deliver a buildable surface

Only change required declarations, tags, contract comments and minimal private placeholders. Preserve untouched bodies, files and tests. No new tests, algorithms, validation, dependency changes or runtime initialization. Only a genuinely new module may require a minimal manifest. Use `panic("unimplemented")` for nontrivial new or changed bodies in this skeleton only. Do not execute or ship it.

Use gofmt and `go build` on affected production packages and required tags. Check dependent production callers. If a mandated break prevents compilation without changing a frozen caller, report that exact blocker. Do not silently add a compatibility operation or change an unrelated body. Return the compiling snapshot, commands and three to five falsifiable invariants. Address confirmed contract defects within this scope.
