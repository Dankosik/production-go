# Tenant RLS & connection-pool lifetime

## Tenant scope under transaction pooling

- **Single pool owner & private tx handle**: keep pool access behind one owner; wrap the transaction in a type with private fields, guard its zero value fail-closed, and prevent fallback to an unscoped pool.
- **Transaction-local RLS**: under **transaction pooling** (e.g. PgBouncer), establish tenant scope inside the explicit transaction with `SELECT set_config('app.tenant_id', $1, true)` (`SET LOCAL` semantics) and run every protected query on that same transaction. Prove isolation across reused backend connections using the non-bypass deployed role.

## Pool starvation & driver context semantics

- **Keep leases short**: bound pool acquisition waits, serialize exclusive writers before checkout when possible, and keep unrelated network or filesystem I/O outside the transaction.
- **Clean exits**: close `Rows` on early exits, check `Rows.Err()` after iteration, inspect meaningful `Close` errors, release resources before acquiring another connection, and keep the pool open until workers drain.
- **Check driver `BeginTx` behavior**: [`database/sql` `DB.BeginTx`](https://pkg.go.dev/database/sql#DB.BeginTx) binds its context for the full transaction lifetime, while native [`pgx` `Conn.BeginTx`](https://pkg.go.dev/github.com/jackc/pgx/v5#Conn.BeginTx) uses it for `BEGIN`. Arrange rollback on every uncommitted exit using a bounded cleanup context when the request context may already be canceled.
