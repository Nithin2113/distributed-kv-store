# Failure modes

Notes on what this store is designed to survive, and what it is not.

## Node down during a write

A write is acknowledged only after a quorum of replicas confirms it.
If a minority of nodes are down, writes still succeed and the missing
replicas catch up later. If a quorum cannot be reached, the write
fails instead of pretending to be durable.

## Stale replica on read

Every value carries a version number. When replicas disagree, the
highest version wins and the stale copy is repaired on read, so the
cluster converges without relying on wall-clock timestamps.

## Slow node vs dead node

The hard case is not a crashed node, it is a slow one. Timeouts have
to be long enough to avoid false failure detection, but short enough
that clients are not stuck waiting on a node that will never answer.
This trade-off is where most of the tuning lives.

## What is not handled yet

- Network partitions that split the cluster into two quorums
- Leader election (being built separately with Raft)
- Durable write-ahead logging for crash recovery

Those are on the roadmap in the README, in that order.
