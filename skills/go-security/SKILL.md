---
name: go-security
description: >-
  Fail-closed Go trust boundaries. Use when building or auditing tenant auth,
  JWT profiles, outbound SSRF, os.Root/archives/exec, or redaction.
license: MIT OR Apache-2.0
---

# Trust boundaries, auth, SSRF & redaction

Every protected operation authorizes **(subject, tenant, object, action)** through one positive **fail-closed** rule, reapplied on replays, exports, and recovery paths (preventing IDOR and cross-tenant leaks). Absent, ambiguous, expired, or undecodable credentials—and any raw request field, context value, or zero principal—deny access.

## Branch references

Open only the branch you are touching:

| When deciding | Read |
| --- | --- |
| Identity & JWT profile separation (RFC 8725) | [references/jwt.md](references/jwt.md) |
| Outbound HTTP, SSRF, DNS rebinding, redirects, proxies | [references/ssrf.md](references/ssrf.md) |
| Untrusted paths (`os.Root`), zip-slip archives, decompression bombs, `--` in exec | [references/local-effects.md](references/local-effects.md) |
| Secret redaction (`slog.LogValuer`, `%+v`/`%#v`, errors, JSON) | [references/redaction.md](references/redaction.md) |

## Done when

Negative authorization cases, cross-tenant denials, and redaction canary tests pass with **verified test events** (call the Skill tool with `go-testing`).
