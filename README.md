# Distributed Key-Value Store

A fault-tolerant key-value store built to understand how distributed databases actually stay consistent when nodes fail. Writes are replicated across nodes and acknowledged only after a quorum confirms; conflicting versions are resolved with version numbers rather than last-write-wins guesses.

## How it works

- **Quorum replication** — a write succeeds when a majority of replicas acknowledge it, so the cluster keeps serving reads/writes with a minority of nodes down.
- **Version-based conflict handling** — every value carries a version; stale replicas converge to the highest version on read repair.
- **REST API per node** — each node exposes get/put/delete over HTTP, so clients can talk to any node.
- **Docker Compose cluster** — the local setup runs 3 leader + 6 follower nodes with a monitoring dashboard, so failure scenarios are easy to reproduce: kill a node, watch quorum hold, bring it back, watch it catch up.

## Run it locally

```bash
docker compose up --build
# dashboard: http://localhost:8080
```

Then try it:

```bash
curl -X PUT localhost:8080/kv/hello -d '{"value":"world"}'
curl localhost:8080/kv/hello
curl -X DELETE localhost:8080/kv/hello
```

(Adjust ports to your compose mapping if you change them.)

## What I learned

- Quorum math (R + W > N) is simple on paper; the hard part is timeouts, partial failures and nodes that are slow rather than dead.
- Deployment debugging is half of distributed systems — my first cluster failure was Docker Desktop's Linux engine not running, which taught me to check the boring layer first.
- Versioning beats timestamps when clocks disagree.

## Roadmap

- Raft-based leader election (in progress as OrbitDB Cloud)
- Write-ahead log with crash recovery
- Chaos tests: random node kills under load
- Benchmarks against Redis/etcd for honest comparison

## Stack

Python · Docker · REST APIs
