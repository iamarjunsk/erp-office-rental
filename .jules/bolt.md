## 2026-06-16 - Optimize Dashboard Statistics
**Learning:** Running multiple `.filter().count()` queries for various statistics results in N queries to the database.
**Action:** Combine them into a single `.aggregate()` query using `Count` and `Q` objects (e.g., `Count('id', filter=Q(status='active'))`) to reduce roundtrips.
