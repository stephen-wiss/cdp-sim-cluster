# server.py
import json
from pathlib import Path
from fastapi import FastAPI

app = FastAPI()
BASE = Path(__file__).parent / "data" / "impala"


def load(name: str):
    with open(BASE / name) as f:
        return json.load(f)


@app.get("/impala/queries")
def queries():
    return load("queries.json")


@app.get("/impala/daemons")
def daemons():
    return load("daemons.json")


@app.get("/impala/admission")
def admission():
    return load("admission.json")


@app.get("/impala/cluster_metrics")
def cluster_metrics():
    return load("cluster_metrics.json")
