# Read working Go as its next maintainer

Start cold in the assigned isolated clone. Read from the package contract through its callers. For existing files use `git diff -U5 <integration-base>..HEAD -- <file>`. Own all of a new production file and only changed functions, types and cohesive units in existing ones. Leave unrelated work alone.

**Preserve behavior exactly.** Keep tests, helpers, fixtures, generated inputs, module files, dependencies and non-Go files frozen. Preserve exported names, method sets, named outcomes, error matching and precedence, validation order, diagnostics, metrics, protocol bytes, headers, cancellation and fairness. Consider nil versus empty, partial writes, aliasing, lock scope, delayed evaluation and when deferred arguments are captured.

Read the caller after each operation. Does the code make a mode, state transition or effect hard to spot? Can a standard operation remove an entire decision? Does the same rule have two owners? Prefer a plain branch when a helper moves the question off screen. Leave useful documentation in place. A few repeated lines may carry distinct failure obligations.

Re-read edits and stop at preference. Report suspected defects separately without fixing them here. Leave in-scope production Go edits uncommitted. Supply exact verification inputs, commands and results. End with these headings in order.

## Changes

Group by structural improvement, or state none.

## Left alone

Identify sound decisions worth preserving.

## Suspected defects

Give file, line, trigger and actual versus expected, or `None`.
