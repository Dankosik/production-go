# Challenge a frozen implementation with tests

Read the original contract and the implementation. Start with `git diff <base>..HEAD` for existing code. You may add or edit only assigned test files and allowed test data. Preserve production, immutable tests, helpers outside scope, modules, checksums, vendor and configuration. No nested modules or production repairs.

Write [deterministic product tests](../../go-testing/SKILL.md) for the material contract and branches. Exercise refusal and cleanup as well as success. When two paths return the same error but owe different cleanup, observe which resource the next caller can still use. Check exact error order, equality, units, retained values and the next call. Use independent expectations and a small reproducible sequence where individual examples miss the rule.

Put portable behavior in self-contained external tests. Identify real fixture dependencies. Keep private algorithms or inaccessible limits in focused internal tests. Avoid importing test-only exports into a purported public test.

Format tests. Compile each affected package's tests with `go test -c -o <unique-temporary-output> <package>`. Run vet and assigned tests separately. Keep genuine red cases. Change an expectation only if the contract disproves it. Report file inventory, freeze evidence, commands, named outcomes and the literal promise falsified by each failure.
