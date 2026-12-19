---
name: go-http-api
description: >-
  Go net/http contracts. Use when building or auditing mounted handlers/auth,
  strict JSON/PATCH, Idempotency-Key, preconditions, SSE, or http.Client.
license: MIT OR Apache-2.0
---

# HTTP handlers, auth precedence & streaming

Test and reason through the **actual mounted handler**. Middleware attached to a single route misses mux-generated redirects, `404`, and `405`; when authentication covers those outcomes, wrap the mux itself and pass a verified principal explicitly into protected operations (a context key alone grants no authority).

## Branch references

Open only the branch you are touching:

| When deciding | Read |
| --- | --- |
| Bearer `WWW-Authenticate` (RFC 6750), 401/403/404/405 precedence, RFC 9457 Problem Details | [references/auth-errors.md](references/auth-errors.md) |
| `MaxBytesReader`, trailing JSON tokens, tri-state PATCH, `Idempotency-Key`, RFC 9110 preconditions | [references/json-idempotency.md](references/json-idempotency.md) |
| Streaming/SSE flush (`ResponseController`), disconnect joins, `http.Client` keep-alive drain, OpenAPI | [references/streaming-client.md](references/streaming-client.md) |

For trust-boundary auth/SSRF rules call the Skill tool with `go-security`; for transactional replay ownership call the Skill tool with `go-postgres`.

## Done when

Mounted-handler tests (and loopback tests for streaming/disconnects) verify response status, headers, precedence, and error body format against the client contract.

[net/http](https://pkg.go.dev/net/http)
