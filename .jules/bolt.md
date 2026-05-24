## 2024-05-24 - [Django ORM Performance: Single Query Aggregation]
**Learning:** Using multiple `.count()` queries on the same model triggers separate database queries for each call.
**Action:** Always use a single `.aggregate()` call with multiple conditional `Count()` objects and `Q` filters to calculate multiple related statistics, reducing N database queries to 1.
