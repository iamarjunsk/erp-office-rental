## 2026-06-19 - Combine Django aggregate queries
**Learning:** Executing multiple `.count()` and `.aggregate()` queries on the same Django model to gather statistics causes unnecessary roundtrips to the database.
**Action:** Group these into a single `.aggregate()` call using `Count` and `Sum` objects with `filter=Q(...)` to minimize queries.
