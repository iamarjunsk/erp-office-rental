
## 2026-07-05 - Optimize Database Queries on Stats Endpoints
**Learning:** Multiple consecutive `.count()` and `.aggregate()` calls on a Django QuerySet in stats endpoints cause N+1-like performance issues, as they trigger separate database round-trips for each calculation.
**Action:** Replaced multiple query calls with a single `.aggregate()` function using conditional `Count('id', filter=Q(status='...'))` to execute all calculations in a single optimized database query, significantly improving performance.
