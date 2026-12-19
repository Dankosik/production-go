---
name: go-postgres
description: >-
  Go PostgreSQL transactions and retry safety. Use when using database/sql or
  pgx, PgBouncer pooling, tenant RLS, rolling DDL, or CommitUnknown.
license: MIT OR Apache-2.0
---

# PostgreSQL transactions, RLS & retry safety

Before changing queries or schema, identify the actual resolved driver (`database/sql` vs native `pgx`), pooler mode, deployed database role, and transaction owner. Inspect generated query code and refresh checked-in metadata with the project's generator.

## Branch references

Open only the branch you are touching:

| When deciding | Read |
| --- | --- |
| Tenant RLS (`set_config`), PgBouncer transaction pooling, pool starvation, `BeginTx` context semantics | [references/rls-pooling.md](references/rls-pooling.md) |
| Operation IDs, cache fencing, confirmed abort retries (`40001`/`40P01`) vs `CommitUnknown` | [references/commit-retries.md](references/commit-retries.md) |
| Rolling expand-contract DDL, `NOT VALID` constraints, concurrent indexes, RLS policies | [references/migrations.md](references/migrations.md) |

## Done when

Constraints, replay, rollback, tenant isolation, and connection-pool reuse are verified on real PostgreSQL and the deployed pooler (or explicitly recorded as pending when unavailable).
