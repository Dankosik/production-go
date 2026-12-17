---
name: go-postgres
description: >-
  Go PostgreSQL access through database/sql or pgx, transaction pooling, RLS, migrations, cache fencing and ambiguous commit recovery.
license: MIT OR Apache-2.0
---

# PostgreSQL transactions, RLS & retry safety

Who can establish the outcome? For DDL or generated migrations read [rolling changes](references/migrations.md) first. For queries, identify the actual driver, connection, role and lifetime. Inspect generated query code and refresh checked-in metadata with the project's generator.

## Tenant scope & connection-pool lifetime

Keep pool access behind one owner. Establish **Row-Level Security (RLS)** scope before exposing tenant operations. A private transaction field narrows construction; guard a zero handle and prevent a fallback to the pool. Under **transaction pooling** (e.g. PgBouncer), set scope inside the explicit transaction with `SELECT set_config('app.tenant_id', $1, true)` (`SET LOCAL` semantics). Run every protected statement through that same transaction. Prove isolation on reused connections with the deployed role.

Prevent **pool starvation**: bound pool waits, queue for serialization before checkout when possible, and keep unrelated network and filesystem I/O outside the transaction/lease. Close `Rows` on early exits, check `Rows.Err()` after iteration and observe relevant close errors. Release resources before another pool acquisition. Keep the pool alive until workers drain.

[DB.BeginTx](https://pkg.go.dev/database/sql#DB.BeginTx) uses its context through the transaction. Native [pgx Conn.BeginTx](https://pkg.go.dev/github.com/jackc/pgx/v5#Conn.BeginTx) uses it for `BEGIN`. Arrange rollback on every uncommitted exit with a usable bounded cleanup context where required. Check the resolved driver before assuming a cancellation effect.

## Ambiguous commits & retries

Choose an operation ID before starting. Commit the mutation and replay record atomically. Validate scope, replay and preconditions before touching a warm cache. If a cache fence is needed, install it just before commit with an owner that survives caller departure.

- **Confirmed abort.** A known rollback or definitive rejection leaves no committed write. Retry a whole eligible transaction—such as serialization failure (`SQLSTATE 40001`) or deadlock (`SQLSTATE 40P01`)—only within the remaining budget.
- **Ambiguous commit (`CommitUnknown`).** A disconnect or timeout after dispatch can hide success. Keep the fence until an independent owner reconciles by operation ID against authoritative state. Account for an original transaction still running. One absent read, a canceled context or a generic 503 cannot authorize a duplicate write.

Prove constraints, replay, rollback, isolation and pool reuse on real PostgreSQL and the deployed pooler. Mark unavailable evidence pending.
