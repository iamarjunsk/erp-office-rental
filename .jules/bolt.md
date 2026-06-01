## 2024-06-01 - Optimizing useFetch in index.vue for large list endpoints
**Learning:** Nuxt's `useFetch` can bloat the `__NUXT_DATA__` hydration payload significantly when fetching large lists. `useFetch` accepts a `transform` or `pick` property.
**Action:** Use the `transform` property on `useFetch` to pick only the necessary fields for listing (e.g. `id`, `ticket_number`, etc) when rendering large tables like `/admin/maintenance/index.vue`, or using `select_related` and `prefetch_related` in Django views for n+1 query optimizations.
