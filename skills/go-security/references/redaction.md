# Diagnostics & secret redaction

- Trace a synthetic secret canary through wrapped and joined errors, structured logs (`slog.LogValuer`), `fmt.Stringer` / `%+v` / `%#v`, `json.Marshaler`, panic reports, traces, and HTTP responses.
- Log allowlisted safe fields explicitly—implementing `String()` alone leaves `%+v`, `%#v`, and JSON/struct marshaling exposed.
- Verify both sides in tests with **verified test events** (call the Skill tool with `go-testing`): synthetic secret canaries stay absent, and every required allowlisted field (including converted defined-string enums) is actually emitted.
