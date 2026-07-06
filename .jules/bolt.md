## 2026-07-06 - Consolidated Count Queries
**Learning:** Consolidating multiple `.count()` queries into a single `.aggregate()` query with `Count` and `Q` filters significantly reduces database hits and improves API response time for dashboard endpoints.
**Action:** Use `.aggregate()` with `Count` and `Q` for multiple aggregations on the same queryset instead of separate queries.
