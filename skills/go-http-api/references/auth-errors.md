# Mounted HTTP auth & error contracts

- **Auth before decode**: on protected Bearer endpoints, emit `WWW-Authenticate` and `401` for missing credentials before reporting body or parameter validation errors.
- **Protocol precedence**: preserve [RFC 6750 malformed credential handling](https://www.rfc-editor.org/rfc/rfc6750#section-3.1), token endpoint exceptions, `403` vs concealed `404` policy, and the `Allow` header on `405`.
- **Error format**: for new APIs, return sanitized [RFC 9457 Problem Details](https://www.rfc-editor.org/rfc/rfc9457) with stable machine-readable error codes across both application and framework failures. Preserve existing wire error formats for established clients.
- **Mounted coverage**: exercise redirects, `404`, `405`, and auth failures through the wrapped mux, not by calling an inner handler function directly.
