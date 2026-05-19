## 2024-05-19 - N+1 Count Optimization in Django ViewSets
**Learning:** When calculating multiple statistics on a single Django model, executing multiple separate `.count()` queries inside a ViewSet creates significant overhead and database roundtrips.
**Action:** Use a single `.aggregate()` call with multiple conditional `Count()` objects and `Q` filters (e.g. `Count('id', filter=Q(status='active'))`) to perform all counts and sums in a single database query.
