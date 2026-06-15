## 2024-05-24 - [Optimize Maintenance stats endpoint]
**Learning:** The maintenance stats endpoint was executing 7 separate `.count()` queries against the same `MaintenanceRequest` table. While single `.count()` queries are generally fast, executing multiple consecutive ones on the same view is inefficient and introduces unnecessary database roundtrips.
**Action:** When calculating multiple related statistics on the same model, always use a single `.aggregate()` call with multiple conditional `Count()` objects and `Q` filters to reduce the query count to 1.
