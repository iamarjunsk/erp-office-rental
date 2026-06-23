## 2026-06-23 - Combine multiple count queries
**Learning:** Executing multiple `.count()` queries on the same model to gather statistics (e.g., in dashboard views) causes N+1 query-like performance issues by repeatedly hitting the database.
**Action:** Combine multiple `.count()` or `.aggregate()` queries into a single `.aggregate()` query using `Count` and `Q` objects (e.g., `Count('id', filter=Q(status='active'))`) to reduce database roundtrips to 1.
