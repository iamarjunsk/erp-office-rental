## 2026-07-08 - Optimize Dashboard Stats with Aggregate
**Learning:** Generating dashboard stats by calling multiple `.count()` and `.aggregate()` methods on a QuerySet executes a separate database query for each stat. Using a single `.aggregate()` call with `Count` and `Sum` combined with `Q` filters (e.g., `Count('id', filter=Q(status='active'))`) can consolidate all calculations into a single query, dramatically reducing DB roundtrips.
**Action:** Use a single `.aggregate()` with conditional aggregations for multi-stat endpoints instead of making sequential queries.
