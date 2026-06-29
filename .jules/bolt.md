## 2024-05-18 - [Django ORM Aggregation]
**Learning:** Using multiple `.count()` queries on the same queryset results in N independent database queries.
**Action:** Use `.aggregate()` with `Count` and `filter=Q(...)` to combine multiple counts into a single SQL query, reducing database roundtrips.
