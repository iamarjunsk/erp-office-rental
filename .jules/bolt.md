## 2024-05-07 - [Optimized stats query via aggregate]
**Learning:** Performing multiple independent `.count()` queries on heavily-filtered subsets of the same model results in significant database overhead (N+1-like issue).
**Action:** Instead, combine all counts into a single `.aggregate()` call using Django's `Count('id', filter=Q(...))` syntax, replacing multiple database roundtrips with a single SQL query.
