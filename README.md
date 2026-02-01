# cdp-sim-cluster (WIP)

`cdp-sim-cluster` is a **fake CDP control-plane server** used for local development,
testing, and demos.

It serves a **small subset of Cloudera Manager / Impala-style APIs** over HTTP,
with responses backed entirely by **static JSON files on disk**.

The goal is to let downstream tools (e.g. an Impala enumerator) run **unchanged**
against a “cluster” whose behavior is controlled by editing text files.

This is **not** a workload simulator, scheduler, or cost model.
It is a mock control plane.


GET /impala/queries
GET /impala/daemons
GET /impala/admission
GET /impala/cluster_metrics

---

## Current Scope (Phase 1)

### Supported engines
- Impala (query + capacity plane)

### Planned (later)
- Hive
- YARN

uvicorn server:app --host 0.0.0.0 --port 25000

curl http://localhost:25000/impala/queries
curl http://localhost:25000/impala/daemons


