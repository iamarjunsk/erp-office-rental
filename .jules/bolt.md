## 2026-07-07 - [Optimize stats endpoint counts]
**Learning:** Calculating statistics via multiple `.count()` queries results in N+1-like query bloat.
**Action:** Use Django's `.aggregate()` with `Count` and `Q` objects for conditional aggregation, which consolidates all stats into a single query.
