## 2026-06-24 - Combine Multiple Database Count Queries
**Learning:** When gathering aggregated counts over a single queryset, executing multiple `.count()` and `.aggregate()` statements causes excessive database roundtrips. These can be combined into a single query using `.aggregate()` coupled with `Count(..., filter=Q(...))`.
**Action:** Always look for multiple aggregations on the same queryset and merge them using conditional aggregation.
