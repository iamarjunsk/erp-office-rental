## 2025-05-24 - Transform nested fields for useFetch payload reduction
**Learning:** Nuxt's `useFetch` `pick` property only selects top-level keys from the response object, meaning if you pass `pick: ['id', 'name']` to an array or DRF paginated response (`{ results: [] }`), it will strip the entire list and return empty objects. You cannot map over arrays of objects with `pick`.
**Action:** Use `transform` instead of `pick` to extract only the needed fields from API endpoints that return arrays or nested paginated items, substantially decreasing `__NUXT_DATA__` hydration cost.
