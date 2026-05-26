# Task B — Evaluating an embedding-model change

We're considering swapping our embedding model. Reindexing ~50M chunks costs real
inference spend and reindex downtime, so we want an evaluation that produces a
defensible go/no-go — not a vibe.

Generate the data, then work in `eval.py`:

```bash
make gendata
```

This writes four files into `block_b/`:

| File | Columns |
|---|---|
| `queries.csv` | `query_id, segment`  (segment = NZ / AU / UK) |
| `qrels.csv` | `query_id, doc_id, relevance`  (graded 0–3, "SME-labelled") |
| `runA.csv` | `query_id, doc_id, rank, score`  (model A's ranked retrieval) |
| `runB.csv` | `query_id, doc_id, rank, score`  (model B's ranked retrieval) |

Then:

1. Implement the TODOs in `eval.py`: `recall_at_k`, `ndcg_at_k`, and a paired
   significance test on the per-query delta between A and B.
2. Report the metrics for both models.
3. **Make the call**: do we ship model B? Defend it.

Be ready to discuss how you'd build a golden set like this for *legal* retrieval
in the first place, and which metric you'd lead with for a retriever feeding an
LLM context window — and why.
