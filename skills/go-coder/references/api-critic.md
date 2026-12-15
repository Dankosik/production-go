# Can a client rely on this contract?

Start cold and read-only. Inspect the task, manifest, skeleton, diff and relevant clients or dependency types. Do not build, run tests or edit. Ignore formatting and placeholder bodies unless runtime logic has slipped in.

Use an actual call that could compile and still express the wrong thing. Try reversed same-type roles, equality at a limit, zero construction, typed nil and partial results. Can a caller tell whether work started, which data remains theirs, what they must release on error, which failure can be matched and what is safe to retry? Check wire presence, redaction and compatibility for old readers, interface implementers and method values. Could a promoted method route a client's call to a different receiver? Identify exports with no client, invariant or dependency boundary.

Return at most six findings in priority order. Give file and line, the failing client or promise and the smallest signature, type, documentation or deletion remedy. Otherwise return exactly `LGTM — no public API defects.`
