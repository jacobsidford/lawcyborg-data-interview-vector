#!/usr/bin/env python3
"""Task A: a filtered vector search that returns too few results.

Run:  make blocka   (or: python block_a/filtered_search.py)

It searches for the top-k nearest chunks, then filters by metadata. For a
selective filter you'll get far fewer than k results back. Your job: explain
why, fix `search()`, and verify the fix.
"""
import os
import numpy as np
import psycopg2

DSN = os.getenv("DATABASE_URL", "postgresql://lc:lc@localhost:55432/lc")
DIM = int(os.getenv("DIM", "128"))
FILTER = {"jurisdiction": "UK", "practice_area": "tax", "in_force": True}
K = 20


def query_vector():
    rng = np.random.default_rng(7)
    v = rng.normal(size=DIM)
    v /= np.linalg.norm(v)
    return "[" + ",".join(f"{x:.5f}" for x in v) + "]"


def search(conn, k=K):
    cur = conn.cursor()
    cur.execute(
        "SELECT id, jurisdiction, practice_area, in_force "
        "FROM chunks "
        "ORDER BY embedding <=> %s::vector "
        "LIMIT %s",
        (query_vector(), k),
    )
    rows = cur.fetchall()
    # NOTE: the predicate is applied AFTER the ANN search returns its top-k.
    hits = [
        r
        for r in rows
        if r[1] == FILTER["jurisdiction"]
        and r[2] == FILTER["practice_area"]
        and r[3] == FILTER["in_force"]
    ]
    return hits


if __name__ == "__main__":
    conn = psycopg2.connect(DSN)
    hits = search(conn)
    print(f"Filter: {FILTER}")
    print(f"Requested k={K}, survived the filter: {len(hits)}")
    print("We expected ~20 relevant rows. Why don't we get them, and how would you fix it?")
    conn.close()
