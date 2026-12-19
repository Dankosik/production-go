# Streaming, flush & http.Client reuse

## Server streaming & SSE

- **Header commit point**: the first body write commits status `200`; complete fallible preparation before writing headers whenever feasible.
- **Post-flush failures**: after flushing via `http.ResponseController`, signal failure using the agreed stream error event or close the stream.
- **Request-scoped lifecycle**: confine `ResponseWriter` access to `ServeHTTP`. Bound producer work and blocked writes independently, check `SetWriteDeadline` support, and join request-owned producers when `r.Context()` cancels. Verify delivery through the final byte over loopback TCP.

## HTTP client reuse & compatibility

- **Keep-alive hygiene**: bound response reads, and perform a **bounded drain before `resp.Body.Close()`** even on non-2xx error responses so HTTP/1.1 keep-alive connections return to the pool without risking unbounded reads.
- **Independent checks**: inspect HTTP status separately from transport errors.
- **Rollout compatibility**: verify OpenAPI contracts against actual mounted behavior and the oldest supported client through both rollout and rollback.
