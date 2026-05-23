## 2024-05-23 - Optimize DB Queries with `.aggregate(Count)`
**Learning:** Found a performance bottleneck where multiple `.count()` queries were executed sequentially in Django viewset `stats()` methods to get counts of different statuses, leading to excessive database queries (N queries for N statuses).
**Action:** Use a single `.aggregate()` with multiple conditional `Count()` objects using `Q` filters (e.g., `Count('id', filter=Q(status='active'))`) to compute all required statistics in a single database hit.
