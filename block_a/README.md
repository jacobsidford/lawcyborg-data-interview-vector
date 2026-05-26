# Task A — Getting "UK Tax" results back correctly

In production we run ~50M legal chunks behind an ANN vector index with metadata
(`jurisdiction`, `practice_area`, `in_force`, `doc_date`). Here you have a 50k-row
local sample with the same shape.

It happens to run on Postgres/`pgvector`, but **this task isn't about pgvector** —
reason about it in whatever stack you know best (OpenSearch, FAISS, a managed
vector DB, …). SQL, pseudocode, or a whiteboard sketch are all fine.

**The goal:** a user searches for **UK tax law that's currently in force**. We need
that query to reliably return relevant **UK + tax + in_force** documents.

`filtered_search.py` is a first attempt — a vector search plus that filter.

```bash
make blocka
```

Things to work through with your interviewer:

1. **Does it actually work?** How would you check that a "UK Tax, in force" query
   returns the *right* documents — not just *some* documents?
2. **What do you see, and why?** If the results aren't right, what's happening
   under the hood?
3. **Make it correct** — return ~20 genuinely relevant rows, using whatever query
   pattern you'd reach for in your own stack.
4. **How do you stay confident it's correct** as filters get more specific, or
   combine in ways you didn't plan for?

Tip: you can always run an exact, unindexed scan to get a ground-truth answer to
compare against.
