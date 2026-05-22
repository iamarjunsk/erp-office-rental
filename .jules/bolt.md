## 2024-05-22 - Combine multiple Django count/aggregate queries
**Learning:** Performing multiple independent `.count()` and `.aggregate(Sum(...))` queries on the same Django model creates an N+1 query pattern (or rather, multiple independent database trips).
**Action:** Use a single `.aggregate()` containing multiple `Count()` and `Sum()` functions paired with `filter=Q(...)` to compute multiple metrics in a single database query, drastically reducing query count on dashboard views.
