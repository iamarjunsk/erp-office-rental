## 2024-05-13 - Optimized MaintenanceRequest View Stats Queries
**Learning:** I discovered that fetching statistical counts via multiple `.count()` DB queries causes a significant N+1-like performance bottleneck in Django views.
**Action:** Use Django's `.aggregate()` function coupled with `Count` and `Q` objects to perform multiple conditional counts in a single DB query, substantially reducing latency.
