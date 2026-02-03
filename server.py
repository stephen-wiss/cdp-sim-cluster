# server.py
import json
from pathlib import Path
from datetime import datetime
from fastapi import FastAPI, Query, HTTPException

app = FastAPI()
BASE = Path(__file__).parent / "data" / "impala"

def load(name: str):
    with open(BASE / name) as f:
        return json.load(f)

def parse_ts(ts: str) -> datetime:
    # CM-style timestamps
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))

@app.get("/impala/queries")
def queries(
    from_: str = Query(..., alias="from"),
    to: str = Query(...),
    limit: int = Query(..., ge=1),
    offset: int = Query(..., ge=0),
):
    try:
        from_dt = parse_ts(from_)
        to_dt = parse_ts(to)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid timestamp")

    payload = load("queries.json")
    all_queries = payload["queries"]

    # 1️⃣ filter
    filtered = [
        q for q in all_queries
        if q.get("startTime")
        and from_dt <= parse_ts(q["startTime"]) <= to_dt
    ]

    # 2️⃣ sort (newest first, deterministic)
    filtered.sort(
        key=lambda q: q["startTime"],
        reverse=True
    )

    # 3️⃣ paginate
    page = filtered[offset : offset + limit]

    # 4️⃣ CM-like response
    return { "queries": page }

@app.get("/impala/daemons")
def daemons():
    return load("daemons.json")


@app.get("/impala/admission")
def admission():
    return load("admission.json")


@app.get("/impala/cluster_metrics")
def cluster_metrics():
    return load("cluster_metrics.json")
