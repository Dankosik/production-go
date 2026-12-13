---
name: go-postgres
description: >-
  Go PostgreSQL access through database/sql or pgx, transaction pooling, RLS, migrations, cache fencing and ambiguous commit recovery.
license: MIT OR Apache-2.0
---

# Who can establish the outcome?

For DDL or generated migrations read [rolling changes](references/migrations.md) first. For queries, identify the actual driver, connection, role and lifetime. Inspect generated query code and refresh checked-in metadata with the project's generator.

## Is this still the tenant's transaction?

Keep pool access behind one owner. Establish scope before exposing tenant operations. A private transaction field narrows construction. Guard a zero handle and prevent a fallback to the pool. In transaction pooling set scope inside the explicit transaction with `SELECT set_config('app.tenant_id', $1, true)`. Run every protected statement through that same transaction. Prove isolation on reused connections with the deployed role.

Bound pool waits. Queue for serialization before checkout when possible. Keep unrelated network and filesystem work outside the lease. Close Rows on early exits, check Rows.Err after iteration and observe relevant close errors. Release resources before another pool acquisition. Keep the pool alive until workers drain.

[DB.BeginTx](https://pkg.go.dev/database/sql#DB.BeginTx) uses its context through the transaction. Native [pgx Conn.BeginTx](https://pkg.go.dev/github.com/jackc/pgx/v5#Conn.BeginTx) uses it for BEGIN. Arrange rollback on every uncommitted exit with a usable bounded cleanup context where required. Check the resolved driver before assuming a cancellation effect.

## May the caller retry?

Choose an operation ID before starting. Commit the mutation and replay record atomically. Validate scope, replay and preconditions before touching a warm cache. If a fence is needed, install it just before commit with an owner that survives caller departure.

- **Confirmed abort.** A known rollback or definitive rejection leaves no committed write. Retry a whole eligible transaction, such as a serialization failure or deadlock, only within the remaining budget.
- **Unknown commit.** A disconnect or timeout after dispatch can hide success. Keep the fence until an independent owner reconciles by operation ID against authoritative state. Account for an original transaction still running. One absent read, a canceled context or a generic 503 cannot authorize a duplicate write.

Prove constraints, replay, rollback, isolation and pool reuse on real PostgreSQL and the deployed pooler. Mark unavailable evidence pending.
