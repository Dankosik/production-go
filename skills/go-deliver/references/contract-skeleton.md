# Contract skeleton

Use only the task, existing sources, real callers, and module metadata. Keep implementation logic, new tests, and audit material out of scope.

## Design the caller contract

- Compare two materially different public designs for the hardest choice (call the Skill tool with `go-engineering-craft` if needed).
- Test boundary cases in real caller syntax: zero construction, missing field, malformed input, equality at limits, and partial failure. Confirm supported dependencies can satisfy the contract.
- Make direction, units, equality, work start time, memory/resource ownership after handoff, concurrency rules, stream close ownership, and safe retry/resume behavior explicit in signatures and doc comments.
- Expose only data a caller constructs, passes, or inspects; preserve existing calls and wire formats outside the authorized change; disambiguate swappable same-type arguments without wrapping simple pairs that already read clearly.

## Deliver a buildable skeleton

- Edit only required declarations, struct tags, contract doc comments, and minimal private placeholders (`panic("unimplemented")` for nontrivial new or changed bodies—skeleton only, never shipped). Leave untouched bodies, files, tests, and `go.mod` intact (except a minimal manifest for a genuinely new module).
- Run `gofmt` and `go build` on affected production packages and required build tags, plus dependent production callers. If a mandated breaking change fails compilation in a frozen caller, report that exact blocker instead of silently adding compatibility shims.

## Required output

Return the compiling snapshot, exact build commands, and **3–5 falsifiable invariants** for downstream testing.
