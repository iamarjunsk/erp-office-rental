## 2025-02-18 - Optimize Maintenance Request Stats Queries
**Learning:** Multiple `.count()` calls in Django views on the same model cause N+1 query performance issues, even for non-list endpoints.
**Action:** Always use `.aggregate()` with `Count` and `Q` objects to combine multiple conditional counts into a single database query.
