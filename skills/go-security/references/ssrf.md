# Outbound HTTP (SSRF & DNS rebinding)

- Separate fixed upstream clients from user-selected URLs; route user-selected URLs through an approved egress client.
- Enforce an allowlisted scheme, canonical host and port, and reject userinfo, fragments, whitespace, and control characters. Normalize trailing dots, check every resolved IP address, and handle IPv4-mapped IPv6 addresses.
- Block loopback, link-local/cloud-metadata, private, shared (`100.64.0.0/10`), and translated address ranges explicitly.
- **Prevent DNS rebinding**: bind `DialContext` directly to an approved resolved IP while keeping TLS `ServerName` pinned to the original validated hostname.
- Reapply the full egress policy on every redirect, account for HTTP proxies and connection reuse, and fail closed if the configured transport cannot enforce the policy.
