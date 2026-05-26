#!/usr/bin/env python3
"""Task B: implement the metrics, run a significance test, and make the call.

Run `make gendata` first to produce the CSVs in this folder.

Implement the three TODOs, then decide: do we ship model B?
"""
import csv
import os

HERE = os.path.dirname(__file__)


def load(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


def relevant_docs(qrels, min_grade=1):
    """query_id -> {doc_id: grade} for docs with grade >= min_grade."""
    out = {}
    for row in qrels:
        if int(row["relevance"]) >= min_grade:
            out.setdefault(int(row["query_id"]), {})[int(row["doc_id"])] = int(row["relevance"])
    return out


def run_topk(run, k):
    """query_id -> [doc_id, ...] ranked, truncated to k."""
    by_q = {}
    for row in run:
        by_q.setdefault(int(row["query_id"]), []).append((int(row["rank"]), int(row["doc_id"])))
    return {q: [d for _, d in sorted(v)][:k] for q, v in by_q.items()}


# --- TODO 1 -----------------------------------------------------------------
def recall_at_k(run, qrels, k):
    """Mean over queries of: (relevant docs retrieved in top-k) / (relevant docs)."""
    raise NotImplementedError


# --- TODO 2 -----------------------------------------------------------------
def ndcg_at_k(run, qrels, k):
    """Mean graded nDCG@k. Use grades as gains; normalise by the ideal DCG."""
    raise NotImplementedError


# --- TODO 3 -----------------------------------------------------------------
def paired_significance(run_a, run_b, qrels, k):
    """Per-query metric delta (A vs B) + a paired test (bootstrap CI or Wilcoxon).
    Return enough to decide whether the difference is real."""
    raise NotImplementedError


if __name__ == "__main__":
    qrels = load("qrels.csv")
    run_a, run_b = load("runA.csv"), load("runB.csv")
    # Expected output: recall@{5,10,20} and nDCG@10 for A and B, the paired
    # significance result, and your ship / no-ship decision (with reasons).
    print("Implement the TODOs, then print metrics + your decision here.")
