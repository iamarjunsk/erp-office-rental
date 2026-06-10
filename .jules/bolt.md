## 2024-05-24 - Optimize Django Dashboard Stats Queries
**Learning:** Multiple consecutive `.count()` and `.aggregate()` calls in Django ViewSet custom actions for generating dashboard stats can cause severe N+1-like performance issues by repeatedly querying the database.
**Action:** Always combine them into a single `.aggregate()` call using `Count` and `Q` objects (e.g., `Count('id', filter=Q(status='active'))`) to eliminate redundant queries.
