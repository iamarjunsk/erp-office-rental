## 2026-06-21 - Combine Django count/aggregate queries
**Learning:** Multiple sequential `.count()` and `.aggregate()` calls on the same model can be combined into a single `.aggregate()` using `Count` and `Q` objects to reduce DB roundtrips.
**Action:** When calculating multiple statistics for a single model in a view, combine them into one `.aggregate()` query instead of doing them individually.
