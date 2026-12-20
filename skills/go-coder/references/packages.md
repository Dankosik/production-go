# Packages, interfaces & wrappers

Start at the expression the caller types (`quota.Parse(s)` names the subject via the package; `time.ParseDuration(s)` disambiguates multiple parse targets). Re-examine the package seam when callers routinely alias imports or coordinate setup across packages.

Keep a cohesive package together. Separate concerns into files when callers gain nothing from another import path.

Keep behavior with the data whose meaning it defines. Use a method when the receiver owns the decision and a package function for an independent operation. A helper earns its name when it hides a decision or dependency. Leave an obvious one-off check where the reader needs it.

## Interfaces, wrappers & method promotion

- **Keep interfaces minimal at the consumer.** Accept `io.Writer` if you only write; adding `Flush` to a shared interface forces every implementer to answer a buffer-ownership question that belongs to one caller. Use a function value when only one operation varies.
- **Accept interfaces, return structs** when callers need concrete behavior; preserve standard contracts (`io.Reader`) and existing published returns.
- **Return untyped `nil` for error interfaces.** Returning a nil `*MyError` as `error` produces a non-nil `error`; return literal `nil` on success.
- **Watch struct embedding method promotion.** Embedding promotes optional interfaces (`io.WriterTo`, `io.ReaderFrom`): [a promoted WriteTo can let io.Copy bypass a wrapper's Read](wrapper-example.md). Use a named field instead of embedding when wrapping, or implement promoted optional methods with the same invariant. See also [isolating io.Copy paths](copy-paths-example.md).
- **Use generics for shared algorithms with preserved types.** An ordinary interface suffices when only the methods matter. Keep loops separate when their policies can diverge. Under [Go 1.27 generic methods](https://go.dev/blog/generic-methods), concrete methods may declare type parameters while interface methods cannot—a generic method specialization does not satisfy an ordinary interface method.

## Compatibility & doc comments

- Read `go doc` as a caller: document meaningful zero values, mutability, buffer invalidation, concurrency safety, partial failure progress, units, defaults, and required cleanup wherever the signature leaves a choice.
- Explain why a local ordering constraint matters where the next edit could break it. Remove comments that merely narrate the statements.
- Preserve existing compatibility constraints across releases: interface implementers, function values, unkeyed struct literals, map-key comparability, nil vs empty wire encoding, and matchable error types.

[Package names](https://go.dev/blog/package-names) · [Interfaces](https://go.dev/wiki/CodeReviewComments#interfaces) · [Type parameters](https://go.dev/blog/when-generics) · [Compatibility](https://go.dev/blog/module-compatibility)
