
## 2025-02-14 - Optimizing multiple count queries
**Learning:** In Django DRF viewsets, performing multiple `.count()` and `.aggregate()` queries on the same queryset one by one leads to multiple unnecessary database queries.
**Action:** Use a single `.aggregate()` with `Count` and `Q` objects to gather all statistics in one database query.
