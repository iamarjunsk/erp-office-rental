## 2024-05-10 - Aggregate DB Queries in DRF Stats Views
**Learning:** Performing multiple `.count()` queries to gather distinct statistics triggers an N+1-like issue by sending multiple independent queries to the database.
**Action:** Use a single `.aggregate()` with `Count` and `Q` objects to retrieve all metrics in one database hit, reducing latency.
