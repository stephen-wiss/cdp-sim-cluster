# cdp-sim-cluster (WIP)

## Scenario Generation (CM‑shaped Impala Queries)

The generator produces CM‑compatible `queries.json` files for common workload scenarios.

### Generate Scenarios
Run these from `data/impala/`:

```bash
python generate_fake_impala_queries.py --scenario bi_steady --out scenarios/bi_steady.json
python generate_fake_impala_queries.py --scenario bi_bursty --out scenarios/bi_bursty.json
python generate_fake_impala_queries.py --scenario etl_batch --out scenarios/etl_batch.json
python generate_fake_impala_queries.py --scenario mixed --out scenarios/mixed.json
python generate_fake_impala_queries.py --scenario sparse_idle --out scenarios/sparse_idle.json
python generate_fake_impala_queries.py --scenario micro_burst --out scenarios/micro_burst.json


### Supported engines
- Impala (query + capacity plane)

### Planned (later)
- Hive
- YARN

uvicorn server:app --host 0.0.0.0 --port 25000

curl http://localhost:25000/impala/queries
curl http://localhost:25000/impala/daemons


ln -sf data/impala/scenarios/bi_steady.json data/impala/queries.json




