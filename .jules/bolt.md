## 2024-06-27 - [Django ORM] Optimize Multiple Count Queries
**Learning:** Performing multiple `.count()` calls with different filters on the same queryset results in multiple trips to the database, which causes performance issues.
**Action:** Use Django's `.aggregate()` with `Count` and `Q` objects to combine multiple count queries into a single database hit.
