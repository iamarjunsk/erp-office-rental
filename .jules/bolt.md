## 2025-05-21 - Optimize Django view performance by consolidating queries using conditional aggregation
**Learning:** Calculating multiple related statistics on the same model using sequential `.count()` and `.aggregate()` queries results in unnecessary database overhead.
**Action:** When calculating multiple statistics on a model, use a single `.aggregate()` call with multiple conditional `Count()` objects and `Q` filters instead to combine multiple separate database queries into one.
