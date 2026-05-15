## 2024-05-15 - Django Stats Endpoint Aggregation
**Learning:** Multiple separate `.count()` calls in a viewset `stats` action lead to excessive database queries (N+ queries where N is the number of stats).
**Action:** Use a single `.aggregate()` call with multiple conditional `Count()` objects and `Q` filters to retrieve all stats in a single database query.
