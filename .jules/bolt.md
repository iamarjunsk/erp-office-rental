## 2024-05-29 - [Dashboard Stats Views Performance]
**Learning:** Consolidating multiple independent count and aggregate queries using Django's `aggregate` combined with `Count(filter=Q(...))` or `Sum(filter=Q(...))` dramatically reduces database round trips for stats endpoints.
**Action:** Always prefer grouped aggregations when fetching multiple summary statistics for the same model to avoid query explosion.
