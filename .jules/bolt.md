## 2026-07-03 - Optimize Multiple Count Queries into Single Aggregate
**Learning:** Discovered that making multiple consecutive `.count()` queries on the same model for varying statuses results in multiple N+1 style DB calls, which can be cleanly collapsed.
**Action:** Next time I see multiple `.count()` queries on different filtered subsets of the same model, I will combine them using `.aggregate(Count('id', filter=Q(...)))`.
