---
name: go-security
description: >-
  Protect Go trust boundaries for tenant actions, token profiles, outbound destinations, archive extraction, subprocesses, decompression limits and redaction.
license: MIT OR Apache-2.0
---

# What authorizes this exact action?

Use one positive rule for the concrete subject, tenant, object and action. Reapply it on replay, exports and recovery paths. Fail closed on absent, ambiguous, expired or undecodable authority and missing configuration. A request field, context value or constructible zero principal cannot grant access on its own.

**Identity.** Separate [JWT profiles](https://www.rfc-editor.org/rfc/rfc8725#section-3.12) for users, services and other purposes. Pin issuer, audience, allowed algorithms, token kind, key provenance, expiry, skew and refresh policy. Use verified claims only. Retain certificate and host verification. Test that a credential valid for one profile cannot confer another's authority.

**Outbound requests.** Keep fixed upstreams separate from user-selected URLs. Use the approved egress client. Require an allowed scheme, canonical host and port, no userinfo, fragments, whitespace or controls. Account for trailing dots, all resolved addresses and IPv4-mapped IPv6. Apply explicit network policy including local, metadata, private, shared and translated ranges. Bind the connection to an approved address while verifying the original TLS name. Reapply policy on redirects and account for proxies and connection reuse. Fail closed if the transport cannot enforce it.

**Local effects.** For untrusted paths prefer rooted operations such as [os.Root](https://go.dev/blog/osroot) on supported systems. A path checked before opening may change. Enforce a narrower archive policy for absolute paths, traversal, links, special files and mount boundaries. Bound input, expanded bytes, nesting, entries, worker count and residual work. Pass subprocess arguments separately, use a trusted executable and prevent option interpretation where supported.

**Diagnostics.** Follow a synthetic canary through wrapped and joined errors, structured attributes, formatting, marshaling, panic reports, traces and responses. Log allowlisted safe fields. A String method alone leaves other representations open. Verify negative outcomes and absence of sensitive output with [named executed tests](../go-testing/references/runs.md).
