## 2024-06-06 - Optimize repetitive model count queries using Count and Q
**Learning:** When generating stats responses in Django REST viewsets, executing multiple consecutive `.count()` or `.aggregate()` queries against the same model causes significant N+1-like performance issues.
**Action:** Always combine them into a single `.aggregate()` call using Django's `Count` with `filter=Q(...)` to process the aggregation in one database roundtrip.
