## 2024-05-24 - Optimize Django View Multiple Counts
**Learning:** Executing multiple `.count()` queries on the same model inside a Django view leads to significant N+1-like performance issues (e.g., 7 separate database queries).
**Action:** Use a single `.aggregate()` call with multiple conditional `Count()` objects and `Q` filters to reduce multiple count queries into a single database query.
