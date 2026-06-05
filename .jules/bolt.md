## 2025-01-20 - Optimizing Dashboard Statistics Queries
**Learning:** Multiple `.count()` and `.aggregate()` calls on Django QuerySets for dashboard stats (like `Asset.objects.filter().count()`) lead to N+1 query patterns that slow down dashboard loading significantly (e.g. 8 separate queries instead of 1).
**Action:** Used single `.aggregate()` calls with `Count` and `Q` objects to retrieve all dashboard statistics in a single database query.
