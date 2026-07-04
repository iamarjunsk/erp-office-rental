## 2026-07-04 - Django ORM Aggregation Optimization
**Learning:** Replaced multiple .count() queries with a single .aggregate() query utilizing Count and Q objects to significantly reduce database round-trips.
**Action:** Use conditional aggregation when fetching multiple summary statistics from the same model to avoid N+1-like performance degradation on dashboards.
