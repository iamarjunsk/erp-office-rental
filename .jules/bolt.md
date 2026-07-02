## 2026-07-02 - Combine Queries with Aggregate and Q
**Learning:** Multiple simple count or sum queries on the same model in Django ORM can often be combined into a single query using `aggregate`, `Count`, `Sum`, and `Q` objects (filters), significantly reducing database roundtrips.
**Action:** When calculating multiple statistics for the same model (e.g., total count vs filtered count), use `aggregate(total=Count('id'), filtered=Count('id', filter=Q(...)))` instead of separate `.count()` calls.
