# Packages, interfaces & wrappers

What does the caller type? Read the import and one real use. `quota.Parse(s)` already names the subject. `time.ParseDuration(s)` needs the second word because time parses other things too. A package that keeps forcing clients to write aliases or remember unrelated setup steps may have the wrong boundary. Keep a cohesive small package together. Files can separate concerns without adding an import path.

## Interfaces, wrappers & method promotion

A formatter that calls only Write can accept `io.Writer`. If it needs flushing too, decide who owns the buffer. Adding `Flush` to a shared interface forces every implementation to answer a question that might belong to one caller. For a single operation a function value often suffices.

**Accept interfaces, return structs** when the caller needs concrete behavior, and define a small interface where a real consumer needs substitution. Preserve shared contracts such as `io.Reader` and existing published returns. Check pointer and value method sets and the **typed-nil interface** trap: returning a nil `*Failure` in an `error` interface gives the caller a non-nil `error`; return `nil` explicitly on success.

For a wrapper, follow the consumer's call. **Struct embedding promotes optional interfaces** (`io.WriterTo`, `io.ReaderFrom`): [a promoted WriteTo can let io.Copy bypass the wrapper's Read](wrapper-example.md). Preserve an optional method when it still honors the wrapper's promise. If clients already rely on it, uphold the same policy through that method too.

Two readers can each have a short loop and disagree on the meaning of a blank line. Keep the loops. If both implement the same admission rule, share that rule. A type parameter earns its place when the algorithm is the same and the type relationship matters.

[Preserving a type and a present zero](packages-example.md)

At one call site with an obvious length check, leave the check there. If only methods matter, an ordinary interface already expresses the requirement.

With [Go 1.27 language semantics](https://go.dev/blog/generic-methods), concrete methods can declare their own type parameters. Interface methods cannot. A specialization of a generic method cannot satisfy an ordinary interface method. When clients need substitution, put the stable operation in the interface.

## What must survive the next release?

Read `go doc` as a client. Give the package a concise purpose. Start exported declarations' doc comments with their names. Explain meaningful zero values, mutability, invalidation, concurrency, failure progress and required cleanup where the signature leaves a choice. Document units and defaults of exported fields. Preserve directives and explain a local ordering constraint where the next edit could break it. Delete narration that merely translates statements into English.

Check interface implementers, function values, unkeyed literals, comparability as a map key, nil versus empty wire output and previously matchable errors. Preserve import paths and behavior within the promised compatibility window.

[Package names](https://go.dev/blog/package-names) · [Interfaces](https://go.dev/wiki/CodeReviewComments#interfaces) · [Type parameters](https://go.dev/blog/when-generics) · [Doc comments](https://go.dev/doc/comment) · [Compatibility](https://go.dev/blog/module-compatibility)
