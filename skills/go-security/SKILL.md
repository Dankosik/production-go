---
name: go-security
description: >-
  Protect Go trust boundaries: fail-closed tenant authorization, JWT profiles, SSRF and DNS rebinding, path traversal, archive zip-slip, command injection, decompression bombs and diagnostic redaction.
license: MIT OR Apache-2.0
---

# Trust boundaries, auth, SSRF & redaction

What authorizes this exact action? Use one positive rule for the concrete subject, tenant, object and action (preventing IDOR / cross-tenant access). Reapply it on replay, exports and recovery paths. **Fail closed** on absent, ambiguous, expired or undecodable authority and missing configuration. A request field, context value or constructible zero principal cannot grant access on its own.

**Identity & JWT profile separation.** Separate [JWT profiles](https://www.rfc-editor.org/rfc/rfc8725#section-3.12) for users, services and other purposes to prevent token confusion. Pin issuer (`iss`), audience (`aud`), allowed algorithms (`alg`), token kind (`typ`), key provenance, expiry, skew and refresh policy. Use verified claims only. Retain certificate and host verification. Test that a credential valid for one profile cannot confer another's authority.

**Outbound requests (SSRF & DNS rebinding).** Keep fixed upstreams separate from user-selected URLs. Use the approved egress client. Require an allowed scheme, canonical host and port, no userinfo, fragments, whitespace or controls. Account for trailing dots, all resolved addresses and IPv4-mapped IPv6. Apply explicit network policy blocking loopback, link-local/metadata, private, shared and translated ranges. Bind `DialContext` to an approved resolved IP while verifying the original TLS `ServerName` (preventing **DNS rebinding**). Reapply policy on redirects and account for proxies and connection reuse. Fail closed if the transport cannot enforce it.

**Local effects (TOCTOU, path traversal, zip-slip & command injection).** For untrusted paths prefer rooted operations such as [os.Root](https://go.dev/blog/osroot) on supported systems — a path checked before opening is vulnerable to TOCTOU. Enforce a narrower archive policy against **zip-slip** (absolute paths, `..` traversal, symlinks/hardlinks, special files and mount boundaries). Bound input, expanded bytes (**decompression bombs**), nesting, entries, worker count and residual work. Prevent **command injection** by passing `exec.Command` arguments separately, using a trusted executable and adding `--` to stop option interpretation where supported.

**Diagnostics & secret redaction.** Follow a synthetic canary through wrapped and joined errors, structured attributes (`slog.LogValuer`), `fmt.Stringer` / `%#v`, `json.Marshaler`, panic reports, traces and responses. Log allowlisted safe fields — implementing `String()` alone leaves `%+v`/`%#v` and marshaling open. Verify negative outcomes and absence of sensitive output with [named executed tests](../go-testing/references/runs.md).
