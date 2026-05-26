#!/usr/bin/env python3
"""Generate qrels + two model runs for the embedding-eval task.

Model B is better than A overall, BUT it regresses on the UK segment — a single
aggregate number hides it. Each query has a POOL of candidate docs (wider than
the metric cutoffs) and three graded-relevant docs; A ranks them randomly, B
pulls them to the top — except on UK, where B pushes them down past the cutoffs.
"""
import csv
import os
import random

random.seed(11)
SEGMENTS = ["NZ", "AU", "UK"]
N_Q = 60
POOL = 30  # candidates per query, wider than k=20 so recall@k can discriminate
HERE = os.path.dirname(__file__)


def place(pool, rel_docs, positions):
    """Rank the pool with rel_docs inserted at the given 0-based positions."""
    rest = [d for d in pool if d not in rel_docs]
    out = rest[:]
    for doc, pos in zip(rel_docs, positions):
        out.insert(pos, doc)
    return out


def main():
    queries, qrels, run_a, run_b = [], [], [], []
    for q in range(1, N_Q + 1):
        seg = SEGMENTS[q % 3]
        queries.append((q, seg))

        base = q * 100
        rel = {base + 1: 3, base + 2: 2, base + 3: 1}  # graded relevance
        for doc, grade in rel.items():
            qrels.append((q, doc, grade))

        pool = [base + i for i in range(1, POOL + 1)]

        # Model A: relevant docs scattered randomly through the pool.
        docs_a = pool[:]
        random.shuffle(docs_a)

        # Model B: pulls relevant to the top — except on UK, where it buries them
        # past the k=10/20 cutoffs (a real, segment-specific regression).
        scattered = pool[:]
        random.shuffle(scattered)
        positions = [0, 1, 2] if seg != "UK" else [12, 18, 25]
        docs_b = place(scattered, list(rel), positions)

        for rank, d in enumerate(docs_a, 1):
            run_a.append((q, d, rank, round(1 / rank, 4)))
        for rank, d in enumerate(docs_b, 1):
            run_b.append((q, d, rank, round(1 / rank, 4)))

    _write("queries.csv", ["query_id", "segment"], queries)
    _write("qrels.csv", ["query_id", "doc_id", "relevance"], qrels)
    _write("runA.csv", ["query_id", "doc_id", "rank", "score"], run_a)
    _write("runB.csv", ["query_id", "doc_id", "rank", "score"], run_b)
    print("Wrote queries.csv, qrels.csv, runA.csv, runB.csv into block_b/")


def _write(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


if __name__ == "__main__":
    main()
