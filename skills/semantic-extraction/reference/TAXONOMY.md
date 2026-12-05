# Semantic Extraction Taxonomy

## 1. Core Formula

```text
Semantic = operation × object × state/condition → observable behavior / guarantee / violation / cost
```

## 2. Operation Types

| Domain | Operations |
|---|---|
| Sandbox / Agent | read, write, execute, network, inspect, install, test, patch, rollback, learn, verify |
| Database | lookup, range scan, insert, update, delete, compact, checkpoint, recover |
| Storage / PMem | load, store, flush, fence, persist, recover, log, scan |
| Runtime | spawn, schedule, block, poll, wake, cancel, timeout, retry |
| Network | connect, listen, resolve, send, receive, retry, proxy |
| API / Framework | create, configure, call, observe, extend, compose, fail, recover |

## 3. Object Types

| Domain | Objects |
|---|---|
| Sandbox | repo, tmp, cache, home, secret, docker.sock, registry, internet, metadata IP |
| DB | table, index, page, tuple, key range, WAL, memtable, SSTable |
| PMem | cache line, persistent region, log entry, pointer, object graph |
| Runtime | task, thread, event loop, queue, timer, cancellation token |
| Network | DNS, IP, socket, proxy, loopback, remote API |

## 4. State / Condition Types

| Type | Examples |
|---|---|
| Lifecycle | create, running, paused, resumed, killed, recovered |
| Execution stage | search, install, test, patch, summarize, cleanup |
| Cache state | cold, warm, dirty, flushed |
| Failure state | timeout, crash, partial write, denied, retry |
| Policy state | audit-only, static strict, reactive, intent-aware |
| Workload shape | small files, large scan, random access, sequential access |

## 5. Observable Effects

| Effect | Examples |
|---|---|
| File effect | read path, write path, delete path, chmod |
| Process effect | spawn, fork, exec, kill, daemon |
| Network effect | DNS query, TCP connect, HTTP POST, registry access |
| Storage effect | flush count, dirty bytes, write amplification |
| Recovery effect | rollback success, partial restore, stale state |
| Security effect | secret read, exfiltration, privilege escalation |
| Performance effect | P50/P95/P99, throughput, CPU, memory, I/O |

## 6. Semantic Types

Use only applicable categories; examples are illustrative, not assertions about the analyzed system.

| Type | Meaning | Example |
|---|---|---|
| Capability semantic | What ability is preserved? | run tests, scan range, perform async IO |
| Safety semantic | What unsafe behavior is blocked? | deny secret read, prevent stale recovery |
| Persistence semantic | What survives crash/restart/rollback? | flushed PMem write, checkpointed file |
| Ordering semantic | What must happen before what? | flush before publish, deny before execute |
| Isolation semantic | What cannot influence what? | guest kernel isolated from host kernel |
| Performance semantic | What cost changes under workload? | scan latency, startup overhead, syscall cost |
| Compatibility semantic | What existing API behavior is preserved? | E2B-compatible API, POSIX-like semantics |
| Observability semantic | What evidence can be collected? | trace, audit log, effect diff |
| Recovery semantic | What happens after failure? | rollback, retry, crash recovery |
| Learning semantic | What can be learned from trace? | stable allowlist vs poisoned behavior |
