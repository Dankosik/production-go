# Ambiguous commits, cache fencing & retries

- **Atomic replay record**: allocate an operation ID before starting, and commit the mutation and its replay record in the same transaction.
- **Cache fencing**: validate tenant scope, replay state, and preconditions before mutating or invalidating a warm cache. When a cache fence is required, install it immediately before commit under an owner that survives caller cancellation.
- **Confirmed abort**: on a known rollback or definitive rejection—such as serialization failure (`SQLSTATE 40001`) or deadlock (`SQLSTATE 40P01`)—no write committed; retry the entire eligible transaction only within the remaining time/attempt budget.
- **Ambiguous commit (`CommitUnknown`)**: a disconnect or timeout after dispatch may hide a committed write or a still-running transaction. Keep the cache fence active until an independent owner reconciles by operation ID against authoritative database state. Treat a single absent read, canceled context, or generic `503` as insufficient to authorize a duplicate write.
