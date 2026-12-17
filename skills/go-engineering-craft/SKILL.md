---
name: go-engineering-craft
description: >-
  Design Go package boundaries, services and build glue before adding a mechanism, sharing policy across callers or changing a durable contract. Native-First, Deletion Test and Design It Twice.
license: MIT OR Apache-2.0
---

# Deep modules & caller obligations

What will a second caller have to know? An import may save a hundred lines and still make every caller remember to check a lease, write a record and invalidate a cache in that order. Put that sequence with the state it protects. A deep module gives the caller a small decision and owns the hard consequences.

**Native-First.** Find the operation in the standard library, platform, database, [resolved modules](../go-dependencies/SKILL.md) or current package. Read a caller, including its error path. If an existing operation makes the right promise, use it. For new work, check how a mature implementation deals with the failure you care about. Keep domain policy local.

**Locality.** Trace a rule through constructors, decode, restore, replay and sibling commands. When a second path needs the same rule, converge on one owner. Use a positive admission rule and carry the checked value through the effect. Two loops that look alike can represent independent policies. Share the decision that would otherwise have to change twice.

**Deletion Test.** Inline the proposed layer in a real caller. Which decisions would every caller need to reconstruct? A helper can hide the order of cleanup once its result tells the caller what is still theirs to release. A concrete adapter can earn its place with one production dependency if it keeps driver semantics in one place. Delete forwarding layers and mock-only interfaces that hide no decision. Keep published contracts stable. Remove superseded code, options, docs and callers together.

**Design It Twice.** For a schema, public contract, recovery protocol or durable package boundary, compare materially different designs against the same failure. Use independent read-only design passes for large choices. Which gives more capability per obligation, concentrates future edits and leaves a recoverable state after cancellation? Keep the cheaper design when the answers agree.

## Build and verification glue

Use the native command directly. A script earns its cost when it closes a real gap, such as extracting executable examples across documents. No scripts wrapping scripts. No unit, grep or mock tests on scripts, CI, infrastructure, build glue or test helpers. Remove fixtures and hooks that exist only for those tests. Use native validators, real inputs, live smoke runs and [product tests](../go-testing/SKILL.md). Move recurring deterministic defects into an analyzer and demonstrate the diagnostic.

Stop when the caller can perform the operation and recover through one stable seam, and a check at that seam can disprove the guarantee. [Go changes](../go-coder/SKILL.md) and [independent review](../go-review/SKILL.md) use the same standard.
