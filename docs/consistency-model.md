# Consistency model

## What is guaranteed

- A write acknowledged by a quorum survives a minority of node
  failures.
- Reads return the highest-version value among responding replicas
  and repair stale copies, so replicas converge.
- Versions, not timestamps, order values — clock skew between
  nodes cannot resurrect an old value.

## What is not guaranteed

- **Linearizability.** Two concurrent writes to the same key on
  different coordinators resolve by version, but a read during the
  race can see either value.
- **Partition safety.** If the cluster splits so both sides believe
  they hold a quorum, both can accept writes that later conflict.
- **Durability across full-cluster crash.** Without a write-ahead
  log, in-memory state is lost if every node dies together.

## Why this trade-off

Quorum replication with version-based repair is the Dynamo-style
choice: availability during partial failure, convergence after.
The Raft-based successor project trades some of that availability
for a single ordered log and stronger guarantees.
