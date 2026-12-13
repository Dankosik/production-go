# Which binary can still run after this step?

Preserve applied history and the runner's monotonic order. Expand before switching writes. Backfill with bounded, resumable batches. Prove old and new readers, writers and in-flight retries against stored data. Delay destructive contraction until the last rollback-safe version is retired. State the recovery path for each irreversible step.

Use a direct or session-affine connection for a runner that holds session advisory locks. Bound lock waits. When supported, add CHECK or foreign keys NOT VALID, then validate in a later transaction. [PostgreSQL 18](https://www.postgresql.org/docs/18/sql-altertable.html) supports invalid not-null constraints too. On older versions validate a suitable CHECK before SET NOT NULL where applicable.

Run [concurrent index operations](https://www.postgresql.org/docs/18/sql-createindex.html) outside a transaction block. Follow the runner's exact directive placement. After failure inspect pg_index.indisvalid and the definition. Plan removal or repair of an invalid index before retrying. IF NOT EXISTS alone can silently preserve it.

For tenant tables enable and force [row security](https://www.postgresql.org/docs/18/ddl-rowsecurity.html). Exercise real policies with a non-bypass application role. Check ownership and grants, use security_invoker views where supported (15+) and keep tenant data out of shared materialized views. Revoke UPDATE, DELETE and TRUNCATE on append-only ledgers. Bound the final result of privileged set-returning functions after joins.

Run the repository's SQL lint, migration sequence and schema parity checks against the target version. Demonstrate denial across tenants, including a reused backend, and rehearse recovery on disposable data.
