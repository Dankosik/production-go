# Maintainer revision (behavior frozen)

Start in a fresh isolated clone at `green_sha`. Read from the package contract through its callers; for existing files inspect `git diff -U5 <integration-base>..HEAD -- <file>`. Own all of new production files and only changed functions, types, and cohesive units in existing files—leave unrelated code untouched.

## Invariant: preserve behavior exactly

Keep tests, helpers, fixtures, generated inputs, manifests, dependencies, and non-Go files completely frozen. Preserve exported names, method sets, named outcomes, error matching and precedence, validation order, diagnostics, metrics, wire bytes, headers, cancellation, fairness, nil vs empty, partial writes, aliasing, lock scope, and deferred argument capture timing.

## Structural clarity pass

Read from a real call. Improve only where a next maintainer could misread mode, state transition, ownership, or last effect:
- Replace custom machinery with a standard operation when it settles the question directly.
- Inline wrappers or helpers that merely relocate a branch without hiding a decision (`Deletion Test`), while keeping shared policy under one owner.
- Before merging similar branches, trace failure and cleanup through both—identical success writes can carry different close/borrow obligations.

Stop at personal taste. Leave in-scope production Go edits uncommitted, supply exact verification commands and outputs, and report suspected behavioral defects separately without editing behavior here.

## Required output headings (in order)

### Changes
Group by structural improvement, or `None`.

### Left alone
Sound decisions worth preserving.

### Suspected defects
`file:line`, trigger, and actual vs expected, or `None`.
