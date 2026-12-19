# Request bounds, JSON decoding & idempotency

## Request bounds & JSON decoding

- **Bound bytes before decoding**: wrap `r.Body` with `http.MaxBytesReader` before reading or unmarshaling; account for JSON escapes, decompression expansion, and domain element limits.
- **Reject trailing JSON tokens**: a single `dec.Decode(&v)` succeeds even when extra tokens or malformed tails follow; confirm `io.EOF` on a second decode.
- **Strict writes & PATCH presence**: use `DisallowUnknownFields` on strict idempotent writes, and test duplicate-key and case-matching behavior on the actual decoder. For PATCH where omitted differs from explicit `null`, represent tri-state presence explicitly instead of using a plain pointer.

## Idempotency & conditional writes

- **Reauthorize every replay** before touching warm caches or returning cached outcomes.
- **Scope `Idempotency-Key`** to `(tenant, caller, method, route, canonical payload, preconditions)`. Under the [Idempotency-Key profile](https://datatracker.ietf.org/doc/html/draft-ietf-httpapi-idempotency-key-header-07), reject conflicting payload reuse with `422` and concurrent in-flight duplicates with `409`.
- **Persist only terminal outcomes** (including deterministic failures). Resolve uncertain writes with the transaction owner (call the Skill tool with `go-postgres`).
- **Preconditions**: follow [RFC 9110 precondition precedence](https://datatracker.ietf.org/doc/html/rfc9110#section-13.2.1), covering normal `404` vs `412`, strong `If-Match`, weak `If-None-Match`, ETag lists, and `*`.
