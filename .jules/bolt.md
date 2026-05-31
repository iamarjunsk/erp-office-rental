## 2024-03-24 - Nuxt Hydration Payload Reduction
**Learning:** Nuxt 3's `useFetch` can bloat the `__NUXT_DATA__` payload if API endpoints return heavy nested objects (like `maintenance_history` in `AssetSerializer`). The `pick` option only works on top-level keys, which strips list items entirely if the endpoint returns an array or `{ results: [...] }`.
**Action:** Always use the `transform` option in `useFetch` for list endpoints to map over items and return only the specific fields needed by the view, discarding heavy nested structures.
