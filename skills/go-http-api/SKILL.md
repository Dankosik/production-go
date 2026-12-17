---
name: go-http-api
description: >-
  Go net/http handlers and clients, mounted routes, auth precedence, body limits, JSON updates, idempotency, conditional writes, SSE, streaming and OpenAPI compatibility.
license: MIT OR Apache-2.0
---

# HTTP handlers, auth precedence & streaming

Which response reaches the client? Run the request through the actual mounted handler. Middleware attached to one route cannot cover the mux's redirects, 404 or 405; if authentication covers those outcomes, **wrap the mux** and exercise each path. Pass a verified principal into the protected operation. A context key alone confers no authority.

For protected Bearer endpoints require the `WWW-Authenticate` challenge and 401 before body or parameter errors for missing credentials. Preserve [RFC 6750 malformed credential handling](https://www.rfc-editor.org/rfc/rfc6750#section-3.1), token endpoint exceptions, 403 versus concealed 404 and `Allow` on 405. Use sanitized [RFC 9457 Problem Details](https://www.rfc-editor.org/rfc/rfc9457) with stable error codes across application and framework failures for a new API. Preserve existing client formats.

## Request bounds, JSON decoding & idempotency

Bound request bytes with `http.MaxBytesReader` before decoding. Account for escapes, decompression and domain limits. For one JSON document reject **trailing JSON tokens** or malformed tails (a successful first `Decode` cannot establish EOF). For strict idempotent writes use `DisallowUnknownFields`, and test duplicate keys and case matching on the actual decoder. A pointer alone can conflate omission with explicit `null` on PATCH.

Reauthorize each replay. Bind the `Idempotency-Key` to tenant, caller, method, route, canonical payload and preconditions. For the [idempotency profile](https://datatracker.ietf.org/doc/html/draft-ietf-httpapi-idempotency-key-header-07), reject conflicting reuse with 422 and an in-flight duplicate with 409. Leave warm caches intact. Persist only terminal results, including deterministic failures. Resolve uncertain writes with [the transaction owner](../go-postgres/SKILL.md). Follow [RFC 9110 precondition order](https://datatracker.ietf.org/doc/html/rfc9110#section-13.2.1), including normal 404 versus 412, strong `If-Match`, weak `If-None-Match`, ETag lists and wildcard.

## Streaming, flush & client reuse

The first body write can commit 200. Finish fallible preparation before final headers when feasible. After a flush (`http.ResponseController`), use the agreed stream error event or close. Keep `ResponseWriter` use within `ServeHTTP`. Bound producer work and blocked writes independently, check write-deadline support (`SetWriteDeadline`) and join request-owned producers on client disconnect (`r.Context()`). Verify the last byte over loopback.

On the client side reuse a configured `http.Client`, bound reads, and **drain (bounded) and close `resp.Body`** even on HTTP errors so HTTP/1.1 keep-alive connections return to the pool. Check status independently of the transport error. Compare OpenAPI with mounted behavior and the last supported clients through rollout and rollback.

[net/http](https://pkg.go.dev/net/http) · [Trust boundaries](../go-security/SKILL.md)
