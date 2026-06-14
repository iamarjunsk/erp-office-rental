## 2026-06-14 - Combine multiple stats queries into one
**Learning:** Multiple .count() queries for different filters on the same model cause severe N+1-like database roundtrips. Django ORM allows executing these simultaneously using .aggregate() with Count and Q objects.
**Action:** When creating dashboard or stats views, use aggregate(Count(filter=Q(...))) instead of multiple sequential counts to hit the database exactly once.
