# Architecture

## Request flow

1. A client sends get/put/delete to any node over HTTP.
2. The receiving node coordinates replication to the other replicas.
3. A write is acknowledged only after a quorum confirms it.
4. Reads compare replica versions and repair stale copies.

## Why any node can coordinate

There is no single leader in this version, so there is no single
point of failure for coordination. The cost is conflict handling:
without a leader ordering every write, versions decide which value
is newest.

## Local cluster

Docker Compose runs 3 leader + 6 follower nodes with a monitoring
dashboard on localhost:8080. Killing a node locally is the fastest
way to see quorum behaviour: writes keep succeeding with a minority
down, and the returning node catches up through version comparison.
