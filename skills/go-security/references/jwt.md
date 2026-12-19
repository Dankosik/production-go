# Identity & JWT profile separation

- Separate [JWT profiles](https://www.rfc-editor.org/rfc/rfc8725#section-3.12) by purpose (user sessions, service-to-service, webhooks, refresh) to prevent token confusion.
- Pin issuer (`iss`), audience (`aud`), allowed signing algorithms (`alg`), token type (`typ`), key provenance, expiry, clock skew, and refresh policy.
- Consume verified claims only, and add a negative test proving a valid token from one profile cannot confer authority on another.
